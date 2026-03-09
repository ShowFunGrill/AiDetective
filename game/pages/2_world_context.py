import streamlit as st

from game.context_manager import (
    load_world_background,
    reset_world_background,
    save_world_background,
)

st.set_page_config(page_title="World Context", page_icon="\U0001f30d")
st.title("World Context")
st.caption("Edit the world background that all NPCs share.")

current = load_world_background()
edited = st.text_area(
    "World Background (Markdown)",
    value=current,
    height=400,
)

col1, col2 = st.columns(2)
with col1:
    if st.button("Save"):
        save_world_background(edited)
        st.success("World background saved.")
with col2:
    if st.button("Reset to Original"):
        reset_world_background()
        st.success("World background reset to original.")
        st.rerun()
