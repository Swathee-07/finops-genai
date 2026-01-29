import requests

MCP_ENDPOINT = "http://127.0.0.1:8001/semantic-chunks"

def fetch_chunks():
    response = requests.get(MCP_ENDPOINT)
    response.raise_for_status()
    return response.json()["chunks"]

def select_top_k(chunks, user_query, k=30):
    query = user_query.lower()

    scored = []
    for c in chunks:
        score = 0
        text = c["summary"].lower()

        # light semantic matching (cheap + effective)
        if any(w in text for w in query.split()):
            score += 2
        if "dev" in query and "dev" in text:
            score += 2
        if "qa" in query and "qa" in text:
            score += 2
        if "environment" in query and "environment" in text:
            score += 2
        if "schedule" in query and any(w in text for w in ["night", "weekend", "off-hours"]):
            score += 2

        scored.append((score, c))

    scored.sort(key=lambda x: x[0], reverse=True)

    return [c for _, c in scored[:k]]
