from langchain_core.messages import (
    HumanMessage,
    AIMessage,
    SystemMessage,
    ToolMessage,
)


class SessionMemory:

    def __init__(
        self,
        system_prompt
    ):

        self.system_prompt = (
            system_prompt
        )

        self.messages = [
            SystemMessage(
                content=system_prompt
            )
        ]

    def load_chat(
        self,
        chat_data
    ):

        self.messages = [
            SystemMessage(
                content=self.system_prompt
            )
        ]

        for msg in chat_data.get(
            "messages",
            []
        ):

            if msg["role"] == "user":

                self.messages.append(
                    HumanMessage(
                        content=msg["content"]
                    )
                )

            elif (
                msg["role"]
                == "assistant"
            ):

                self.messages.append(
                    AIMessage(
                        content=msg["content"]
                    )
                )

    def export_chat(self):

        result = []

        for msg in self.messages:

            if isinstance(
                msg,
                HumanMessage
            ):

                result.append(
                    {
                        "role": "user",
                        "content": msg.content
                    }
                )

            elif isinstance(
                msg,
                AIMessage
            ):

                result.append(
                    {
                        "role": "assistant",
                        "content": msg.content
                    }
                )

        return result

    def add_user_message(
        self,
        content
    ):

        self.messages.append(
            HumanMessage(
                content=content
            )
        )

    def add_ai_message(
        self,
        content
    ):

        self.messages.append(
            AIMessage(
                content=content
            )
        )

    def add_tool_message(
        self,
        tool_call_id,
        content
    ):

        self.messages.append(
            ToolMessage(
                tool_call_id=tool_call_id,
                content=content
            )
        )

    def add_message(
        self,
        message
    ):

        self.messages.append(
            message
        )

    def get_messages(
        self
    ):

        return self.messages

    def get_chat_messages(
        self
    ):

        return [
            msg
            for msg in self.messages
            if not isinstance(
                msg,
                (
                    SystemMessage,
                    ToolMessage
                )
            )
        ]

    def clear(self):

        self.messages = [
            SystemMessage(
                content=self.system_prompt
            )
        ]