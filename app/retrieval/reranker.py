from sentence_transformers import CrossEncoder


class Reranker:

    def __init__(self):
        self.model = CrossEncoder("BAAI/bge-reranker-base")

    def rerank(self, query, documents, top_k=3):

        pairs = [
            (query, doc.page_content)
            for doc in documents
        ]

        scores = self.model.predict(pairs)

        scored_docs = list(zip(documents, scores))

        # sort by score descending
        ranked_docs = sorted(
            scored_docs,
            key=lambda x: x[1],
            reverse=True
        )

        return [doc for doc, _ in ranked_docs[:top_k]]