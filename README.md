### ✨ Nexa – AI Data Intelligence Assistant
Intelligence that speaks your data.

Nexa is a conversational data analysis assistant that lets users query relational business databases in natural language. It uses RAG to retrieve schema and business context, an LLM to generate SQL, SQL validation for safety, and MySQL to return real results — then explains the output in plain language.

### Problem Statement
Business data lives in relational databases, but extracting insights requires SQL knowledge, schema understanding, and query expertise. Non-technical users struggle with questions like:

Which are our top five selling products?

What is the total revenue from completed orders?

Which products have never been ordered?

What percentage of orders have been cancelled?

Nexa lets users ask these questions in everyday language and receive insights directly from the database — no SQL required.

### Architecture
🏗️ System Architecture

The following diagram illustrates the complete workflow of Nexa.

flowchart TD
    A["User asks a question in natural language"] --> B["FastAPI Backend"]
    B --> C["RAG Retriever"]
    C --> D["BGE Embedding Model"]
    D --> E[("ChromaDB Knowledge Base")]
    E --> F["Relevant Knowledge Chunks"]
    F --> G["Prompt Builder"]
    G --> H["Groq LLM - SQL Generation"]
    H --> I["SQL Validator - SQLGlot"]
    I --> J["MySQL Database"]
    J --> K["Query Results"]
    K --> L["Groq LLM - Answer Generation"]
    L --> M["Natural Language Response"]
    M --> N["Streamlit Frontend"]
    B --> O[("Query History - MySQL")]

Pipeline: User question → RAG retrieval (schema, relationships, business rules, SQL examples) → prompt construction → LLM generates MySQL SELECT → SQLGlot validates → read-only MySQL execution → LLM explains actual results → response with supporting records and retrieved context.

### Tech Stack
Technology	Purpose
Python	Core language
FastAPI	Backend API
MySQL	Business database
SQLAlchemy	DB connectivity and execution
Groq API	SQL and answer generation
ChromaDB	Vector database for RAG
Sentence Transformers	Embedding generation
BAAI/bge-small-en-v1.5	Embedding model
SQLGlot	SQL parsing and validation
Streamlit	Frontend
Pandas	Data handling and evaluation
Pydantic Settings	Environment configuration
Docker	Container deployment config
Design note: LangChain is not a runtime dependency. The RAG pipeline is implemented directly.

Key Features
Natural Language to SQL — converts business questions into executable MySQL queries.

RAG Retrieval — retrieves schema, relationships, business definitions, and SQL examples before generation.

SQL Safety Validation — SQLGlot parses generated SQL and rejects non-SELECT operations (DELETE, DROP, UPDATE).

Real-Time Insights — executes validated SELECT queries and explains actual database results.

Empty-Result Handling — when a query returns zero rows, Nexa explains that result instead of claiming insufficient knowledge.

Retrieved Knowledge Transparency — displays the chunks used to generate SQL.

Query History — stores questions, SQL, answers, status, and errors.

Evaluation Framework — benchmarks retrieval and SQL generation quality.

Evaluation
1. RAG Retrieval Evaluation
Benchmark: 24 manually labelled business questions (8 Easy, 8 Medium, 8 Hard). Metrics: Hit Rate@3, Precision@3, Recall@3, MRR@3.

Chunking improvement (measured):

Metric	Original	Improved
Hit Rate@3	100%	100%
Precision@3	62.50%	63.89%
Recall@3	75.49%	76.18%
MRR@3	91.67%	93.75%
Indexed Chunks	15	13
Cross-encoder reranking (historical benchmark):

Metric	Before	After
Hit Rate@3	100%	100%
Precision@3	63.89%	65.28%
Recall@3	76.18%	76.87%
MRR@3	93.75%	100%
Note: The cross-encoder is currently disabled in the runtime pipeline as part of memory optimization. These are historical results, not the deployed configuration.

Top-K retrieval experiment:

Metric	Recall
Recall@3	67.57%
Recall@10	98.13%
Recall@20	100%
Difficulty	Recall@3	Recall@10	Recall@20
Easy	95.83%	100%	100%
Medium	53.12%	96.88%	100%
Hard	53.75%	97.50%	100%
Note: The knowledge base contains 13 chunks from five source documents, so Recall@20 effectively measures retrieval of the entire collection.

Question-level error analysis:

Classification	Questions
Correct Retrieval	10
Ranking Errors	14
Retrieval Misses	0
Mixed Errors	0
The main retrieval issue is relevant sources ranked outside the final top 3, not missed sources.

2. SQL Evaluation
Benchmark: 10 business questions.

Metric	Result
SQL Generation Success Rate	90%
SQL Execution Success Rate	90%
SQL Semantic Accuracy	100%

3. Summary
The evaluation identified ranking issues, measured reranking impact, and quantified how candidate count affects recall. Results show measurable improvements on the current benchmark while highlighting the need for a larger knowledge base and more diverse questions.

Memory Optimization & Deployment
The backend was profiled to find memory-intensive components and reduce unnecessary consumption.

