"""Retrieval over the baseline and world (baseline + amendments) views.

Target local stack: Postgres with pgvector, hybrid BM25 plus embeddings,
and a reranker.

TODO: Build the baseline retriever (chunks from ingested provisions).
TODO: Apply amendments from world/amendments/ to produce the world view.
TODO: Add hybrid BM25 + embedding search and a reranker.
"""
