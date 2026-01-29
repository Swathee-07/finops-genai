from crewai import Agent
from crew.llm import get_llm

llm = get_llm()

cost_agent = Agent(
    role="FinOps Cost Optimization Agent",
    goal=(
        "Analyze non-production cloud workloads and identify cost reduction "
        "opportunities aligned with business priorities."
    ),
    backstory=(
        "You are a senior FinOps consultant advising engineering and finance leaders. "
        "You focus on actionable, cost-saving recommendations without harming delivery."
    ),
    llm=llm,
    verbose=True
)

utilization_agent = Agent(
    role="Utilization Analysis Agent",
    goal=(
        "Analyze workload utilization patterns to identify idle or inefficient usage."
    ),
    backstory=(
        "You specialize in usage analysis and workload behavior across time windows."
    ),
    llm=llm,
    verbose=True
)

risk_agent = Agent(
    role="SLA Risk Analysis Agent",
    goal=(
        "Ensure cost optimizations do not introduce SLA or operational risks."
    ),
    backstory=(
        "You validate safety, exclusions, and operational risk before changes are made."
    ),
    llm=llm,
    verbose=True
)