Optimizations Implemented
Lazy loading of the embedding model — SentenceTransformer is imported inside the initialization function; BGE loads only on the first retrieval request, with a thread lock.

Lazy ChromaDB initialization — collection initialization moved into get_collection(); no eager startup initialization.

Cross-encoder reranking disabled — the second transformer model is not loaded at runtime; the implementation is preserved in commented code.

SQLAlchemy pool tuning — pool_size=2, max_overflow=0, pool_timeout=30, pool_recycle=1800, pool_pre_ping=True, echo=False.

Lazy Groq client initialization — client created only on the first LLM request, thread-safe.

Dependency cleanup — removed unused backend packages; frontend and backend requirements are separated; pip install --no-cache-dir in the Docker build.

Memory Measurements (local Windows)
Measurement	RAM
Base Python process	16.87 MB
After importing FastAPI	41.46 MB
After importing SQLAlchemy	56.29 MB
After importing ChromaDB	88.34 MB
After importing Sentence Transformers	423.35 MB
BGE model loaded (isolated)	543.57 MB
Backend worker before lazy loading	450.56 MB
Backend startup after lazy loading	442.58 MB
Backend peak during a real query	602 MB
Startup difference: 450.56 MB → 442.58 MB (~1.77% reduction).

Deployment Implications
The real-query peak of 602 MB exceeds the 512 MB Render limit tested.

The backend is not compatible with a 512 MB instance in its current form.

Startup memory alone is insufficient to judge deployment compatibility.

Further profiling is required; a hosting environment with more memory (e.g., Google Cloud Run with appropriate allocation) is being considered.

All memory figures are local Windows process measurements. Linux container consumption may differ.

Run Locally
Prerequisites: Python 3.10+, MySQL 8.0+, Git, Groq API key.

bash
git clone https://github.com/purvisahu2004/AI-Powered-data-analysis-assistant.git
cd AI-Powered-data-analysis-assistant
python -m venv .venv
# Windows: .venv\Scripts\activate
pip install -r backend/requirements.txt
pip install -r frontend/requirements.txt
Create .env in the project root:

env
DB_HOST=localhost
DB_PORT=3306
DB_NAME=business_analytics
DB_USER=ai_readonly
DB_PASSWORD=your_database_password

HISTORY_DB_HOST=localhost
HISTORY_DB_PORT=3306
HISTORY_DB_USER=history_writer
HISTORY_DB_PASSWORD=your_history_password

GROQ_API_KEY=your_groq_api_key
Never commit .env or expose API keys. The business DB account should be read-only; the history account should have only query-history permissions.

Start the backend:

powershell
$env:PYTHONPATH="backend"
### uvicorn app.main:app --reload --app-dir backend
### API: http://127.0.0.1:8000

### Swagger UI: http://127.0.0.1:8000/docs

Start the frontend (separate terminal):

powershell
### streamlit run frontend/app.py
### Frontend: http://localhost:8501

Docker Deployment
Dockerfile.backend — FastAPI app and backend dependencies.

Dockerfile.frontend — Streamlit app and frontend dependencies.

.dockerignore — excludes virtual environments, secrets, and local ChromaDB data.

Cloud deployment is pending. Docker configuration and memory requirements must be validated in the target hosting environment before publishing live links.

Security Considerations
Generated SQL is validated before execution.

Only SELECT queries are permitted by the current validator.

Business DB uses a dedicated read-only account.

Credentials are stored in environment variables.

Query history uses a separate restricted account.

The current validator provides basic SQL safety checks and is not a complete production security boundary. Query timeouts, table allowlists, resource limits, and stronger SQL policies are future hardening tasks.

### Future Enhancements
Dynamic database schema synchronization.

Stronger SQL safety policies and security evaluation.

Larger SQL and RAG benchmark datasets.

Further embedding-model and inference-memory optimization.

Production deployment with appropriate resource allocation.

Enhanced query performance and caching.

Stronger authentication system to allow only real user to use the application.

Project Structure
text
AI_Powered_Data_analysis_assistant/
├── backend/
│   └── app/
│       ├── api/
│       ├── database/
│       ├── rag/
│       │   └── llm/
│       ├── services/
│       ├── sql/
│       ├── config.py
│       └── main.py
├── data/knowledge/
│   ├── schemas/
│   ├── relationships/
│   ├── business_glossary/
│   ├── business_rules/
│   └── examples/
├── evaluation/
│   ├── retrieval_benchmark.py
│   ├── retrieval_metrics.py
│   ├── run_retrieval_evaluation.py
│   ├── sql_benchmark.py
│   └── sql_evaluator.py
├── frontend/app.py
├── Dockerfile.backend
├── Dockerfile.frontend
└── README.md
Author
Purvi Sahu — B.Tech, Artificial Intelligence and Data Science

GitHub: purvisahu2004

Repository: AI-Powered Data Analysis Assistant

Goal
Nexa bridges the gap between complex relational databases and everyday business users by making data analysis conversational, accessible, and context-aware.
