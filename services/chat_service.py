"""
Chat Service

Responsibilities:
- Handle user messages
- Invoke LLM
- Execute MCP tools
- Maintain session memory
- Store long-term memory
"""

import json

from langchain_core.messages import (
    AIMessage,
    ToolMessage,
)


class ChatService:

    def __init__(
        self,
        llm,
        tools,
        session_memory,
        long_term_memory,
    ):
        self.llm = llm
        self.tools = tools

        self.session_memory = session_memory
        self.long_term_memory = long_term_memory

        self.tool_by_name = {
            tool.name: tool
            for tool in tools
        }

        self.llm_with_tools = (
            self.llm.bind_tools(
                self.tools
            )
        )

    # ----------------------------------
    # Memory Extraction
    # ----------------------------------

    def update_long_term_memory(
        self,
        user_message: str
    ):
        """
        Simple memory extraction.

        Stores:
        - Preferences
        - Projects

        Rules can be improved later.
        """

        lower_msg = user_message.lower()

        preference_keywords = [
            "prefer",
            "favorite",
            "i like",
            "i usually use",
            "i always use"
        ]

        project_keywords = [
            "project",
            "working on",
            "building",
            "creating"
        ]

        for keyword in preference_keywords:

            if keyword in lower_msg:
                self.long_term_memory.add_preference(
                    user_message
                )
                break

        for keyword in project_keywords:

            if keyword in lower_msg:
                self.long_term_memory.add_project(
                    user_message
                )
                break

    # ----------------------------------
    # Main Chat Flow
    # ----------------------------------

    async def chat(
        self,
        user_text: str
    ):

        # Save user message
        self.session_memory.add_user_message(
            user_text
        )

        # Update long-term memory
        self.update_long_term_memory(
            user_text
        )

        # First LLM call
        first_response = (
            await self.llm_with_tools.ainvoke(
                self.session_memory.get_messages()
            )
        )

        tool_calls = getattr(
            first_response,
            "tool_calls",
            None
        )

        # No tool required
        if not tool_calls:

            self.session_memory.add_message(
                first_response
            )

            return first_response.content

        # Save tool call message
        self.session_memory.add_message(
            first_response
        )

        # Execute tools
        for tool_call in tool_calls:

            tool_name = tool_call["name"]

            args = (
                tool_call.get("args")
                or {}
            )

            if isinstance(args, str):

                try:
                    args = json.loads(args)

                except Exception:
                    args = {}

            tool = self.tool_by_name[
                tool_name
            ]

            result = await tool.ainvoke(
                args
            )

            self.session_memory.add_tool_message(
                tool_call_id=tool_call["id"],
                content=json.dumps(
                    result,
                    default=str
                )
            )

        # Final response after tools
        final_response = (
            await self.llm.ainvoke(
                self.session_memory.get_messages()
            )
        )

        self.session_memory.add_ai_message(
            final_response.content
        )

        return final_response.content

    # ----------------------------------
    # Sidebar Helpers
    # ----------------------------------

    def get_preferences(self):

        return (
            self.long_term_memory
            .get_preferences()
        )

    def get_projects(self):

        return (
            self.long_term_memory
            .get_projects()
        )

    def get_all_memory(self):

        return (
            self.long_term_memory
            .get_all_memory()
        )

    def clear_memory(self):

        self.long_term_memory.clear()