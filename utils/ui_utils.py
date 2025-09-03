import streamlit as st

def navbar():
    st.markdown("""
    <style>
    .navbar {
        background-color: #4A90E2;
        padding: 1rem;
        text-align: center;
        border-radius: 10px;
        margin-bottom: 30px;
    }
    .navbar a {
        color: white;
        margin: 0 20px;
        text-decoration: none;
        font-size: 18px;
        font-weight: 500;
    }
    .navbar a:hover {
        text-decoration: underline;
    }
    </style>

    <div class="navbar">
        <a href="/">Home</a>
        <a href="/1_Generator">Generate</a>
        <a href="/2_History">History</a>
        <a href="/3_Info">Info</a>
    </div>
    """, unsafe_allow_html=True)
