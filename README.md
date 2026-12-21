# AI-Powered-data-analysis-assistant
Developed a text to sql rag based system that takes input in natural language and automatically query the database, fetch result and generate output .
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
    A["User asks a question<br/>in natural language"] --> B["FastAPI Backend"]
    B --> C["RAG Retriever"]
    C --> D["BGE Embedding Model"]
    D --> E[("ChromaDB<br/>Knowledge Base")]
    E --> F["Relevant Knowledge Chunks"]
    F --> G["Prompt Builder"]
    G --> H["Groq LLM<br/>SQL Generation"]
    H --> I["SQL Validator<br/>SQLGlot"]
    I --> J["MySQL Database"]
    J --> K["Query Results"]
    K --> L["Groq LLM<br/>Answer Generation"]
    L --> M["Natural Language Response"]
    M --> N["Streamlit Frontend"]
    B --> O[("Query History<br/>MySQL")]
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

**Additional technologies:** LangChain and Docker are potential future integrations. They should not be considered current runtime dependencies unless added to the implementation.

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
### Chunking improvement: actual measured results
We have these results from our experiments:
Metric	Original chunking	Improved chunking
Hit Rate@3	100%	100%
Precision@3	62.50%	63.89%
Recall@3	75.49%	76.18%
MRR@3	91.67%	93.75%
Indexed chunks	15	13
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

The benchmark was also analyzed to identify ranking problems and missing relevant sources.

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

## 📁 Project Structure

```text
conversational-data-assistant/
│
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
│   └── app.py
│
├── tests/
├── docs/
├── .env
├── .gitignore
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

## 🎬 Live Demo

Explore the deployed application and API documentation:

- **Live Application:** [Add deployed frontend URL here]
- **Backend API:** [Add actual Render backend URL here]
- **Swagger API Documentation:** [Add actual Render backend URL followed by /docs]
- **GitHub Repository:** [AI-Powered Data Analysis Assistant](https://github.com/purvisahu2004/AI-Powered-data-analysis-assistant)

*Replace the demo placeholders with the actual deployed URLs before publishing this README.*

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
- Docker-based application packaging.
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
