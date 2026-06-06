import json
import uuid
from pathlib import Path


class ChatStorage:

    def __init__(self):

        self.chat_dir = Path("data/chats")

        self.chat_dir.mkdir(
            parents=True,
            exist_ok=True
        )

    def create_chat(self):

        chat_id = str(
            uuid.uuid4()
        )

        chat_data = {
            "id": chat_id,
            "title": "New Chat",
            "messages": []
        }

        self.save_chat(
            chat_id,
            chat_data
        )

        return chat_id

    def save_chat(
        self,
        chat_id,
        data
    ):

        file_path = (
            self.chat_dir /
            f"{chat_id}.json"
        )

        with open(
            file_path,
            "w"
        ) as f:

            json.dump(
                data,
                f,
                indent=4
            )

    def load_chat(
        self,
        chat_id
    ):

        file_path = (
            self.chat_dir /
            f"{chat_id}.json"
        )

        if not file_path.exists():
            return None

        with open(
            file_path,
            "r"
        ) as f:

            return json.load(f)

    def list_chats(self):

        chats = []

        for file in self.chat_dir.glob(
            "*.json"
        ):

            with open(
                file,
                "r"
            ) as f:

                data = json.load(f)

                chats.append(
                    {
                        "id": data["id"],
                        "title": data["title"]
                    }
                )

        chats.sort(
            key=lambda x: x["title"]
        )

        return chats

    def delete_chat(
        self,
        chat_id
    ):

        file_path = (
            self.chat_dir /
            f"{chat_id}.json"
        )

        if file_path.exists():
            file_path.unlink()