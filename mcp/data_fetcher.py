import pandas as pd

def fetch_csv_from_github(raw_url: str) -> pd.DataFrame:
    """
    MCP data ingress layer.
    Source-agnostic: GitHub today, DB/API tomorrow.
    """
    df = pd.read_csv(raw_url)

    if df.empty:
        raise ValueError("Fetched dataset is empty")

    return df
