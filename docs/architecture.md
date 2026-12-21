# Nexa – System Architecture

## 1. Overview

Nexa is an AI-powered Conversational Data Analysis Assistant that enables users to interact with relational business databases using natural language.

The system follows a Retrieval-Augmented Generation (RAG) based Text-to-SQL architecture. It retrieves relevant database knowledge, generates SQL queries using a Large Language Model (LLM), validates the generated SQL, executes the query against MySQL, and converts the results into human-readable responses.

The application is divided into the following major components:

- Streamlit frontend
- FastAPI backend
- RAG retrieval pipeline
- LLM-based SQL generation
- SQL validation and execution
- Natural language answer generation
- Query history management

## 2. High-Level Architecture

```mermaid
flowchart TD
    A["User Question"] --> B["Streamlit Frontend"]
    B --> C["FastAPI Backend"]
    C --> D["RAG Retrieval Pipeline"]
    D --> E["BGE Embedding Model"]
    E --> F[("ChromaDB Knowledge Base")]
    F --> G["Retrieved Knowledge Chunks"]
    G --> H["Cross-Encoder Reranking"]
    H --> I["Prompt Builder"]
    I --> J["Groq LLM - SQL Generation"]
    J --> K["SQLGlot Validator"]
    K --> L[("MySQL Business Database")]
    L --> M["Query Results"]
    M --> N["Groq LLM - Answer Generation"]
    N --> O["Natural Language Answer"]
    O --> B
    C --> P[("MySQL Query History")]
```

## 3. Core Components

### 3.1 Frontend – Streamlit

The Streamlit frontend provides the user interface for interacting with Nexa.

Responsibilities:

- Accept natural-language business questions.
- Send questions to the backend API.
- Display generated answers and database results.
- Display retrieved knowledge sources.
- Show previous query history.

### 3.2 Backend – FastAPI

FastAPI manages the application's backend operations and coordinates communication between the frontend, RAG pipeline, LLM, and databases.

Responsibilities:

- Receive user questions through API endpoints.
- Coordinate retrieval and SQL generation.
- Validate and execute generated SQL.
- Generate final responses.
- Manage query history.

### 3.3 Knowledge Base – ChromaDB

ChromaDB stores vector embeddings and corresponding text chunks generated from the project's knowledge documents.

The knowledge base contains:

- Database schema
- Table relationships
- Business metrics
- Business rules
- Question-to-SQL examples

These documents provide additional context to the LLM so that it can generate SQL queries using the correct tables, columns, relationships, and business definitions.

### 3.4 Embedding Model – BGE

Nexa uses `BAAI/bge-small-en-v1.5` to convert text into numerical vector representations.

The embedding model is used to:

1. Generate embeddings for knowledge chunks.
2. Convert user questions into query embeddings.
3. Retrieve semantically relevant knowledge from ChromaDB.

### 3.5 Cross-Encoder Reranker

Nexa uses `BAAI/bge-reranker-v2-m3` to improve the ranking of retrieved knowledge.

The reranker evaluates the relevance between the user's question and candidate knowledge chunks.

It assigns relevance scores and reorders the retrieved documents so that more relevant information appears earlier in the final retrieval results.

### 3.6 Prompt Builder

The prompt builder combines:

- The user's natural-language question.
- Retrieved knowledge chunks.
- Database schema and business context.

It creates a structured prompt that guides the LLM in generating SQL queries consistent with the available database structure and business rules.

### 3.7 LLM – Groq API

Nexa uses a Groq-hosted LLM for two major tasks.

**SQL Generation:**

- Understand the user's business question.
- Interpret the retrieved database knowledge.
- Generate a MySQL SELECT query.

**Answer Generation:**

- Receive the actual query results.
- Interpret the returned records.
- Generate a clear natural-language explanation.

### 3.8 SQL Validation – SQLGlot

SQLGlot parses the generated SQL and checks whether it satisfies the application's query restrictions.

The current validator allows SELECT queries and rejects prohibited operations such as:

- INSERT
- UPDATE
- DELETE
- DROP

Only queries that pass validation are forwarded for execution.

### 3.9 MySQL Business Database

