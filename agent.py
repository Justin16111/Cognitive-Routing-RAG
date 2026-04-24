def mock_searxng_search(query):
    if "crypto" in query.lower():
        return "Bitcoin hits new all-time high"
    if "ai" in query.lower():
        return "OpenAI releases new powerful model"
    return "Tech news update"

def generate_post(bot_id, persona):

    topic = "AI"
    context = mock_searxng_search(topic)

    post = f"{persona[:60]}... reacting to: {context}. AI is changing everything rapidly."

    return {
        "bot_id": bot_id,
        "topic": topic,
        "post_content": post[:280]
    }