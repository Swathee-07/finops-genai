import pandas as pd

def preprocess(df: pd.DataFrame) -> pd.DataFrame:
    """
    Reduce telemetry into business-level metrics.
    """

    agg_df = (
        df.groupby(["vm_id", "environment"])
        .agg(
            avg_cpu=("cpu_usage_percent", "mean"),
            avg_memory=("memory_usage_percent", "mean"),
            total_cost=("hourly_cost_usd", "sum"),
            avg_latency=("sla_latency_ms", "mean")
        )
        .reset_index()
    )

    # Cost tagging (FinOps relevance)
    agg_df["cost_bucket"] = pd.cut(
        agg_df["total_cost"],
        bins=[0, 50, 200, float("inf")],
        labels=["low", "medium", "high"]
    )

    return agg_df
