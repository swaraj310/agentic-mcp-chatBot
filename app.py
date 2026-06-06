import asyncio
import streamlit as st

from config.settings import Settings
from config.mcp_servers import SERVERS

from llm.groq_client import get_llm
from llm.prompts import SYSTEM_PROMPT

from memory.session_memory import SessionMemory
from memory.long_term_memory import LongTermMemory

from services.mcp_service import MCPService
from services.chat_service import ChatService
from services.chat_storage import ChatStorage

from langchain_core.messages import (
    HumanMessage,
    AIMessage,
)

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------

st.set_page_config(
    page_title=Settings.APP_TITLE,
    page_icon=Settings.APP_ICON,
    layout="wide"
)

st.title("🧰 MCP Chat")

# --------------------------------------------------
# INITIALIZATION
# --------------------------------------------------

if "initialized" not in st.session_state:

    Settings.validate()

    llm = get_llm()

    session_memory = SessionMemory(
        SYSTEM_PROMPT
    )

    long_term_memory = LongTermMemory(
        Settings.MEMORY_FILE
    )

    mcp_service = MCPService(
        SERVERS
    )

    tools = asyncio.run(
        mcp_service.load_tools()
    )

    chat_service = ChatService(
        llm=llm,
        tools=tools,
        session_memory=session_memory,
        long_term_memory=long_term_memory,
    )

    chat_storage = ChatStorage()

    st.session_state.llm = llm
    st.session_state.session_memory = session_memory
    st.session_state.long_term_memory = long_term_memory
    st.session_state.mcp_service = mcp_service
    st.session_state.chat_service = chat_service
    st.session_state.chat_storage = chat_storage

    st.session_state.initialized = True

# --------------------------------------------------
# ACTIVE CHAT
# --------------------------------------------------

if "active_chat_id" not in st.session_state:

    chats = (
        st.session_state.chat_storage
        .list_chats()
    )

    if chats:

        st.session_state.active_chat_id = (
            chats[0]["id"]
        )

        chat_data = (
            st.session_state.chat_storage
            .load_chat(
                chats[0]["id"]
            )
        )

        st.session_state.session_memory.load_chat(
            chat_data
        )

    else:

        chat_id = (
            st.session_state.chat_storage
            .create_chat()
        )

        st.session_state.active_chat_id = (
            chat_id
        )

# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.header("Chats")

    if st.button("➕ New Chat"):

        new_chat_id = (
            st.session_state.chat_storage
            .create_chat()
        )

        st.session_state.active_chat_id = (
            new_chat_id
        )

        st.session_state.session_memory.clear()

        st.rerun()

    st.divider()

    chats = (
        st.session_state.chat_storage
        .list_chats()
    )

    for chat in chats:

        if st.button(
            chat["title"],
            key=chat["id"]
        ):

            chat_data = (
                st.session_state.chat_storage
                .load_chat(
                    chat["id"]
                )
            )

            st.session_state.active_chat_id = (
                chat["id"]
            )

            st.session_state.session_memory.load_chat(
                chat_data
            )

            st.rerun()

    st.divider()

    st.header("MCP Tools")

    for tool_name in (
        st.session_state
        .mcp_service
        .get_tool_names()
    ):
        st.write(
            f"• {tool_name}"
        )

    st.divider()

    st.header("Preferences")

    prefs = (
        st.session_state
        .long_term_memory
        .get_preferences()
    )

    if prefs:

        for pref in prefs:
            st.write(
                f"• {pref}"
            )

    else:
        st.write(
            "No preferences saved"
        )

    st.divider()

    st.header("Projects")

    projects = (
        st.session_state
        .long_term_memory
        .get_projects()
    )

    if projects:

        for project in projects:
            st.write(
                f"• {project}"
            )

    else:
        st.write(
            "No projects saved"
        )

# --------------------------------------------------
# CHAT HISTORY
# --------------------------------------------------

for msg in (
    st.session_state
    .session_memory
    .get_chat_messages()
):

    if isinstance(
        msg,
        HumanMessage
    ):

        with st.chat_message(
            "user"
        ):
            st.markdown(
                msg.content
            )

    elif isinstance(
        msg,
        AIMessage
    ):

        with st.chat_message(
            "assistant"
        ):
            st.markdown(
                msg.content
            )

# --------------------------------------------------
# USER INPUT
# --------------------------------------------------

user_text = st.chat_input(
    "Type a message..."
)

if user_text:

    with st.chat_message(
        "user"
    ):
        st.markdown(
            user_text
        )

    with st.chat_message(
        "assistant"
    ):

        with st.spinner(
            "Thinking..."
        ):

            response = asyncio.run(
                st.session_state
                .chat_service
                .chat(
                    user_text
                )
            )

            st.markdown(
                response
            )

    # ----------------------------------
    # SAVE CHAT
    # ----------------------------------

    chat_id = (
        st.session_state
        .active_chat_id
    )

    messages = (
        st.session_state
        .session_memory
        .export_chat()
    )

    chat_data = (
        st.session_state
        .chat_storage
        .load_chat(
            chat_id
        )
    )

    if (
        chat_data["title"]
        == "New Chat"
    ):
        chat_data["title"] = (
            user_text[:40]
        )

    chat_data["messages"] = (
        messages
    )

    st.session_state.chat_storage.save_chat(
        chat_id,
        chat_data
    )

    st.rerun()