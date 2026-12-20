

import os
import requests
import streamlit as st
import pandas as pd
from datetime import datetime

# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="NEXA | AI Data Intelligence",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded"
)

API_URL = os.getenv("API_URL", "http://127.0.0.1:8000").rstrip("/")

# =========================================================
# COLOUR SYSTEM AND CUSTOM CSS
# =========================================================

st.markdown("""
<style>

/* ---------- GLOBAL PAGE ---------- */

.stApp {
    background: #F6F7FC;
    color: #24213B;
}

[data-testid="stHeader"] {
    background: rgba(246, 247, 252, 0.95);
}

[data-testid="stMain"] {
    background: #F6F7FC;
}

.block-container {
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 7rem;
}

/* Make normal text readable */
.stApp p,
.stApp label,
.stApp li,
.stApp h1,
.stApp h2,
.stApp h3,
.stApp h4,
.stApp [data-testid="stMarkdownContainer"] {
    color: #24213B;
}

/* ---------- SIDEBAR ---------- */

[data-testid="stSidebar"] {
    background: #EFEDFF;
    border-right: 1px solid #E0DDF5;
}

[data-testid="stSidebar"] * {
    color: #292442 !important;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #38277F !important;
}

[data-testid="stSidebar"] button {
    background: #FFFFFF !important;
    color: #392C78 !important;
    border: 1px solid #DCD5FA !important;
    border-radius: 10px !important;
}

[data-testid="stSidebar"] button:hover {
    background: #E3DEFF !important;
    border-color: #7964D8 !important;
}

/* ---------- BRAND ---------- */

.brand {
    display: flex;
    align-items: center;
    gap: 12px;
    margin-bottom: 22px;
}

.brand-logo {
    width: 48px;
    height: 48px;
    border-radius: 15px;
    background: linear-gradient(135deg, #7256E8, #347DEB);
    color: white !important;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 25px;
    font-weight: 800;
    box-shadow: 0 5px 15px rgba(93, 76, 205, 0.22);
}

.brand-name {
    font-size: 25px;
    font-weight: 850;
    letter-spacing: 2px;
    color: #30266F !important;
    line-height: 1.1;
}

.brand-tagline {
    font-size: 10px;
    color: #716B91 !important;
    letter-spacing: 1.4px;
    margin-top: 4px;
}

/* ---------- HERO ---------- */

.hero {
    background: linear-gradient(120deg, #382878 0%, #5141A5 52%, #3275D9 100%);
    padding: 34px 38px;
    border-radius: 22px;
    margin-bottom: 25px;
    box-shadow: 0 12px 30px rgba(66, 55, 143, 0.15);
}

.hero-label {
    color: #D8D0FF !important;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 2px;
    margin-bottom: 10px;
}

.hero h1 {
    color: #FFFFFF !important;
    font-size: 34px;
    font-weight: 800;
    margin: 0 0 10px 0;
    line-height: 1.3;
}

.hero p {
    color: #F0EDFF !important;
    font-size: 15px;
    margin: 0;
    line-height: 1.7;
}

/* ---------- SECTION HEADINGS ---------- */

.section-heading {
    font-size: 21px;
    font-weight: 750;
    color: #30266F !important;
    margin-top: 24px;
    margin-bottom: 13px;
}

.muted-text {
    color: #6D6984 !important;
    font-size: 13px;
}

/* ---------- FEATURE CARDS ---------- */

.feature-card {
    background: #FFFFFF;
    border: 1px solid #E7E5F3;
    border-radius: 16px;
    padding: 20px;
    min-height: 125px;
    box-shadow: 0 4px 14px rgba(40, 32, 95, 0.04);
}

.feature-icon {
    font-size: 23px;
    margin-bottom: 9px;
}

.feature-title {
    font-size: 15px;
    font-weight: 750;
    color: #30266F !important;
    margin-bottom: 5px;
}

.feature-description {
    font-size: 12px;
    color: #716D85 !important;
    line-height: 1.6;
}

/* ---------- BUTTONS ---------- */

.stButton > button {
    background: #FFFFFF !important;
    color: #3E327D !important;
    border: 1px solid #DCD7F2 !important;
    border-radius: 11px !important;
    font-weight: 650 !important;
    min-height: 42px;
    transition: 0.2s ease;
}

.stButton > button p,
.stButton > button span {
    color: #3E327D !important;
}

.stButton > button:hover {
    background: #EEEAFE !important;
    border-color: #7964D8 !important;
}

/* ---------- CHAT MESSAGES ---------- */

[data-testid="stChatMessage"] {
    background: #FFFFFF !important;
    border: 1px solid #E7E5F3 !important;
    border-radius: 16px !important;
    padding: 16px !important;
    margin-bottom: 14px !important;
    box-shadow: 0 3px 12px rgba(40, 32, 95, 0.035);
}

[data-testid="stChatMessage"] p,
[data-testid="stChatMessage"] li,
[data-testid="stChatMessage"] span {
    color: #29253F !important;
    line-height: 1.7;
}

[data-testid="stChatMessage"] code {
    color: #4937A0 !important;
    background: #F0EDFF !important;
}

/* ---------- CHAT INPUT ---------- */

[data-testid="stChatInput"] {
    background: #FFFFFF !important;
    border: 2px solid #DCD6F7 !important;
    border-radius: 17px !important;
    box-shadow: 0 5px 18px rgba(50, 38, 110, 0.08);
}

[data-testid="stChatInput"]:focus-within {
    border-color: #7158D9 !important;
    box-shadow: 0 0 0 3px rgba(113, 88, 217, 0.12) !important;
}

[data-testid="stChatInput"] textarea {
    color: #211D38 !important;
    -webkit-text-fill-color: #211D38 !important;
    background: #FFFFFF !important;
    caret-color: #5B43C2 !important;
    font-size: 15px !important;
}

[data-testid="stChatInput"] textarea::placeholder {
    color: #77728E !important;
    -webkit-text-fill-color: #77728E !important;
    opacity: 1 !important;
}

[data-testid="stChatInput"] button {
    background: #6049C7 !important;
    border-radius: 10px !important;
}

[data-testid="stChatInput"] button svg {
    color: #FFFFFF !important;
    fill: #FFFFFF !important;
}

/* ---------- TABS ---------- */

.stTabs [data-baseweb="tab-list"] {
    background: #ECEAF7;
    border-radius: 12px;
    padding: 5px;
    gap: 5px;
}

.stTabs [data-baseweb="tab"] {
    color: #514B6C !important;
    border-radius: 9px;
    padding: 10px 17px;
    font-weight: 650;
}

.stTabs [data-baseweb="tab"] p {
    color: #514B6C !important;
}

.stTabs [aria-selected="true"] {
    background: #FFFFFF !important;
    color: #4935A8 !important;
    box-shadow: 0 2px 7px rgba(30, 25, 75, 0.08);
}

.stTabs [aria-selected="true"] p {
    color: #4935A8 !important;
}

/* ---------- INPUT FIELDS ---------- */

.stTextInput input,
.stTextArea textarea,
.stNumberInput input {
    color: #211D38 !important;
    -webkit-text-fill-color: #211D38 !important;
    background: #FFFFFF !important;
    border: 1px solid #DAD6EC !important;
    border-radius: 10px !important;
}

.stTextInput input::placeholder,
.stTextArea textarea::placeholder {
    color: #77728E !important;
    -webkit-text-fill-color: #77728E !important;
    opacity: 1 !important;
}

/* ---------- DATAFRAMES ---------- */

[data-testid="stDataFrame"] {
    border: 1px solid #E0DDED;
    border-radius: 12px;
    overflow: hidden;
}

/* ---------- CODE BLOCKS ---------- */

[data-testid="stCode"] {
    border: 1px solid #DDD8F2;
    border-radius: 12px;
}

[data-testid="stCode"] pre {
    color: #29253F !important;
}

/* ---------- ALERTS ---------- */

[data-testid="stAlert"] {
    border-radius: 12px;
}

/* ---------- STATUS ---------- */

.status-pill {
    display: inline-block;
    border-radius: 30px;
    padding: 7px 13px;
    font-size: 12px;
    font-weight: 700;
}

.status-online {
    background: #DDF7E9;
    color: #12683C !important;
}

.status-offline {
    background: #FCE5E5;
    color: #A32B35 !important;
}

/* ---------- FOOTER ---------- */

.footer {
    text-align: center;
    padding: 22px 0 10px;
    color: #85809B !important;
    font-size: 12px;
    border-top: 1px solid #E8E5F2;
    margin-top: 35px;
}

/* ---------- SPINNER ---------- */

.stSpinner > div {
    border-top-color: #6049C7 !important;
}

/* ---------- RESPONSIVE ---------- */

@media (max-width: 768px) {
    .hero {
        padding: 25px 20px;
    }

    .hero h1 {
        font-size: 26px;
    }

    .block-container {
        padding-left: 1rem;
        padding-right: 1rem;
    }
}

/* AI Answer Box */

/* Compact and readable AI answer */
.answer-box {
    background: #10382B !important;
    color: #FFFFFF !important;
    padding: 16px 20px !important;
    border-radius: 12px !important;
    margin: 0 0 10px 0 !important;
    font-size: 15px !important;
    font-weight: 500 !important;
    line-height: 1.55 !important;
    white-space: normal !important;
    overflow-wrap: anywhere;
}

.answer-box * {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    margin-top: 0 !important;
    margin-bottom: 5px !important;
    line-height: 1.55 !important;
}

.answer-box p:last-child {
    margin-bottom: 0 !important;
}



/* FORCE ALL AI ANSWER TEXT TO WHITE */

.answer-box,
.answer-box p,
.answer-box div,
.answer-box span,
.answer-box li,
.answer-box ul,
.answer-box ol,
.answer-box strong,
.answer-box b,
.answer-box em,
.answer-box h1,
.answer-box h2,
.answer-box h3 {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}

.answer-box {
    background: #10382B !important;
    padding: 10px !important;
    border-radius: 10px !important;
    line-height: 1.9 !important;
    font-size: 16px !important;
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# SESSION STATE
# =========================================================

if "messages" not in st.session_state:
    st.session_state.messages = []

if "pending_question" not in st.session_state:
    st.session_state.pending_question = None


# =========================================================
# API FUNCTIONS
# =========================================================

def check_backend():
    try:
        response = requests.get(
            f"{API_URL}/health",
            timeout=3
        )
        return response.status_code == 200
    except requests.RequestException:
        return False


def ask_backend(question):
    try:
        response = requests.post(
            f"{API_URL}/api/query/",
            json={"question": question},
            timeout=180
        )

        response.raise_for_status()
        return response.json()

    except requests.Timeout:
        return {
            "success": False,
            "error": "The request took too long. Please try again."
        }

    except requests.ConnectionError:
        return {
            "success": False,
            "error": "Cannot connect to FastAPI. Please check whether the backend is running."
        }

    except requests.HTTPError:
        try:
            error_detail = response.json()
        except Exception:
            error_detail = response.text

        return {
            "success": False,
            "error": f"Backend error: {error_detail}"
        }

    except Exception as error:
        return {
            "success": False,
            "error": str(error)
        }


def get_query_history():
    try:
        response = requests.get(
            f"{API_URL}/api/history/",
            params={"limit": 10},
            timeout=5
        )

        if response.status_code == 200:
            return response.json()

    except requests.RequestException:
        pass

    return []


# =========================================================
# DISPLAY BRAND
# =========================================================

st.markdown("""
<div class="brand">
    <div class="brand-logo">N</div>
    <div>
        <div class="brand-name">NEXA</div>
        <div class="brand-tagline">AI DATA INTELLIGENCE</div>
    </div>
</div>
""", unsafe_allow_html=True)


# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:

    st.markdown("## ✦ Your Workspace")
    st.caption("Your intelligent business data companion")

    st.divider()


    st.markdown("### ✨ Quick Actions")

    if st.button("＋ New Conversation", use_container_width=True):
        st.session_state.messages = []
        st.session_state.pending_question = None
        st.rerun()

    st.markdown("### 💡 Try These Questions")

    quick_questions = [
        "Which product category generates the highest revenue?",
        "Show me the top 5 selling products.",
        "How many customers are in each city?",
        "What is the total number of orders?",
        "Which customers have placed more than two orders?"
    ]

    for index, question in enumerate(quick_questions):
        if st.button(
            question,
            key=f"quick_{index}",
            use_container_width=True
        ):
            st.session_state.pending_question = question
            st.rerun()

    st.divider()

    st.markdown("### 🕘 Recent Queries")

    history = get_query_history()

    if isinstance(history, dict):
        history = history.get("history", history.get("data", []))

    if isinstance(history, list) and history:
        for index, item in enumerate(history[:5]):
            previous_question = item.get("user_question", "Previous query")

            with st.expander(previous_question[:55]):
                st.caption(
                    str(item.get("created_at", ""))
                )
                st.write(item.get("answer", "No saved answer available."))
    else:
        st.caption("Your recent queries will appear here.")

    st.divider()

    st.markdown("### 🔐 Data Security")
    st.caption(
        "Nexa uses a read-only database connection "
        "for business data queries."
    )


# =========================================================
# HERO SECTION
# =========================================================

st.markdown("""
<div class="hero">
    <div class="hero-label">✦ INTELLIGENCE THAT SPEAKS YOUR DATA</div>
    <h1>Make your data tell its story.</h1>
    <p>
        Ask questions in simple language. Nexa understands your business
        database, generates SQL, and transforms real records into meaningful insights.
    </p>
</div>
""", unsafe_allow_html=True)


# =========================================================
# FEATURE CARDS
# =========================================================

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">🧠</div>
        <div class="feature-title">RAG Intelligence</div>
        <div class="feature-description">
            Retrieves relevant database knowledge and business rules.
        </div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">⚡</div>
        <div class="feature-title">Natural Language to SQL</div>
        <div class="feature-description">
            Converts your questions into database queries.
        </div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">📊</div>
        <div class="feature-title">Business Insights</div>
        <div class="feature-description">
            Understand your actual database results in simple language.
        </div>
    </div>
    """, unsafe_allow_html=True)


