import streamlit as st

# Global page config
st.set_page_config(
    page_title="Chatty AI",
    page_icon="✨",
    layout="wide",
)

# Inject dark theme CSS
st.markdown(
    """
    <style>
        /* Background + text */
        body, .stApp {
            background-color: #0e1117 !important;
            color: #ffffff !important;
        }

        /* Sidebar */
        section[data-testid="stSidebar"] {
            background-color: #0e1117 !important;
            color: #ffffff !important;
        }
        [data-testid="stSidebarNav"] * {
            color: #ffffff !important;
            font-weight: bold !important;
        }

        /* Top header (remove white bar) */
        header[data-testid="stHeader"] {
            background-color: #0e1117 !important;
        }

        /* Buttons */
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

        /* General text */
        h1, h2, h3, h4, p, label, div {
            color: #ffffff !important;
            font-weight: bold !important;
        }

        /* ===============================
           Dropdown (Selectbox) styling
        ================================*/
        /* Main dropdown box */
        div[data-baseweb="select"] {
            background-color: #1a1a1a !important;
            color: #ffffff !important;
            border-radius: 6px !important;
            border: 1px solid #555 !important;
        }

        /* Selected value text */
        div[data-baseweb="select"] span {
            color: #ffffff !important;
            font-weight: 600 !important;
        }

        /* Dropdown list menu */
        ul[role="listbox"] {
            background-color: #1a1a1a !important;
            color: #ffffff !important;
            border: 1px solid #555 !important;
        }

        /* Dropdown list options */
        ul[role="listbox"] li {
            background-color: #1a1a1a !important;
            color: #ffffff !important;
            font-weight: bold !important;
        }
        ul[role="listbox"] li:hover {
            background-color: #333333 !important;
        }
    </style>
    """,
    unsafe_allow_html=True
)

# Landing Page
st.title("✨ Welcome to Chatty AI")
st.subheader("Your AI-powered text generator and factual search engine.")

st.markdown(
    """
    <div style="background-color:#1e222b; padding:20px; border-radius:12px; box-shadow:0px 0px 8px rgba(0,0,0,0.6);">
        <h3 style="color:#4cc9f0;">🚀 How to use Chatty</h3>
        <ul>
            <li><b>Generator:</b> Enter a prompt and let Chatty generate or fetch answers.</li>
            <li><b>History:</b> See your past prompts and responses.</li>
            <li><b>Info:</b> Learn more about this app.</li>
        </ul>
        <p style="margin-top:10px;">Switch between pages using the sidebar.</p>
    </div>
    """,
    unsafe_allow_html=True
)

# --- Features Section ---
st.markdown("### ✨ Features")
st.markdown(
    """
    - ⚡ **AI Text Generator** → Write, summarize, and analyze text.  
    - 🔍 **Factual Search** → Get top results with sources.  
    - 🧠 **NLP Tools** → Sentiment analysis, entity recognition, etc.  
    - 📜 **History** → Keep track of all your queries.  
    - 🎨 **Modern UI** → Dark theme, elegant design.  
    """
)

# --- How to use Section ---
st.markdown("### 🚀 How to use")
st.markdown(
    """
    1. Go to the **Generator** tab.  
    2. Enter your **prompt or question**.  
    3. Select the type of task (Generate, Factual, NLP, Auto).  
    4. View results instantly — sources included for factual answers.  
    5. Check your **History** anytime.  
    """
)
