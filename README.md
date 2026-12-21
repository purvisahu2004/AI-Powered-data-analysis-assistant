# ✨ Nexa – AI-Powered Data Intelligence Assistant

Nexa is an AI-powered conversational data analysis assistant that allows users to query business databases using natural language. It combines Retrieval-Augmented Generation (RAG) with Text-to-SQL to generate, validate, and execute SQL queries and return easy-to-understand answers.

## Problem Statement

Business users often depend on technical teams to retrieve information from databases. Nexa simplifies this process by allowing users to ask questions in natural language instead of writing SQL manually.

## Architecture

1. User submits a business question.
2. RAG retrieves relevant database schemas, business rules, and SQL examples from ChromaDB.
3. Groq LLM generates an SQL query.
4. SQLGlot validates the query to allow only SELECT statements.
5. The query executes against MySQL.
6. The LLM converts the results into a natural-language response.
7. Query history and retrieved sources are displayed.

## Technology Stack

- **Backend:** Python, FastAPI, SQLAlchemy
- **Frontend:** Streamlit
- **Database:** MySQL
- **Vector Database:** ChromaDB
- **AI/LLM:** Groq, BGE Embeddings
- **SQL Validation:** SQLGlot
- **Deployment Configuration:** Docker, Render

## Key Features

- Natural-language to SQL conversion.
- RAG-based retrieval of business knowledge.
- SQL validation and read-only database access.
- Natural-language answers based on database results.
- Query history tracking.
- Retrieved document and source visibility.
- Improved document chunking and retrieval.

## Evaluation Results

**RAG Retrieval**
- Recall@3: 67.57%
- Recall@10: 98.13%
- Recall@20: 100%

**SQL Evaluation**
- SQL generation success: 90%
- SQL execution success: 90%
- Semantic accuracy on successful comparisons: 100%

**Chunking Optimization**
- Improved chunk count from 15 to 13.
- MRR@3 improved from 0.9167 to 0.9375.

## Memory Optimization

- Initial backend startup: 450.56 MB
- Optimized backend startup: 442.58 MB
- Memory saved: **7.98 MB (1.77%)**
- Locally measured query peak: **602 MB**

The initial Render deployment failed with an Out of Memory error on its 512 MB instance.

## Project Structure

```text
Nexa/
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── database/
│   │   ├── rag/
│   │   ├── services/
│   │   └── sql/
│   └── requirements.txt
├── frontend/
│   ├── app.py
│   └── requirements.txt
├── data/
│   └── knowledge/
├── evaluation/
├── docs/
├── tests/
├── Dockerfile.backend
├── Dockerfile.frontend
├── .dockerignore
└── README.md
```

## Run Locally

**1. Clone the repository**

```bash
git clone https://github.com/purvisahu2004/AI-Powered-data-analysis-assistant.git
cd AI-Powered-data-analysis-assistant
```

**2. Install backend dependencies**

```bash
pip install -r backend/requirements.txt
```

**3. Start the backend**

```powershell
$env:PYTHONPATH="backend"
uvicorn app.main:app --reload --app-dir backend
```

**4. Install frontend dependencies and start Streamlit**

```bash
pip install -r frontend/requirements.txt
streamlit run frontend/app.py
```

Configure the required database credentials and Groq API key in your `.env` file before running.

## Future Improvements

- Optimize model memory consumption.
- Improve retrieval accuracy on complex business questions.
- Complete cloud deployment.
- Add authentication and user-level access control.

## Author

**Purvi Sahu**  
B.Tech – Artificial Intelligence and Data Science

GitHub: [purvisahu2004](https://github.com/purvisahu2004)