# =========================================================
# HELPER: DISPLAY QUERY RESULT
# =========================================================

def display_result(result, widget_key="default"):

    if not isinstance(result, dict):
        st.error("The backend returned an unexpected response.")
        st.write(result)
        return

    if not result.get("success", False):

        error_message = result.get(
            "error",
            result.get("message", "Something went wrong.")
        )

        st.error(f"Unable to answer: {error_message}")

        if result.get("generated_sql"):
            with st.expander("View generated SQL"):
                st.code(result["generated_sql"], language="sql")

        return

    answer = result.get("answer", "No answer was returned.")
    generated_sql = result.get("generated_sql", "")
    retrieved_sources = result.get("retrieved_sources", [])
    retrieved_chunks = result.get("retrieved_chunks", [])
    data = result.get("data", [])
    row_count = result.get("row_count", len(data) if isinstance(data, list) else 0)

    st.markdown(
        '<div class="section-heading">✦ Here is what your data reveals</div>',
        unsafe_allow_html=True
    )

    import html

    st.markdown(
        f'<div class="answer-box">{html.escape(str(answer))}</div>',
        unsafe_allow_html=True
    )

    metric1, metric2 = st.columns(2)

    with metric1:
        st.metric("Records Returned", row_count)

    with metric2:
        st.metric(
            "Knowledge Sources",
            len(retrieved_sources) if isinstance(retrieved_sources, list) else 0
        )

    st.markdown("")

    tab_answer, tab_sql, tab_knowledge, tab_records = st.tabs([
        "💡 Answer",
        "⌘ SQL Query",
        "🧠 Knowledge",
        "📊 Records"
    ])

    with tab_answer:
        st.markdown("### Business Insight")
        st.write(answer)

        st.caption(
            "This answer is generated using the results returned by your business database."
        )

    with tab_sql:
        st.markdown("### Generated SQL")

        if generated_sql:
            st.code(generated_sql, language="sql")
            st.caption("SQL generated by the language model and passed through validation.")
        else:
            st.info("No SQL query is available.")

    with tab_knowledge:
        st.markdown("### Retrieved Knowledge")

        if retrieved_sources:
            st.markdown("**Knowledge sources used:**")

            for source in retrieved_sources:
                st.write(f"📄 {source}")

        if retrieved_chunks:
            for index, chunk in enumerate(retrieved_chunks):
                with st.expander(f"Retrieved chunk {index + 1}"):

                    if isinstance(chunk, dict):
                        st.markdown(
                            f"**Source:** {chunk.get('source', 'Unknown')}"
                        )
                        st.markdown(
                            f"**Category:** {chunk.get('category', 'Unknown')}"
                        )

                        if chunk.get("distance") is not None:
                            st.caption(
                                f"Distance: {chunk.get('distance')}"
                            )

                        st.write(chunk.get("content", ""))
                    else:
                        st.write(chunk)
        elif not retrieved_sources:
            st.info("No retrieval information was returned.")

    with tab_records:
        st.markdown("### Database Records")

        if isinstance(data, list) and data:

            if all(isinstance(row, dict) for row in data):
                dataframe = pd.DataFrame(data)
                st.dataframe(
                    dataframe,
                    use_container_width=True,
                    hide_index=True
                )

                csv_data = dataframe.to_csv(index=False).encode("utf-8")

                st.download_button(
                    "⬇ Download CSV",
                    data=csv_data,
                    file_name="nexa_query_results.csv",
                    mime="text/csv",
                    key=f"download_csv_{widget_key}"
                )
            else:
                st.write(data)

        else:
            st.info("No matching records were returned by the database.")