MySQL stores the actual relational business data.

The generated and validated SQL queries execute against this database using a dedicated read-only database account.

The application retrieves actual database records rather than relying on the LLM to invent numerical answers.

### 3.10 Query History

Nexa maintains a separate query-history mechanism using MySQL.

It stores information such as:

- User question
- Generated SQL query
- Generated answer
- Execution status
- Error information

This allows users to review previous interactions.

## 4. End-to-End Data Flow

The complete execution process follows these steps:

1. **User Input:** The user enters a business question through the Streamlit interface.
2. **API Request:** The frontend sends the question to the FastAPI backend.
3. **Embedding Generation:** The BGE embedding model converts the question into a vector.
4. **Knowledge Retrieval:** ChromaDB retrieves relevant knowledge chunks using vector similarity.
5. **Reranking:** The cross-encoder reranks the candidate chunks according to their relevance to the question.
6. **Prompt Construction:** The prompt builder combines the question and retrieved knowledge.
7. **SQL Generation:** The Groq LLM generates a MySQL SELECT query.
8. **SQL Validation:** SQLGlot parses the generated query and checks the permitted query type.
9. **Database Execution:** The validated query executes against the MySQL business database.
10. **Answer Generation:** The Groq LLM converts the actual query results into a natural-language explanation.
11. **History Storage:** The interaction and execution details are stored in query history.
12. **Result Presentation:** The frontend displays the answer, relevant records, retrieved knowledge, and query history.

## 5. Database Design

Nexa uses two separate database responsibilities.

### Business Database

The business database stores relational business records, including:

- Customers
- Categories
- Products
- Orders
- Order Items
- Payments

The application uses this database to execute analytical SQL queries.

### Query History Database

The history database stores previous user interactions, generated SQL, answers, and execution details.

Separating query history from business data helps keep the business database access restricted.

## 6. RAG Knowledge Base Design

The knowledge base is organized into five categories:

| Knowledge Category | Purpose |
|---|---|
| Database Schema | Defines tables, columns, and data types |
| Table Relationships | Explains primary keys, foreign keys, and join paths |
| Business Metrics | Defines business calculations and KPIs |
| Business Rules | Provides domain-specific query rules |
| SQL Examples | Provides question-to-SQL examples |

These documents are converted into chunks, embedded using BGE, and stored in ChromaDB.

When the knowledge documents change, the vector index must be refreshed to reflect those changes.

## 7. SQL Safety and Reliability

Nexa applies multiple safeguards before executing generated queries:

- SQLGlot-based SQL parsing and validation.
- Restriction to SELECT queries.
- Dedicated read-only business database credentials.
- Separation of query-history database access.
- Answer generation based on actual database results.
- Explicit handling of successful queries that return zero rows.

**Security limitation:** These safeguards provide basic protection but do not constitute a complete production security boundary. Further controls such as table allowlists, query timeouts, resource limits, and stronger SQL policies would be required for production deployment.

## 8. Design Decisions

| Design Decision | Reason |
|---|---|
| RAG architecture | Supplies database and business context to the LLM |
| ChromaDB | Stores and retrieves vectorized knowledge |
| BGE embeddings | Enables semantic retrieval |
| Cross-encoder reranking | Improves relevance ordering |
| Groq API | Supports LLM-based SQL and answer generation |
| SQLGlot | Parses and validates generated SQL |
| MySQL | Stores structured business data |
| FastAPI | Provides backend API functionality |
| Streamlit | Provides an interactive user interface |

## 9. Current Limitations

- Retrieval quality depends on the coverage and accuracy of knowledge documents.
- LLM-generated SQL may require additional validation for complex queries.
- The current SQL validator is not a complete production security solution.
- Changes to database schema or business definitions may require knowledge-base updates.
- LLM API availability and rate limits can affect response generation.

## 10. Conclusion

Nexa combines Retrieval-Augmented Generation, semantic search, cross-encoder reranking, LLM-based SQL generation, and SQL validation to make relational business data accessible through natural language.

Its modular architecture separates knowledge retrieval, SQL generation, database execution, and answer generation, making the system easier to understand, evaluate, and extend.