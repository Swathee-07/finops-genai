import sys, os, uuid, requests
from datetime import datetime
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from dotenv import load_dotenv

load_dotenv()

# ---------------- PATH ----------------
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.append(PROJECT_ROOT)

from crew.chunk_selector import fetch_chunks, select_top_k
from crew.orchestrator import run_crew
from evaluation.metrics import evaluate_output

# ---------------- CONFIG ----------------
MCP_HEALTH_URL = "http://127.0.0.1:8001/semantic-chunks"
GITHUB_DATA_URL = "https://raw.githubusercontent.com/swathee/finops-mcp-dataset/main/vm_usage_cost_telemetry.csv"

st.set_page_config(page_title="FinOps Insight Assistant", layout="wide")

# ---------------- SESSION STATE ----------------
for k, v in {
    "chats": {},
    "current_chat": str(uuid.uuid4())[:8],
    "last_answer": "",
    "last_query": "",
    "last_chunks": []
}.items():
    st.session_state.setdefault(k, v)

# ---------------- DATA LOADER ----------------
@st.cache_data
def load_vm_data():
    return pd.read_csv(GITHUB_DATA_URL)

# ---------------- HELPERS ----------------
def add_message(role, text):
    st.session_state.chats.setdefault(
        st.session_state.current_chat, []
    ).append({
        "role": role,
        "text": text,
        "time": datetime.now().strftime("%H:%M")
    })

def render_user(text):
    st.markdown(
        f"<div style='background:#2563eb;color:white;padding:14px;border-radius:14px;margin:16px 0'>{text}</div>",
        unsafe_allow_html=True
    )

def render_bot(text):
    st.markdown(
        f"<div style='font-size:16px;line-height:1.6;margin-bottom:24px'>{text}</div>",
        unsafe_allow_html=True
    )

# ---------------- SIDEBAR ----------------
with st.sidebar:
    st.title("🧠 FinOps GenAI")

    try:
        st.success(
            "MCP Connected"
            if requests.get(MCP_HEALTH_URL, timeout=3).status_code == 200
            else "MCP Disconnected"
        )
    except:
        st.warning("MCP Unknown")

    st.divider()

    view = st.radio(
        "View",
        ["💬 Assistant", "📊 Evaluation & VM Dashboard"]
    )

    st.divider()
    st.subheader("Sample Questions")

    samples = [
        "What are the top cost-saving opportunities across dev, QA, and staging environments?",
        "Which non-production VMs are underutilized but still incurring high costs?",
        "If automated scheduling is implemented, what savings and risks should be expected?",
        "Which environments contribute the most to cloud spend, and why?",
        "Are any dev or QA VMs idle during business hours, and why?"
    ]

    for q in samples:
        if st.button(q, use_container_width=True):
            st.session_state.prefill = q

    st.divider()
    if st.button("➕ New Chat"):
        st.session_state.current_chat = str(uuid.uuid4())[:8]
        st.session_state.chats[st.session_state.current_chat] = []

# =========================================================
# 💬 ASSISTANT PAGE
# =========================================================
if view == "💬 Assistant":

    st.title("💬 FinOps Insight Assistant")
    st.caption("MCP → Semantic Chunks → CrewAI → Business Recommendations")

    for msg in st.session_state.chats.get(st.session_state.current_chat, []):
        render_user(msg["text"]) if msg["role"] == "user" else render_bot(msg["text"])

    query = st.text_area(
        "Ask a FinOps question",
        value=st.session_state.get("prefill", ""),
        height=120
    )

    if st.button("🚀 Analyze") and query.strip():
        add_message("user", query)
        st.session_state.last_query = query
        st.session_state.prefill = ""

        with st.spinner("Analyzing with CrewAI..."):
            chunks = fetch_chunks()
            top_chunks = select_top_k(chunks, query, k=6)
            st.session_state.last_chunks = top_chunks

            result = run_crew(top_chunks, query)
            answer = result.raw.strip()

            if answer.lower().strip() == "none":
                answer = "No explicit cost risks were detected based on available context."

            st.session_state.last_answer = answer

        add_message("assistant", answer)
        st.rerun()

    if st.session_state.last_answer:
        st.divider()
        st.subheader("🧠 Context Used")
        st.write(["Cost Agent", "Utilization Agent", "Risk Agent"])

# =========================================================
# 📊 EVALUATION & VM DASHBOARD
# =========================================================
else:
    st.title("📊 Evaluation & VM Dashboard")

    if not st.session_state.last_answer:
        st.info("Run a query first to view analytics.")
    else:
        # ---------- EVALUATION (SMALL) ----------
        st.subheader("Evaluation Scores")

        scores = evaluate_output(
            st.session_state.last_answer,
            st.session_state.last_query
        )

        metric_cols = st.columns(4)
        for col, (k, v) in zip(metric_cols, scores.items()):
            col.metric(k, f"{v} / 5")

        left, center, right = st.columns([1, 2, 1])
        with center:
            fig, ax = plt.subplots(figsize=(4, 2))
            ax.bar(scores.keys(), scores.values(), color="#93c5fd")
            ax.set_ylim(0, 5)
            ax.set_ylabel("Score", fontsize=8)
            ax.tick_params(axis="x", rotation=20, labelsize=7)
            ax.tick_params(axis="y", labelsize=7)
            st.pyplot(fig)

        st.divider()

        # ---------- VM DASHBOARD ----------
        st.subheader("VM Insights")
        df = load_vm_data()

        dashboard_choice = st.selectbox(
            "Choose Analysis View",
            [
                "🔻 Underutilized VMs (Low CPU)",
                "💰 Cost Hotspots (Top Spenders)",
                "🌍 Environment Cost Distribution"
            ]
        )

        # OPTION 1
        if dashboard_choice == "🔻 Underutilized VMs (Low CPU)":
            view_df = df[df["cpu_usage_percent"] < 20][
                ["vm_id", "environment", "cpu_usage_percent", "hourly_cost_usd"]
            ].sort_values("hourly_cost_usd", ascending=False)

            st.dataframe(view_df, use_container_width=True)

        # OPTION 2
        elif dashboard_choice == "💰 Cost Hotspots (Top Spenders)":
            cost_df = (
                df.groupby("vm_id")["hourly_cost_usd"]
                .sum()
                .sort_values(ascending=False)
                .head(10)
            )

            left, center, right = st.columns([1, 2, 1])
            with center:
                fig, ax = plt.subplots(figsize=(5, 3))
                cost_df.plot(kind="bar", ax=ax)
                ax.set_ylabel("Total Cost (USD)", fontsize=9)
                ax.tick_params(axis="x", rotation=45, labelsize=8)
                ax.tick_params(axis="y", labelsize=8)
                st.pyplot(fig)

        # OPTION 3
        else:
            env_cost = df.groupby("environment")["hourly_cost_usd"].sum()

            left, center, right = st.columns([1, 2, 1])
            with center:
                fig, ax = plt.subplots(figsize=(3.5, 3.5))
                ax.pie(
                    env_cost.values,
                    labels=env_cost.index,
                    autopct="%1.0f%%",
                    startangle=90
                )
                ax.axis("equal")
                st.pyplot(fig)

st.caption("Powered by MCP + CrewAI + LangChain (LLM-as-a-Judge)")
