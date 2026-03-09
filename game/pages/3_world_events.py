import streamlit as st

from game.context_manager import (
    append_world_event,
    load_world_events,
    reset_world_events,
)

st.set_page_config(page_title="World Events", page_icon="\U0001f4f0")
st.title("World Events")
st.caption("Dynamic events that all NPCs are aware of.")

# Display current events
events_text = load_world_events()
if events_text:
    st.markdown(events_text)
else:
    st.info("No events yet.")

st.divider()

# Add new event
new_event = st.text_input("Add a new world event:")
col1, col2 = st.columns(2)
with col1:
    if st.button("Add Event") and new_event.strip():
        append_world_event(new_event.strip())
        st.success("Event added.")
        st.rerun()
with col2:
    if st.button("Reset to Original"):
        reset_world_events()
        st.success("Events reset to original.")
        st.rerun()
