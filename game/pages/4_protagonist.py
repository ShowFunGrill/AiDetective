import streamlit as st

from game.context_manager import load_protagonist, reset_protagonist, save_protagonist

st.set_page_config(page_title="Protagonist", page_icon="\U0001f9d1")
st.title("Protagonist Settings")
st.caption("Edit your character — NPCs will react to who you are.")

current = load_protagonist()
edited = st.text_area(
    "Protagonist Profile (Markdown)",
    value=current,
    height=400,
)

col1, col2 = st.columns(2)
with col1:
    if st.button("Save"):
        save_protagonist(edited)
        st.success("Protagonist saved.")
with col2:
    if st.button("Reset to Original"):
        reset_protagonist()
        st.success("Protagonist reset to original.")
        st.rerun()
