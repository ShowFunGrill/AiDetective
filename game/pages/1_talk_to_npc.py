import streamlit as st

from game.context_manager import (
    clear_all_memories,
    clear_memory,
    get_memory_with_timestamps,
    get_message_history,
)
from game.npc_agent import chat_with_npc
from game.npc_registry import discover_npcs, display_name

st.set_page_config(page_title="Talk to NPC", page_icon="\U0001f4ac")
st.title("Talk to NPC")

npcs = discover_npcs()
if not npcs:
    st.warning("No NPCs found in context/npcs/. Add an NPC folder with a persona.md file.")
    st.stop()

npc_id = st.selectbox(
    "Select NPC",
    npcs,
    format_func=display_name,
)

# Conversation info
memory = get_memory_with_timestamps(npc_id)
if memory:
    first_ts = memory[0].get("timestamp", "unknown")
    last_ts = memory[-1].get("timestamp", "unknown")
    st.caption(f"Conversation started: {first_ts[:19]} | Last message: {last_ts[:19]} | {len(memory)} messages")

# Reset buttons in sidebar
with st.sidebar:
    st.divider()
    st.subheader("Conversation Controls")
    if st.button(f"Clear {display_name(npc_id)} history"):
        clear_memory(npc_id)
        st.session_state.pop(f"chat_{npc_id}", None)
        st.success(f"Cleared {display_name(npc_id)} conversation.")
        st.rerun()
    if st.button("Clear ALL conversations"):
        clear_all_memories()
        for key in list(st.session_state.keys()):
            if key.startswith("chat_"):
                del st.session_state[key]
        st.success("All conversations cleared.")
        st.rerun()

# Init session state for this NPC's chat
state_key = f"chat_{npc_id}"
if state_key not in st.session_state:
    st.session_state[state_key] = get_message_history(npc_id)

# Display chat history
for msg in st.session_state[state_key]:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Chat input
if user_input := st.chat_input(f"Say something to {display_name(npc_id)}..."):
    st.session_state[state_key].append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                reply = chat_with_npc(npc_id, user_input)
                st.markdown(reply)
                st.session_state[state_key].append({"role": "assistant", "content": reply})
            except Exception as e:
                st.error(f"Error: {e}")
