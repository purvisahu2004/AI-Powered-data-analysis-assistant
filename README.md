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

Nexa includes a custom evaluation framework to assess the quality of its Retrieval-Augmented Generation (RAG) retrieval and SQL generation pipeline.

### Chunking Improvement: Actual Measured Results

| Metric | Original Chunking | Improved Chunking |
|---|---:|---:|
| Hit Rate@3 | 100% | 100% |
| Precision@3 | 62.50% | 63.89% |
| Recall@3 | 75.49% | 76.18% |
| MRR@3 | 91.67% | 93.75% |
| Indexed Chunks | 15 | 13 |

### 1. RAG Retrieval Evaluation

A benchmark of **24 manually labelled business questions** was created to evaluate retrieval performance across three difficulty levels:

- Easy: 8 questions
- Medium: 8 questions
- Hard: 8 questions

The benchmark evaluates retrieval using Hit Rate@3, Precision@3, Recall@3, and Mean Reciprocal Rank (MRR@3).

#### Before and After Cross-Encoder Reranking

| Metric | Before Reranking | After Reranking |
|---|---:|---:|
| Hit Rate@3 | 100% | 100% |
| Precision@3 | 63.89% | 65.28% |
| Recall@3 | 76.18% | 76.87% |
| MRR@3 | 93.75% | 100% |

**Key observations:**

- Cross-encoder reranking improved Precision@3 and Recall@3.
- MRR@3 improved from 93.75% to 100%, indicating better ranking of the first relevant source.
- Hit Rate@3 remained at 100%.

*Note: These are results from the earlier reranking evaluation. The cross-encoder is currently disabled in the runtime retrieval pipeline as part of memory optimization. These historical benchmark results should not be interpreted as the performance of the currently deployed retrieval configuration.*

#### Top-K Retrieval Experiment

An additional experiment evaluated how increasing the number of retrieved candidate chunks affects source-level recall.

| Metric | Recall |
|---|---:|
| Recall@3 | 67.57% |
| Recall@10 | 98.13% |
| Recall@20 | 100% |

**Difficulty-wise Recall**

| Difficulty | Recall@3 | Recall@10 | Recall@20 |
|---|---:|---:|---:|
| Easy | 95.83% | 100% | 100% |
| Medium | 53.12% | 96.88% | 100% |
| Hard | 53.75% | 97.50% | 100% |

**Key observations:**

- Increasing candidate retrieval from 3 to 10 substantially improved recall.
- Medium and hard questions benefited most from retrieving additional candidates.
- Recall@20 reached 100% across all difficulty levels.

*Note: The knowledge base currently contains 13 chunks from five source documents. Therefore, Recall@20 effectively measures retrieval of the entire available collection.*

#### Question-Level Retrieval Error Analysis

| Classification | Number of Questions |
|---|---:|
| Correct Retrieval | 10 |
| Ranking Errors | 14 |
| Retrieval Misses | 0 |
| Mixed Errors | 0 |

The analysis identified relevant sources ranked outside the final top 3 as the main retrieval issue.

*Note: Candidate retrieval for this analysis included all 13 indexed chunks. Therefore, zero retrieval misses applies to this full-collection analysis and does not establish that a limited candidate search never misses a relevant source.*

### 2. SQL Evaluation

A benchmark of 10 business questions evaluates:

- SQL generation success rate
- SQL execution success rate
- SQL semantic accuracy

Latest completed evaluation report:

| Metric | Result |
|---|---:|
| SQL Generation Success Rate | 90% |
| SQL Execution Success Rate | 90% |
| SQL Semantic Accuracy | 100% |

**Note:** Semantic accuracy was 100% among the nine successfully completed reference comparisons. One test did not complete successfully. The benchmark is relatively small, and these results should not be interpreted as a guarantee of production performance.

### 3. Evaluation Summary

The evaluation framework helped identify retrieval ranking issues, measure the impact of cross-encoder reranking, and understand how candidate retrieval size affects recall.

The results demonstrate measurable improvements in retrieval ranking and coverage on the current benchmark while highlighting opportunities for further evaluation with a larger knowledge base and more diverse business questions.

---

## ⚡ Memory Optimization and Backend Performance

