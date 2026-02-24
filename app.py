import streamlit as st
from llm import generate_sql

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="SQL Query Generator",
    page_icon="🗄️",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
.main-title {
    font-size: 34px;
    font-weight: 600;
    margin-bottom: 5px;
}

.subtitle {
    color: #9ca3af;
    margin-bottom: 20px;
}

.section-box {
    background-color: #1f2937;
    padding: 20px;
    border-radius: 10px;
    border: 1px solid #374151;
}

.history-box {
    background-color: #111827;
    padding: 15px;
    border-radius: 10px;
    border: 1px solid #374151;
    margin-bottom: 15px;
}

.stButton > button {
    border-radius: 8px;
    padding: 8px 16px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------
st.markdown('<div class="main-title">🗄️ SQL Query Generator</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Convert Natural Language into SQL Code</div>', unsafe_allow_html=True)
st.divider()

# ---------------- SESSION STATE ----------------
if "history" not in st.session_state:
    st.session_state.history = []

# ---------------- MAIN LAYOUT ----------------
left_col, right_col = st.columns([1, 1], gap="large")

# ---------------- LEFT SIDE ----------------
with left_col:
    st.markdown("### 📝 Enter Request")

    question = st.text_area(
        "",
        placeholder="Example: Create a table with 5 employees",
        height=150
    )

    btn1, btn2 = st.columns(2)

    with btn1:
        generate = st.button("Generate SQL")

    with btn2:
        clear = st.button("Clear History")

# ---------------- GENERATE LOGIC ----------------
if generate and question.strip() != "":
    with st.spinner("Generating SQL..."):
        sql_query = generate_sql(question)

    st.session_state.history.insert(0, {
        "question": question,
        "sql": sql_query
    })

# ---------------- RIGHT SIDE OUTPUT ----------------
with right_col:
    st.markdown("### 📤 Output")

    if st.session_state.history:
        latest = st.session_state.history[0]

        st.markdown('<div class="section-box">', unsafe_allow_html=True)
        st.markdown("#### Generated SQL")
        st.code(latest["sql"], language="sql")

        # Download button (Bonus Feature)
        st.download_button(
            label="⬇ Download SQL",
            data=latest["sql"],
            file_name="query.sql",
            mime="text/sql"
        )

        st.markdown('</div>', unsafe_allow_html=True)
    else:
        st.info("Generated SQL will appear here.")

# ---------------- HISTORY SECTION ----------------
if len(st.session_state.history) > 1:
    st.divider()
    st.markdown("### 📜 Query History")

    for item in st.session_state.history[1:]:
        st.markdown('<div class="history-box">', unsafe_allow_html=True)
        st.markdown(f"**Request:** {item['question']}")
        st.code(item["sql"], language="sql")
        st.markdown('</div>', unsafe_allow_html=True)

# ---------------- CLEAR LOGIC ----------------
if clear:
    st.session_state.history = []
    st.rerun()
