def summarize(df):
    summaries = []

    for _, row in df.iterrows():
        signals = []

        # LLM Sense rules (deterministic)
        if row.avg_cpu < 20:
            signals.append("low CPU utilization")
        if row.avg_memory < 30:
            signals.append("low memory usage")
        if row.cost_bucket == "high":
            signals.append("high cost")
        if row.avg_latency > 300:
            signals.append("SLA latency risk")

        signal_text = ", ".join(signals) if signals else "normal usage"

        summary = (
            f"VM {row.vm_id} ({row.environment}) shows {signal_text}. "
            f"Avg CPU {row.avg_cpu:.1f}%, "
            f"Avg memory {row.avg_memory:.1f}%, "
            f"Total cost ${row.total_cost:.2f}, "
            f"Latency {row.avg_latency:.1f} ms."
        )

        summaries.append({
            "vm_id": row.vm_id,
            "environment": row.environment,
            "signals": signals,
            "summary": summary
        })

    return summaries
