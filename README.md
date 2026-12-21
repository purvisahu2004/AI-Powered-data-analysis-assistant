# AI-Powered Data Analysis Assistant

Developed a Text-to-SQL and RAG-based system that accepts natural-language business questions, automatically generates SQL queries, retrieves database results, and generates human-readable insights.

# ✨ Nexa – AI Data Intelligence Assistant

### Intelligence that speaks your data.

Nexa is an AI-powered Conversational Data Analysis Assistant that allows users to interact with relational business databases using natural language instead of writing SQL queries manually.

Powered by Retrieval-Augmented Generation (RAG), Large Language Models (LLMs), and SQL validation, Nexa converts business questions into SQL queries, executes them against a MySQL database, and provides clear, human-readable insights based on actual database results.

---

## 🚀 Problem Statement

Businesses collect large amounts of data in relational databases. However, extracting useful insights often requires knowledge of SQL, database schemas, table relationships, and complex queries.

Business users and non-technical teams may struggle to answer simple questions such as:

- Which are our top five selling products?
- What is the total revenue from completed orders?
- Which cities have the highest number of customers?
- Which products have never been ordered?
- What percentage of orders have been cancelled?

Traditionally, answering these questions requires SQL expertise or assistance from a technical team.

**Nexa addresses this problem by allowing users to ask questions in everyday language and receive insights directly from their business database.**

The system uses RAG to retrieve relevant database knowledge, an LLM to generate SQL, SQL validation to enforce query restrictions, and MySQL to retrieve actual business records.

The goal is to make business data more accessible, understandable, and easier to analyze.

---

## 🏗️ System Architecture

The following diagram illustrates the complete workflow of Nexa.

```mermaid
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
```

### 🔄 How It Works

1. **Natural Language Input:** The user enters a business question through the Nexa interface.
2. **Knowledge Retrieval:** The RAG retriever searches ChromaDB for relevant database schema information, business rules, table relationships, and SQL examples.
3. **Prompt Construction:** Retrieved knowledge is combined with the user's question to create a context-aware prompt.
4. **SQL Generation:** The Groq LLM generates a MySQL SELECT query using the retrieved context.
5. **SQL Validation:** SQLGlot parses and validates the generated query. Non-SELECT operations are rejected.
6. **Database Execution:** The validated query executes against the MySQL business database using a read-only database account.
7. **Answer Generation:** The LLM converts the actual query results into a clear natural-language explanation.
8. **Result Presentation:** Nexa displays the answer, supporting database records, retrieved knowledge, and query history.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| FastAPI | Backend API development |
| MySQL | Relational business database |
| SQLAlchemy | Database connectivity and SQL execution |
| Groq API | LLM-powered SQL and answer generation |
| ChromaDB | Vector database for knowledge retrieval |
| Sentence Transformers | Text embedding generation |
| BAAI/bge-small-en-v1.5 | Embedding model |
| SQLGlot | SQL parsing and validation |
| Streamlit | Interactive frontend |
| Pandas | Data handling and evaluation |
| Pydantic Settings | Environment configuration |
| Git & GitHub | Version control |
| Docker | Container-based deployment configuration |

**Additional technologies:** LangChain is not currently a runtime dependency of the application.

---

## 🧠 Key Features

### 1. Natural Language to SQL
Convert everyday business questions into executable MySQL queries.

### 2. Retrieval-Augmented Generation (RAG)
Retrieve relevant schema information, relationships, business definitions, and SQL examples before generating queries.

### 3. SQL Safety Validation
Use SQLGlot to parse generated SQL and reject prohibited operations such as DELETE, DROP, and UPDATE.

### 4. Real-Time Database Insights
Execute validated SELECT queries against MySQL and generate answers from actual database records.

### 5. Context-Aware Empty Result Handling
When a query executes successfully but returns zero rows, Nexa explains the result instead of incorrectly reporting that database knowledge is insufficient.

### 6. Query History
Store previous questions, generated SQL, answers, execution status, and errors for future reference.

