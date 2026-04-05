from services.vector_db import search_adverse_media

def run_research(state):
    name = state.get("customer_name")

    media_score = search_adverse_media(name)

    sanctions_hit = "offshore" in name.lower()

    return {
        "sanctions_score": 1.0 if sanctions_hit else 0.0,
        "media_score": media_score
    }v