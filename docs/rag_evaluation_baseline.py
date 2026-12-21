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

'''========== SQL EVALUATION REPORT ==========
total_tests: 4
generation_success: 4
execution_success: 4
reference_success: 4
semantic_correct: 4
sql_generation_success_rate: 100.0
sql_execution_success_rate: 100.0
sql_semantic_accuracy: 100.0
'''

'''

========== SQL EVALUATION REPORT ==========
total_tests: 10
generation_success: 9
execution_success: 9
reference_success: 9
semantic_correct: 8
sql_generation_success_rate: 90.0
sql_execution_success_rate: 90.0
sql_semantic_accuracy: 88.89
'''