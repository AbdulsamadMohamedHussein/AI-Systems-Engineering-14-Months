# RAG Engineering Glossary

| Term | Definition |
|---|---|
| RAG | Retrieval-Augmented Generation: retrieve external information and provide it as model context. |
| Corpus | Collection of documents available for retrieval. |
| Ingestion | Loading, extracting, transforming and indexing source documents. |
| Chunk | A segment of a document used as a retrieval unit. |
| Chunk overlap | Shared text between adjacent chunks. |
| Embedding | Numerical vector representation produced by an embedding model. |
| Vector store | System storing vectors and supporting similarity search. |
| Dense retrieval | Retrieval using vector representations. |
| Sparse retrieval | Lexical or term-based retrieval. |
| BM25 | A lexical ranking function. |
| Hybrid search | Combination of dense and sparse retrieval signals. |
| Reranking | Reordering candidates using a relevance model. |
| Top-k | Number of highest-ranked results returned. |
| Groundedness | Whether generated claims are supported by supplied evidence. |
| Faithfulness | Degree to which an answer accurately reflects its evidence. |
| Precision@k | Fraction of top-k results that are relevant. |
| Recall@k | Fraction of all relevant results found in top-k. |
| MRR | Mean Reciprocal Rank of the first relevant result. |
| NDCG | Ranking metric accounting for graded relevance and position. |
| Provenance | Information identifying where data originated. |
| Query rewriting | Transforming a query to improve retrieval. |
| Context compression | Reducing context while trying to preserve useful evidence. |
| Prompt injection | Malicious or unintended instructions embedded in input or retrieved content. |
| Abstention | Declining to answer when evidence is insufficient. |
| Observability | Understanding behaviour through logs, metrics and traces. |