### 7. Retrieved Knowledge Transparency
Display the knowledge sources and retrieved chunks used to generate SQL, helping users understand the context behind the result.

### 8. SQL and Retrieval Evaluation
Evaluate SQL generation, execution, semantic correctness, and RAG retrieval quality using benchmark datasets and custom evaluation metrics.

---

## 📊 Evaluation Framework
1. RAG Retrieval Evaluation
Benchmark: 24 manually labelled business questions (8 Easy, 8 Medium, 8 Hard). Metrics: Hit Rate@3, Precision@3, Recall@3, MRR@3.

### Chunking improvement (measured):

Metric	Original	Improved
Hit Rate@3	100%	100%
Precision@3	62.50%	63.89%
Recall@3	75.49%	76.18%
MRR@3	91.67%	93.75%
Indexed Chunks	15	13
Cross-encoder reranking (historical benchmark):

### Metric	Before	After
Hit Rate@3	100%	100%
Precision@3	63.89%	65.28%
Recall@3	76.18%	76.87%
MRR@3	93.75%	100%
Note: The cross-encoder is currently disabled in the runtime pipeline as part of memory optimization. These are historical results, not the deployed configuration.

### Top-K retrieval experiment:

Metric	Recall
Recall@3	67.57%
Recall@10	98.13%
Recall@20	100%
Difficulty	Recall@3	Recall@10	Recall@20
Easy	95.83%	100%	100%
Medium	53.12%	96.88%	100%
Hard	53.75%	97.50%	100%
Note: The knowledge base contains 13 chunks from five source documents, so Recall@20 effectively measures retrieval of the entire collection.

### Question-level error analysis:

Classification	Questions
Correct Retrieval	10
Ranking Errors	14
Retrieval Misses	0
Mixed Errors	0
The main retrieval issue is relevant sources ranked outside the final top 3, not missed sources.

### 2. SQL Evaluation
Benchmark: 10 business questions.

### Metric	Result
SQL Generation Success Rate	90%
SQL Execution Success Rate	90%
SQL Semantic Accuracy	100%
Note: Semantic accuracy was 100% among the nine successfully completed comparisons. One test did not complete. The benchmark is small and does not guarantee production performance.

### 3. Summary
The evaluation identified ranking issues, measured reranking impact, and quantified how candidate count affects recall. Results show measurable improvements on the current benchmark while highlighting the need for a larger knowledge base and more diverse questions.

### Memory Optimization & Deployment
The backend was profiled to find memory-intensive components and reduce unnecessary consumption.

### Optimizations Implemented
Lazy loading of the embedding model — SentenceTransformer is imported inside the initialization function; BGE loads only on the first retrieval request, with a thread lock.

Lazy ChromaDB initialization — collection initialization moved into get_collection(); no eager startup initialization.

Cross-encoder reranking disabled — the second transformer model is not loaded at runtime; the implementation is preserved in commented code.

SQLAlchemy pool tuning — pool_size=2, max_overflow=0, pool_timeout=30, pool_recycle=1800, pool_pre_ping=True, echo=False.

Lazy Groq client initialization — client created only on the first LLM request, thread-safe.

Dependency cleanup — removed unused backend packages; frontend and backend requirements are separated; pip install --no-cache-dir in the Docker build.

### Memory Measurements (local Windows)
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

### Deployment Implications
The real-query peak of 602 MB exceeds the 512 MB Render limit tested.

The backend is not compatible with a 512 MB instance in its current form.

Startup memory alone is insufficient to judge deployment compatibility.

Further profiling is required; a hosting environment with more memory (e.g., Google Cloud Run with appropriate allocation) is being considered.

All memory figures are local Windows process measurements. Linux container consumption may differ.


## 📁 Project Structure

