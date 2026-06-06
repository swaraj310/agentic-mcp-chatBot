"""
Long Term Memory

Stores user preferences and project information
in data/memory.json.
"""

import json
import os


class LongTermMemory:

    def __init__(self, file_path: str):
        self.file_path = file_path
        self.memory = self._load()

    def _load(self):
        """
        Load memory from disk.
        """

        if not os.path.exists(self.file_path):
            return {
                "user_preferences": [],
                "projects": []
            }

        try:
            with open(self.file_path, "r") as f:
                return json.load(f)

        except Exception:
            return {
                "user_preferences": [],
                "projects": []
            }

    def save(self):
        """
        Persist memory to disk.
        """

        os.makedirs(
            os.path.dirname(self.file_path),
            exist_ok=True
        )

        with open(self.file_path, "w") as f:
            json.dump(
                self.memory,
                f,
                indent=4
            )

    # -------------------------
    # Preferences
    # -------------------------

    def add_preference(self, preference: str):

        preference = preference.strip()

        if not preference:
            return

        if preference not in self.memory["user_preferences"]:
            self.memory["user_preferences"].append(
                preference
            )

            self.save()

    def get_preferences(self):
        return self.memory["user_preferences"]

    # -------------------------
    # Projects
    # -------------------------

    def add_project(self, project: str):

        project = project.strip()

        if not project:
            return

        if project not in self.memory["projects"]:
            self.memory["projects"].append(
                project
            )

            self.save()

    def get_projects(self):
        return self.memory["projects"]

    # -------------------------
    # Utility
    # -------------------------

    def get_all_memory(self):
        return self.memory

    def clear(self):

        self.memory = {
            "user_preferences": [],
            "projects": []
        }

        self.save()