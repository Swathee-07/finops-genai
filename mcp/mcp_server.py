import json
from pathlib import Path


from fastapi import FastAPI
from mcp.data_fetcher import fetch_csv_from_github
from mcp.preprocess import preprocess
from mcp.summarizer import summarize

GITHUB_RAW_URL = "https://raw.githubusercontent.com/swathee/finops-mcp-dataset/main/vm_usage_cost_telemetry.csv"

app = FastAPI(title="FinOps MCP Service")

@app.get("/semantic-chunks")
def get_semantic_chunks():
    df = fetch_csv_from_github(GITHUB_RAW_URL)
    processed_df = preprocess(df)
    summaries = summarize(processed_df)

    # STORE summarized data
    out_path = Path("semantic_chunks.json")
    with open(out_path, "w") as f:
        json.dump(summaries, f, indent=2)

    return {
        "total_chunks": len(summaries),
        "chunks": summaries[:10]  # limit for safety
    }

