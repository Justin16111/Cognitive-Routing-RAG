from sentence_transformers import SentenceTransformer
import numpy as np

model = SentenceTransformer('all-MiniLM-L6-v2')

personas = {
    "Bot_A": "I believe AI and crypto will solve all human problems. I love technology and Elon Musk.",
    "Bot_B": "I believe tech and capitalism are harmful. I criticize AI and big companies.",
    "Bot_C": "I care about markets, trading, and ROI. Finance is everything."
}

persona_embeddings = {
    bot: model.encode(text) for bot, text in personas.items()
}

def cosine_similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

def route_post_to_bots(post, threshold=0.5):
    post_embedding = model.encode(post)
    matched = []

    for bot, emb in persona_embeddings.items():
        score = cosine_similarity(post_embedding, emb)
        if score > threshold:
            matched.append((bot, float(score)))

    return matched