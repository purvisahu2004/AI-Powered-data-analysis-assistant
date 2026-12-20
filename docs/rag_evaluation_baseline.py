# RAG Retrieval Evaluation — Baseline

## Evaluation Configuration
'''
- Embedding model: BAAI/bge-small-en-v1.5
- Vector database: ChromaDB
- Retrieval strategy: Semantic similarity search
- Evaluation level: Document-source level
- Benchmark questions: 6
- Evaluation metric cutoff: K = 3 '''

## Measured Results
'''
| Metric | Score |
|---|---:|
| Hit Rate@3 | 100.00% |
| Precision@3 | 72.22% |
| Recall@3 | 79.17% |
| MRR@3 | 100.00% |

## Initial Observations

- Every benchmark question retrieved at least one relevant source.
- Precision indicates that some retrieved sources were irrelevant.
- Recall indicates that some relevant sources were missed.
- The first relevant source appeared at rank one for every benchmark question.

## Limitations

- The benchmark currently contains only six questions.
- Relevance labels are manually assigned.
- Evaluation is performed at document-source level.
- Results do not establish general performance on unseen questions.

## Future Improvements

- Expand the benchmark dataset.
- Add chunk-level relevance evaluation.
- Compare retrieval configurations.
- Evaluate retrieval with and without RAG during SQL generation.
'''