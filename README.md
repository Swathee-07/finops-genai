# FinOps GenAI Insight Assistant

## 📌 Project Overview

The **FinOps GenAI Insight Assistant** is an end-to-end GenAI-powered system that helps identify **cost optimization opportunities in non-production cloud environments** (dev, QA, staging) using:

- MCP-based semantic retrieval
- CrewAI multi-agent reasoning
- LLM-powered FinOps recommendations
- Evaluation metrics
- Actionable VM-level dashboards

The system transforms **raw VM telemetry data** into **business-friendly FinOps insights** suitable for engineering managers, finance teams, and cloud operations.

---

## 🎯 Problem Statement

Cloud environments often incur **hidden costs** due to:
- Idle or underutilized non-production VMs
- VMs running during nights and weekends
- Lack of visibility into environment-level cost drivers

Manual analysis is time-consuming and reactive.

This project automates:
- Detection of inefficiencies
- Explanation of utilization patterns
- Risk-aware cost optimization recommendations

---

## 🗂️ Dataset

**Source:** GitHub (Raw CSV)

# FinOps GenAI Insight Assistant

## 📌 Project Overview

The **FinOps GenAI Insight Assistant** is an end-to-end GenAI-powered system that helps identify **cost optimization opportunities in non-production cloud environments** (dev, QA, staging) using:

- MCP-based semantic retrieval
- CrewAI multi-agent reasoning
- LLM-powered FinOps recommendations
- Evaluation metrics
- Actionable VM-level dashboards

The system transforms **raw VM telemetry data** into **business-friendly FinOps insights** suitable for engineering managers, finance teams, and cloud operations.

---

## 🎯 Problem Statement

Cloud environments often incur **hidden costs** due to:
- Idle or underutilized non-production VMs
- VMs running during nights and weekends
- Lack of visibility into environment-level cost drivers

Manual analysis is time-consuming and reactive.

This project automates:
- Detection of inefficiencies
- Explanation of utilization patterns
- Risk-aware cost optimization recommendations

---

## 🗂️ Dataset

**Source:** GitHub (Raw CSV)
https://raw.githubusercontent.com/yourusername/yourreponame/main/vm_usage_cost_telemetry.csv



**Dataset Contents (Examples):**
- vm_id
- environment (dev / qa / staging / prod)
- cpu_usage_percent
- memory_usage_percent
- hourly_cost_usd
- timestamp

This dataset is used **only for dashboards and analytics**, not directly passed to the LLM.

---

## 🧠 System Architecture (High Level)
User Question
↓
MCP (Semantic Chunk Retrieval)
↓
CrewAI Multi-Agent Reasoning
↓
Final FinOps Answer
↓
Evaluation + VM Dashboards


---

## 🔍 Step-by-Step Data Flow

### 1️⃣ User Interaction (Streamlit UI)
- User asks a FinOps question (e.g., cost savings, idle VMs).
- Sample questions are provided for guided exploration.
- Chat history is maintained per session.

---

### 2️⃣ MCP – Semantic Chunk Retrieval
- Raw VM telemetry is pre-processed into **semantic chunks**.
- MCP service retrieves the **most relevant chunks** for the query.
- Only summarized, anonymized context is passed forward.

**Purpose:**  
Reduce hallucination and ensure grounded reasoning.

---

### 3️⃣ CrewAI – Multi-Agent Reasoning

Three specialized agents collaborate:

#### 🔹 Cost Agent
- Identifies cost-saving opportunities
- Focuses on non-production workloads
- Suggests shutdowns, right-sizing, scheduling

#### 🔹 Utilization Agent
- Explains CPU/memory usage patterns
- Detects idle periods (nights, weekends)
- Provides reasoning without cost bias

#### 🔹 Risk Agent
- Assesses SLA and operational risks
- Ensures production workloads are excluded
- Flags automation risks conservatively

Agents are **not forced into strict output formats**, allowing natural, question-driven responses.

---

### 4️⃣ Final FinOps Response
- CrewAI synthesizes agent outputs
- Response is:
  - Business-friendly
  - Actionable
  - Risk-aware
- Displayed in the Assistant UI along with:
  - Agents involved
  - Top context chunks used

---

### 5️⃣ Evaluation Layer (Mentor Analytics Page)

A **heuristic evaluation module** scores responses on:

- **Correctness**
- **Relevance**
- **Conciseness**
- **Groundedness**

Scores are displayed visually using metrics and charts.

> This evaluation layer demonstrates how GenAI outputs can be measured even without perfect ground truth.

---

### 6️⃣ VM Dashboard (Independent of LLM)

The dashboard uses the **raw GitHub dataset** to provide concrete insights:

#### 🔻 Underutilized VMs
- CPU usage < 20%
- High cost despite low utilization
- Primary shutdown/right-sizing candidates

#### 💰 Cost Hotspots
- Top cost-contributing VMs
- Focus areas for maximum savings

#### 🌍 Environment Cost Distribution
- Dev vs QA vs Staging cost breakdown
- Helps prioritize FinOps actions by environment

These dashboards **validate and support** the LLM’s recommendations with real data.

---

## 🧪 Key Design Decisions

- **LLM does NOT see raw telemetry**
- **Dashboards do NOT depend on LLM output**
- **Evaluation is separated from generation**
- **No strict output formatting to avoid generic answers**
- **Production workloads are explicitly excluded**

---

## 🛠️ Tech Stack

- **Streamlit** – UI
- **CrewAI** – Multi-agent orchestration
- **Groq (LLaMA models)** – LLM inference
- **MCP** – Semantic retrieval
- **Pandas & Matplotlib** – Analytics & dashboards
- **GitHub** – Dataset hosting

---

## 📈 Outcomes

- Reduced cloud spend through targeted recommendations
- Improved visibility into non-production inefficiencies
- Risk-aware automation readiness
- Clear separation of reasoning, evaluation, and analytics

---

## 🚀 Demo Flow (Recommended)

1. Ask a cost-related question
2. Show agent collaboration
3. Highlight retrieved context
4. Switch to Mentor Analytics
5. Explain evaluation scores
6. Walk through VM dashboards
7. Connect insights back to business impact