During deployment preparation, the backend was profiled to identify memory-intensive components and reduce unnecessary resource consumption.

The initial measurements showed that loading embedding and retrieval dependencies at application startup consumed significant memory.

The following optimizations were implemented.

### 1. Lazy Loading of the Embedding Model

- Moved the `SentenceTransformer` import inside the embedding model initialization function.
- The BGE embedding model is loaded only when the first retrieval request requires it.
- Added a thread lock to prevent multiple simultaneous model initializations.
- The existing BGE embedding model was retained to preserve the retrieval approach.

### 2. Lazy Initialization of ChromaDB

- Moved ChromaDB initialization into a dedicated `get_collection()` function.
- ChromaDB is initialized only when a retrieval request needs the knowledge collection.
- Added a thread lock to avoid duplicate initialization.
- Removed unnecessary eager initialization during backend startup.

### 3. Cross-Encoder Reranking Disabled

- Temporarily disabled cross-encoder model loading and reranking in the runtime pipeline.
- Preserved the previous reranking implementation in commented code for future use.
- The retrieval pipeline currently uses the top candidate documents directly.
- This avoids loading a second transformer model during normal query processing.

### 4. SQLAlchemy Connection Pool Optimization

Updated the SQLAlchemy connection pools for both business and query-history database connections.

| Setting | Configuration |
|---|---:|
| `pool_size` | 2 |
| `max_overflow` | 0 |
| `pool_timeout` | 30 seconds |
| `pool_recycle` | 1800 seconds |
| `pool_pre_ping` | True |
| `echo` | False |

This limits the number of pooled database connections and disables unnecessary SQL statement logging.

### 5. Lazy Groq Client Initialization

- The Groq client is initialized only when an LLM request is made.
- Added thread-safe initialization.
- Avoids unnecessary client initialization during backend startup.

### 6. Backend Dependency Optimization

- Removed unused backend dependencies, including frontend-only and unnecessary packages.
- Kept frontend dependencies separate from backend requirements.
- Used `pip install --no-cache-dir` in the Docker backend build configuration to avoid retaining pip's download cache in the image.

### Memory Benchmark: Before and After Optimization

The following measurements were collected during local Windows testing.

#### A. Initial Memory Measurements

| Measurement | RAM |
|---|---:|
| Base Python process | 16.87 MB |
| After importing FastAPI | 41.46 MB |
| After importing SQLAlchemy | 56.29 MB |
| After importing ChromaDB | 88.34 MB |
| After importing Sentence Transformers | 423.35 MB |
| BGE model loaded in isolated process | 543.57 MB |
| BGE retrieval process | 584.54 MB |
| Backend worker before lazy-loading changes | 450.56 MB |

#### B. Memory After Optimization

| Measurement | RAM |
|---|---:|
| Backend startup after lazy-loading changes | 442.58 MB |
| Backend worker in a later fresh-process test | 441.93 MB |
| Backend worker in a separate post-query test | 410.82 MB |
| Backend peak during a real query | **602 MB** |

#### C. Overall Comparison

| Metric | Initial Backend Startup | Optimized Backend Startup |
|---|---:|---:|
| Memory Usage | 450.56 MB | 442.58 MB |

**Measured startup difference:**

- Initial startup: 450.56 MB
- Optimized startup: 442.58 MB
- Difference: 7.98 MB
- Approximate reduction: 1.77%

**Final real-query observation:**

The backend reached **602 MB during a real query**, despite the startup optimizations.

The startup and peak measurements are separate observations from local tests, and the post-query measurement of 410.82 MB came from another run. They should not be treated as a single controlled before-and-after experiment.

### Deployment Implications

The memory optimization work reduced unnecessary eager initialization and disabled the cross-encoder in the runtime pipeline.

However, the real-query peak of 602 MB exceeded the 512 MB memory limit of the Render instance originally tested.

Therefore:

- The current backend cannot be considered compatible with a 512 MB hosting instance.
- Startup memory alone is not sufficient to determine deployment compatibility.
- Further profiling and optimization are required.
- A hosting environment with more memory, such as Google Cloud Run with an appropriately configured memory allocation, is being considered.

*All memory figures above are local Windows process measurements. Actual Linux container memory consumption may differ.*

---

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
