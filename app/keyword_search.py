from rank_bm25 import BM25Okapi


class KeywordSearch:

    def __init__(self, documents):

        self.documents = documents

        corpus = [doc["text"].split() for doc in documents]

        self.bm25 = BM25Okapi(corpus)

    def search(self, query, limit=5):

        tokenized_query = query.split()

        scores = self.bm25.get_scores(tokenized_query)

        ranked = sorted(
            zip(self.documents, scores),
            key=lambda x: x[1],
            reverse=True
        )

        return [doc for doc, _ in ranked[:limit]]