# =========================================================
# CHAT HISTORY
# =========================================================

st.markdown(
    '<div class="section-heading">💬 Your Conversation</div>',
    unsafe_allow_html=True
)

if not st.session_state.messages:

    st.markdown("""
    <p class="muted-text">
        Welcome to Nexa! Start by asking a question about your business data.
    </p>
    """, unsafe_allow_html=True)

for index, message in enumerate(st.session_state.messages):

    with st.chat_message(message["role"]):

        if message["role"] == "user":
            st.markdown(message["content"])

        else:
            display_result(
                message["content"],
                widget_key=f"history_{index}"
            )
# =========================================================
# PROCESS A QUESTION
# =========================================================

def process_question(question):

    question = question.strip()

    if len(question) < 2:
        st.warning("Please enter a question with at least two characters.")
        return

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):

        with st.spinner(
            "Nexa is understanding your question and analysing your data..."
        ):
            result = ask_backend(question)

        display_result(
        result,
        widget_key=f"live_{len(st.session_state.messages)}"
        )

    st.session_state.messages.append({
        "role": "assistant",
        "content": result
    })


# =========================================================
# CHAT INPUT
# =========================================================

user_question = st.chat_input(
    "Ask anything about your business data..."
)

if st.session_state.pending_question:

    question = st.session_state.pending_question
    st.session_state.pending_question = None

    process_question(question)

elif user_question:

    process_question(user_question)


# =========================================================
# FOOTER
# =========================================================

st.markdown("""
<div class="footer">
    <b>NEXA</b> · Intelligence that speaks your data
    <br>
    
</div>
""", unsafe_allow_html=True)
