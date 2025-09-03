import streamlit as st

# --- Dark theme + sidebar fix ---
st.markdown(
    """
    <style>
        body, .stApp {
            background-color: #0e1117 !important;
            color: #ffffff !important;
        }
        section[data-testid="stSidebar"] {
            background-color: #0e1117 !important;
            color: #ffffff !important;
        }
        header[data-testid="stHeader"] {
            background-color: #0e1117 !important;
        }
        [data-testid="stSidebarNav"] * {
            color: #ffffff !important;
            font-weight: bold !important;
        }
        .stButton>button {
            background-color: #ff6b6b !important;
            color: #ffffff !important;
            font-weight: bold !important;
            border-radius: 8px !important;
            padding: 0.6em 1em !important;
            border: none !important;
        }
        .stButton>button:hover {
            background-color: #c44545 !important;
        }
        h1, h2, h3, h4, p, label, div {
            color: #ffffff !important;
            font-weight: bold !important;
        }
        .history-card {
            background-color: #1e222b;
            padding: 15px;
            border-radius: 10px;
            margin-bottom: 15px;
            box-shadow: 0px 0px 6px rgba(0,0,0,0.5);
            color: #ffffff;
            font-weight: bold;
        }
        a {
            color: #4cc9f0 !important;
            text-decoration: none;
            font-weight: bold;
        }
        a:hover {
            text-decoration: underline;
        }
    </style>
    """,
    unsafe_allow_html=True
)

st.title("📜 History")

if "history" not in st.session_state or len(st.session_state["history"]) == 0:
    st.info("No history available yet.")
else:
    for item in reversed(st.session_state["history"]):
        st.markdown(f"""
        <div class="history-card">
            <strong>Prompt:</strong> {item['prompt']}<br><br>
            <strong>Answer:</strong> {item['answer']}<br><br>
            <small>Type: {item['type']}</small>
        </div>
        """, unsafe_allow_html=True)

    if st.button("🗑️ Clear History", type="primary"):
        st.session_state["history"] = []
        st.success("History cleared.")
