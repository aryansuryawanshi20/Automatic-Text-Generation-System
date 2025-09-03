import streamlit as st
from utils.generator import generate_response, search_duckduckgo
from typing import List, Dict

# NOTE: don't call st.set_page_config here (already in app.py/main)

# Local cached factual search (fast on repeat)
@st.cache_data(show_spinner=False)
def cached_search(q: str) -> List[Dict]:
    return search_duckduckgo(q, max_results=3)

# Initialize history structure (keeps it site-wide in session_state)
if "history" not in st.session_state:
    st.session_state["history"] = []  # items will be dicts: {"prompt","answer","type"}

# Inject full dark theme CSS (content + sidebar + top nav)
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
        .chatty-card {
            background-color: #1e222b;
            padding: 1rem;
            border-radius: 10px;
            margin-top: 0.8rem;
        }
        /* Radio button labels */
        div[data-baseweb="radio"] label {
            color: #ffffff !important;
            font-weight: 600 !important;
            margin-right: 20px;
        }
    </style>
    """,
    unsafe_allow_html=True
)

# Page title
st.header("✨ Chatty - AI Text Generator")

# Input form
prompt = st.text_input("💡 Enter your prompt:", "")

# 🔽 Replaced dropdown with horizontal radio buttons
task = st.radio(
    "⚙️ What do you want to do?",
    ["Generate", "Factual Answer", "NLP Analysis", "Auto"],
    index=0,
    horizontal=True
)

# Run
if st.button("🚀 Go!", use_container_width=True):
    if not prompt.strip():
        st.warning("Please enter a prompt!")
    else:
        with st.spinner("Chatty is thinking..."):
            # Get raw response (list for factual, string for others)
            if task == "Factual Answer":
                results = cached_search(prompt)
                response_raw = results
            else:
                response_raw = generate_response(prompt, task=task)

            # Convert to a human-friendly 'answer' string for storing history
            if isinstance(response_raw, list):
                # Build a readable multiline string for history storage
                parts = []
                for i, r in enumerate(response_raw, start=1):
                    title = r.get("title", "").strip()
                    body = r.get("body", "").strip()
                    href = r.get("href", "").strip()
                    section = []
                    if title:
                        section.append(f"{i}. {title}")
                    if body:
                        section.append(body)
                    if href:
                        section.append(f"Source: {href}")
                    parts.append("\n".join(section))
                answer_text = "\n\n".join(parts) if parts else "No result snippet available."
            else:
                answer_text = str(response_raw)

            # Save standardized entry so 2_History.py can display it
            st.session_state["history"].append({
                "prompt": prompt,
                "answer": answer_text,
                "type": task
            })

            # Display result on this page (but NOT the full history)
            st.success("Here's the result:")

            # If factual -> show clickable result cards
            if isinstance(response_raw, list):
                st.markdown("### 🔍 Top results")
                for r in response_raw:
                    title = r.get("title", "No Title")
                    body = r.get("body", "")
                    href = r.get("href", "#")
                    st.markdown(
                        f"""
                        <div class="chatty-card">
                            <div style="font-weight:600; font-size:1rem;">{title}</div>
                            <div style="margin-top:6px; color:#cfe8ff;">{body}</div>
                            <div style="margin-top:8px;"><a href="{href}" target="_blank">🌐 Open source</a></div>
                        </div>
                        """,
                        unsafe_allow_html=True
                    )
            else:
                st.markdown(
                    f"<div class='chatty-card'>{answer_text.replace(chr(10), '<br>')}</div>",
                    unsafe_allow_html=True
                )
