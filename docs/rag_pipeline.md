# Nexa – RAG Pipeline Documentation

## 1. Introduction

Nexa uses Retrieval-Augmented Generation (RAG) to provide relevant database knowledge to the Large Language Model before SQL generation.

Instead of relying entirely on the LLM's pretrained knowledge, the system retrieves information from a dedicated knowledge base containing database schemas, table relationships, business rules, business metrics, and SQL examples.

This helps the LLM generate SQL queries that are more consistent with the actual database structure and business requirements.

The RAG pipeline consists of the following stages:

1. Knowledge document preparation
2. Text chunking
3. Embedding generation
4. Vector storage
5. Semantic retrieval
6. Cross-encoder reranking
7. Context preparation for SQL generation

## 2. Knowledge Base Preparation

Nexa maintains a collection of knowledge documents under the `data/knowledge/` directory.

The knowledge base is organized into five categories:

| Document Category | Information Stored |
|---|---|
| Schemas | Database tables, columns, and data types |
| Relationships | Primary keys, foreign keys, and table relationships |
| Business Glossary | Business metrics and KPI definitions |
| Business Rules | Domain-specific rules and calculation requirements |
| Examples | Sample business questions and corresponding SQL queries |

These documents provide structured context for understanding business questions.

## 3. Text Chunking

### Why Chunking Is Required

Large knowledge documents cannot always be passed directly into an LLM prompt.

Chunking divides documents into smaller text sections so that relevant information can be retrieved independently.

Each chunk is stored with metadata identifying its original source document.

### Initial Chunking Approach

The initial chunking implementation divided long paragraphs using character positions.

It had some limitations:

- Text could be split in the middle of words.
- Context could be lost between chunks.
- Overlap was not consistently applied between regular paragraph chunks.

### Improved Chunking Strategy

The chunking implementation was improved to preserve more meaningful text boundaries.

Improvements included:

- Word-boundary splitting for long paragraphs.
- Better preservation of paragraph boundaries.
- Overlap between chunks of long paragraphs.
- Validation of chunk size and overlap parameters.
- Handling of exceptionally long tokens.

Overlap allows a small portion of text from one chunk to appear in the next chunk, helping preserve context when information spans chunk boundaries.

### Chunking Optimization Results

The effect of chunking optimization was measured using the same 24-question retrieval benchmark.

| Metric | Original Chunking | Improved Chunking |
|---|---:|---:|
| Indexed Chunks | 15 | 13 |
| Hit Rate@3 | 100% | 100% |
| Precision@3 | 62.50% | 63.89% |
| Recall@3 | 75.49% | 76.18% |
| MRR@3 | 91.67% | 93.75% |

The improved chunking strategy reduced the number of indexed chunks while producing better results across all four retrieval metrics.

## 4. Embedding Generation

After chunking, Nexa converts each text chunk into a numerical vector representation called an embedding.

The embedding model used is:

`BAAI/bge-small-en-v1.5`

Sentence Transformers is used to generate embeddings.

Embeddings represent the semantic meaning of text in a numerical form, allowing semantically similar questions and knowledge chunks to be compared.

The model also converts the user's question into an embedding during retrieval.

## 5. Vector Storage – ChromaDB

Nexa uses ChromaDB as its vector database.

The vector database stores:

- Chunk text
- Numerical embeddings
- Source document metadata
- Unique chunk identifiers

When knowledge documents are indexed, their chunks and embeddings are stored in a persistent ChromaDB collection.

The indexing process also removes stale chunk IDs that are no longer part of the updated document collection.

This prevents outdated chunks from remaining in the knowledge base after reindexing.

The current indexed knowledge base contains:

- 5 source documents
- 13 total chunks

## 6. Semantic Retrieval

When a user asks a question, the system converts it into an embedding using the same BGE embedding model.

ChromaDB compares the question embedding with stored knowledge embeddings and retrieves candidate chunks based on vector similarity.

The retrieval process uses:

1. User question
2. Query embedding
3. ChromaDB similarity search
4. Candidate knowledge chunks

The purpose is to identify knowledge that is semantically related to the user's question, even when the wording differs from the original documents.

## 7. Cross-Encoder Reranking

### Why Reranking Is Needed

Vector similarity retrieval provides relevant candidate chunks, but the initial ranking may not always place the most useful information at the top.

To improve the ordering of retrieved knowledge, Nexa uses a cross-encoder reranker.

### Reranking Model

`BAAI/bge-reranker-v2-m3`

