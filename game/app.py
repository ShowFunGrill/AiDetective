import streamlit as st

st.set_page_config(
    page_title="AiDetective",
    page_icon="🔍",
    layout="wide",
)

st.title("AiDetective")
st.subheader("A Murder Mystery — 1952")

st.markdown("""
Welcome to **AiDetective**, an AI-powered murder mystery game.

Each NPC is driven by an LLM agent with their own personality, backstory, and secrets.
Ask the right questions to uncover the truth.

**Use the sidebar to navigate:**
- **Talk to NPC** — Interrogate suspects and witnesses
- **World Context** — View and edit the world background
- **World Events** — Track and add dynamic events
""")
