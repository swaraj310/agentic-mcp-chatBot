import os
import json
import asyncio
import streamlit as st
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain_core.messages import (
    HumanMessage,
    AIMessage,
    ToolMessage,
    SystemMessage,
)

# MCP Servers
SERVERS = {
    "Expense Tracker": {
        "transport": "stdio",
        "command": "uv",
        "args": [
            "run",
            "--with",
            "fastmcp",
            "fastmcp",
            "run",
            "/Users/swaraj/Documents/mcpExpenseTracker/main.py",
        ],
    },
    "manim-server": {
        "transport": "stdio",
        "command": "/Users/swaraj/Documents/mcp/env/bin/python",
        "args": [
            "/Users/swaraj/Documents/mcp/manim-mcp-server/src/manim_server.py"
        ],
        "env": {
            "MANIM_EXECUTABLE": "/Users/swaraj/Documents/mcp/env/bin/manim"
        },
    },
}

SYSTEM_PROMPT = (
    "You have access to tools. When you choose to call a tool, "
    "do not narrate status updates. After tools run, return only "
    "a concise final answer."
)

st.set_page_config(
    page_title="MCP Chat",
    page_icon="🧰",
    layout="centered"
)

st.title("🧰 MCP Chat")

load_dotenv()

# One-time initialization
if "initialized" not in st.session_state:

    # Grok model
    st.session_state.llm = ChatGroq(
    groq_api_key=os.getenv("GROQ_API_KEY"),
    model_name="llama-3.3-70b-versatile",
    temperature=0
)

    # MCP Client
    st.session_state.client = MultiServerMCPClient(SERVERS)

    tools = asyncio.run(
        st.session_state.client.get_tools()
    )

    st.session_state.tools = tools

    st.session_state.tool_by_name = {
        t.name: t for t in tools
    }

    # Bind tools
    st.session_state.llm_with_tools = (
        st.session_state.llm.bind_tools(tools)
    )

    # Conversation state
    st.session_state.history = [
        SystemMessage(content=SYSTEM_PROMPT)
    ]

    st.session_state.initialized = True


# Render chat history
for msg in st.session_state.history:

    if isinstance(msg, HumanMessage):
        with st.chat_message("user"):
            st.markdown(msg.content)

    elif isinstance(msg, AIMessage):

        # Hide intermediate tool-calling messages
        if getattr(msg, "tool_calls", None):
            continue

        with st.chat_message("assistant"):
            st.markdown(msg.content)


# Chat input
user_text = st.chat_input("Type a message...")

if user_text:

    with st.chat_message("user"):
        st.markdown(user_text)

    st.session_state.history.append(
        HumanMessage(content=user_text)
    )

    # First pass
    first = asyncio.run(
        st.session_state.llm_with_tools.ainvoke(
            st.session_state.history
        )
    )

    tool_calls = getattr(first, "tool_calls", None)

    if not tool_calls:

        with st.chat_message("assistant"):
            st.markdown(first.content or "")

        st.session_state.history.append(first)

    else:

        # Store assistant tool call message
        st.session_state.history.append(first)

        # Execute tools
        tool_msgs = []

        for tc in tool_calls:

            name = tc["name"]

            args = tc.get("args") or {}

            if isinstance(args, str):
                try:
                    args = json.loads(args)
                except Exception:
                    pass

            tool = st.session_state.tool_by_name[name]

            result = asyncio.run(
                tool.ainvoke(args)
            )

            tool_msgs.append(
                ToolMessage(
                    tool_call_id=tc["id"],
                    content=json.dumps(result)
                )
            )

        st.session_state.history.extend(tool_msgs)

        # Final answer
        final = asyncio.run(
            st.session_state.llm.ainvoke(
                st.session_state.history
            )
        )

        with st.chat_message("assistant"):
            st.markdown(final.content or "")

        st.session_state.history.append(
            AIMessage(content=final.content or "")
        )