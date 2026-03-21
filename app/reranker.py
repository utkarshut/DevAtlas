from sentence_transformers import CrossEncoder

model = CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")

def rerank(query, documents, top_k=10):

    pairs = []

    for doc in documents:
        pairs.append((query, doc["page_content"]))

    scores = model.predict(pairs)

    ranked = list(zip(documents, scores))

    ranked.sort(key=lambda x: x[1], reverse=True)

    return [doc for doc, score in ranked[:top_k]]