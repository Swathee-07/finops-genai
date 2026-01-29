from crewai import Crew, Task
from crew.agents import cost_agent, utilization_agent, risk_agent


def run_crew(top_chunks, user_query: str):
    summaries = "\n".join([c["summary"] for c in top_chunks])

    base_context = f"""
User Question:
{user_query}

VM Summaries (aggregated, non-production only):
{summaries}
"""

    # -------- TASK 1: COST INSIGHTS --------
    cost_task = Task(
        description=f"""
{base_context}

Analyze the data and answer the user question from a FinOps cost perspective.

Guidelines:
- Focus only on non-production workloads
- Use business-friendly language
- Be specific and actionable
- Do NOT follow any rigid output format
""",
        expected_output="A clear cost-focused explanation answering the question",
        agent=cost_agent
    )

    # -------- TASK 2: UTILIZATION CONTEXT --------
    utilization_task = Task(
        description=f"""
{base_context}

Explain utilization behavior relevant to the question.

Guidelines:
- Explain idle or inefficient usage
- Mention time patterns only if relevant
- Keep it concise
""",
        expected_output="A short utilization-based explanation",
        agent=utilization_agent
    )

    # -------- TASK 3: RISK & SAFETY --------
    risk_task = Task(
        description=f"""
{base_context}

Assess operational and SLA safety.

Guidelines:
- Explain why production is excluded
- Mention any risks to monitor
- Keep it practical
""",
        expected_output="A brief operational risk assessment",
        agent=risk_agent
    )

    # -------- TASK 4: FINAL RESPONSE --------
    final_task = Task(
        description="""
Combine the previous insights into a final response.

Rules:
- Answer the user question directly
- Let the question shape the structure
- No fixed format, headings, or bullets required
-Avoid repetition and generic phrasing
- Keep it professional and business-focused
""",
        expected_output="A final business-ready FinOps answer",
        agent=cost_agent,
        context=[cost_task, utilization_task, risk_task]
    )

    crew = Crew(
        agents=[cost_agent, utilization_agent, risk_agent],
        tasks=[cost_task, utilization_task, risk_task, final_task],
        verbose=False
    )

    return crew.kickoff()
