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
        .info-card {
            background-color: #1e222b;
            padding: 15px;
            border-radius: 10px;
            margin-bottom: 15px;
            box-shadow: 0px 0px 6px rgba(0,0,0,0.5);
            color: #ffffff;
            font-weight: bold;
        }
    </style>
    """,
    unsafe_allow_html=True
)

st.title("ℹ️ About Chatty")

st.markdown(
    """
    <div class="info-card">
        <h3>Welcome to Chatty 🚀</h3>
        <p>
        Chatty is your all-in-one AI assistant built with Streamlit.  
        It can generate creative text, fetch factual answers from the web,  
        perform NLP analysis, and keep track of your history.
        </p>
    </div>

    <div class="info-card">
        <h3>How to Use</h3>
        <ul>
            <li>Go to <b>Generator</b> → Enter a prompt & choose a task.</li>
            <li>Check <b>History</b> → All your past prompts and results are saved here.</li>
            <li>Return to <b>Info</b> → Learn about features and usage.</li>
        </ul>
    </div>

    <div class="info-card">
        <h3>Why Chatty?</h3>
        <p>
        Designed to be <b>simple</b>, <b>beautiful</b>, and <b>powerful</b>.  
        With a dark professional theme and easy navigation,  
        it makes working with AI faster and enjoyable.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)