The reranker evaluates the user's question together with each candidate chunk.

Unlike the embedding retrieval stage, which compares independently generated vectors, the cross-encoder evaluates the question and candidate text together.

It produces relevance scores that are used to reorder the candidate chunks.

The final top-ranked chunks are passed to the prompt builder.

### Before and After Reranking Results

| Metric | Before Reranking | After Reranking |
|---|---:|---:|
| Hit Rate@3 | 100% | 100% |
| Precision@3 | 63.89% | 65.28% |
| Recall@3 | 76.18% | 76.87% |
| MRR@3 | 93.75% | 100% |

The results show improvements in Precision@3, Recall@3, and MRR@3 after cross-encoder reranking.

## 8. Prompt Construction

After retrieval and reranking, the selected knowledge chunks are passed to the prompt builder.

The prompt combines:

- Original user question
- Retrieved database schema information
- Table relationships
- Relevant business rules
- Business metric definitions
- SQL examples, when relevant

This context helps the LLM understand how to translate the user's business question into a valid MySQL query.

## 9. Retrieval Evaluation Framework

Nexa includes a custom retrieval benchmark containing 24 manually labelled business questions.

The benchmark is divided into three difficulty levels:

| Difficulty | Number of Questions |
|---|---:|
| Easy | 8 |
| Medium | 8 |
| Hard | 8 |
| **Total** | **24** |

The evaluation uses the following metrics:

### Hit Rate@3

Measures the proportion of questions for which at least one relevant source appears in the top three retrieved sources.

### Precision@3

Measures how many of the top three retrieved sources are relevant.

### Recall@3

Measures how many of the relevant sources are retrieved within the top three results.

### Mean Reciprocal Rank (MRR@3)

Measures how highly the first relevant source is ranked.

A higher MRR indicates that the first relevant result appears closer to the top.

## 10. Top-K Retrieval Experiment

An additional experiment measured how increasing the candidate retrieval size affects source-level recall.

| Retrieval Size | Recall |
|---|---:|
| Recall@3 | 67.57% |
| Recall@10 | 98.13% |
| Recall@20 | 100% |

### Difficulty-wise Results

| Difficulty | Recall@3 | Recall@10 | Recall@20 |
|---|---:|---:|---:|
| Easy | 95.83% | 100% | 100% |
| Medium | 53.12% | 96.88% | 100% |
| Hard | 53.75% | 97.50% | 100% |

### Observations

- Easy questions achieved strong recall even with a small candidate set.
- Medium and hard questions benefited significantly from retrieving more candidates.
- Increasing candidate retrieval to 10 improved coverage substantially.
- Recall@20 reached 100% across all difficulty levels.

**Important:** The current knowledge base contains only 13 chunks. Therefore, Recall@20 effectively represents retrieval of the entire available collection, not a test of a 20-chunk knowledge base.

This experiment measures the embedding-based candidate retrieval stage, not the final cross-encoder reranked results.

## 11. Question-Level Retrieval Error Analysis

A separate analysis was performed to understand retrieval and ranking errors across the 24 benchmark questions.

| Classification | Number of Questions |
|---|---:|
| Correct Retrieval | 10 |
| Ranking Errors | 14 |
| Retrieval Misses | 0 |
| Mixed Errors | 0 |

The analysis identified ranking errors as the main issue.

Some relevant sources were present in the candidate collection but appeared outside the final top three.

**Evaluation limitation:** This error analysis used all 13 indexed chunks as candidates. Therefore, zero retrieval misses in this analysis does not prove that a limited candidate retrieval stage never misses relevant knowledge.

## 12. Current RAG Pipeline Summary

The complete RAG workflow is:

1. Prepare knowledge documents.
2. Split documents into meaningful chunks.
3. Generate embeddings using BGE.
4. Store chunks and embeddings in ChromaDB.
5. Convert the user's question into an embedding.
6. Retrieve candidate chunks using semantic similarity.
7. Rerank candidates using the cross-encoder.
8. Pass relevant knowledge to the prompt builder.
9. Supply the resulting context to the Groq LLM for SQL generation.

## 13. Conclusion

The RAG pipeline enables Nexa to use structured database knowledge while answering natural-language business questions.

Chunking improvements help preserve context, BGE embeddings enable semantic retrieval, ChromaDB provides persistent vector storage, and cross-encoder reranking improves the ordering of retrieved knowledge.

The custom evaluation framework provides measurable evidence of retrieval performance and helps identify areas where retrieval quality can be improved.