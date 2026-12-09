# RAG Experiment Methodology

1. Establish a simple measurable baseline.
2. Create a labelled evaluation set with relevant source IDs.
3. Change one variable at a time.
4. Measure retrieval separately from answer generation.
5. Record latency, token use, model identifiers and configuration.
6. Inspect failures and classify their pipeline stage.
7. Report dataset limitations and annotation uncertainty.
8. Preserve code, prompt and dataset versions for reproducibility.

Retrieval metrics may include Precision@k, Recall@k, MRR and NDCG. Answer review should consider relevance, faithfulness, completeness and citation support.