```text
AI_Powered_Data_analysis_assistant/
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── database/
│   │   ├── rag/
│   │   │   └── llm/
│   │   ├── services/
│   │   ├── sql/
│   │   ├── config.py
│   │   └── main.py
│   └── requirements.txt
│
├── data/
│   └── knowledge/
│       ├── schemas/
│       ├── relationships/
│       ├── business_glossary/
│       ├── business_rules/
│       └── examples/
│
├── evaluation/
│   ├── retrieval_benchmark.py
│   ├── retrieval_metrics.py
│   ├── run_retrieval_evaluation.py
│   ├── sql_benchmark.py
│   └── sql_evaluator.py
│
├── frontend/
│   ├── app.py
│   └── requirements.txt
│
├── tests/
├── docs/
├── Dockerfile.backend
├── Dockerfile.frontend
├── .dockerignore
├── .gitignore
├── .env
└── README.md
```

---

## ⚙️ Run Nexa Locally

Follow these steps to run the project on your local machine.

### Prerequisites

- Python 3.10 or later
- MySQL 8.0 or later
- Git
- A Groq API key

### Step 1: Clone the Repository

```bash
git clone https://github.com/purvisahu2004/AI-Powered-data-analysis-assistant.git

cd AI-Powered-data-analysis-assistant
```

### Step 2: Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install -r backend/requirements.txt
```

For the frontend:

```bash
pip install -r frontend/requirements.txt
```

### Step 4: Configure Environment Variables

Create a `.env` file in the project root directory.

Add your own database credentials and Groq API key:

```env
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
```

**Important:** Never commit your `.env` file or expose API keys and database passwords on GitHub.

Configure the MySQL business database and query-history table before starting the application. The business database account should have read-only permissions, while the history account should have only the permissions required for query-history operations.

### Step 5: Start the Backend

Run the following commands from the project root:

```powershell
$env:PYTHONPATH="backend"

uvicorn app.main:app --reload --app-dir backend
```

The FastAPI backend will start at:

```text
http://127.0.0.1:8000
```

### Step 6: Open Swagger UI

Visit:

```text
http://127.0.0.1:8000/docs
```

Use Swagger UI to explore and test the available API endpoints.

### Step 7: Start the Frontend

Open another terminal, activate the virtual environment, and run:

```powershell
streamlit run frontend/app.py
```

The frontend will normally open at:

```text
http://localhost:8501
```

You can now ask Nexa questions about your business database.

---

## 🐳 Docker Deployment

Nexa includes separate Docker configurations for its FastAPI backend and Streamlit frontend.

- `Dockerfile.backend` packages the FastAPI application and backend dependencies.
- `Dockerfile.frontend` packages the Streamlit application and frontend dependencies.
- `.dockerignore` excludes unnecessary files such as local virtual environments, secrets, and local ChromaDB data.

Cloud deployment is still pending. The Docker configuration and memory requirements must be validated in the target hosting environment before publishing live deployment links.

---

## 🎬 Live Demo

Deployment is currently in progress.

- **Live Application:** To be added after deployment.
- **Backend API:** To be added after deployment.
- **Swagger API Documentation:** To be added after deployment.
- **GitHub Repository:** [AI-Powered Data Analysis Assistant](https://github.com/purvisahu2004/AI-Powered-data-analysis-assistant)

---

## 🔐 Security Considerations

- Generated SQL is validated before execution.
- Only SELECT queries are permitted by the current SQL validator.
- The business database uses a dedicated read-only account.
- API credentials and database passwords are stored in environment variables.
- Query history uses a separate database account with restricted permissions.

The current validator provides basic SQL safety checks; it is not a complete production security boundary. Additional controls such as query timeouts, table allowlists, resource limits, and stronger SQL policies are future hardening tasks.

---

## 🔮 Future Enhancements

- Dynamic database schema synchronization.
- Stronger SQL safety policies and security evaluation.
- More extensive SQL and RAG benchmark datasets.
- Further embedding-model and inference-memory optimization.
- Production deployment with appropriate resource allocation.
- Improved deployment and production monitoring.
- Enhanced query performance and caching.

---

## 👩‍💻 Author

**Purvi Sahu**

B.Tech – Artificial Intelligence and Data Science

GitHub: [purvisahu2004](https://github.com/purvisahu2004)

---

### ⭐ Project Goal

Nexa aims to bridge the gap between complex relational databases and everyday business users by making data analysis conversational, accessible, and context-aware.
