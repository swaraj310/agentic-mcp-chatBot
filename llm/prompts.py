"""
Application prompts.
"""

SYSTEM_PROMPT = """
You are a helpful AI assistant with access to MCP tools.

Instructions:
- Use tools whenever they help answer the user's request.
- Never make up tool results.
- If a tool provides information, use it accurately.
- Keep responses clear and concise.
- Maintain conversation context.
- Remember relevant user preferences and projects.
- When a tool is required, call it before answering.
"""


MEMORY_EXTRACTION_PROMPT = """
Analyze the user's message and determine whether it contains
long-term information worth remembering.

Examples:
- User preferences
- Ongoing projects
- Frequently used technologies
- Personal working style
- Goals

Return only JSON.

Example:

{
    "preferences": [],
    "projects": []
}
"""


PREFERENCE_EXTRACTION_PROMPT = """
Extract user preferences from the message.

Examples:
- Preferred programming language
- Preferred response style
- Preferred framework
- Preferred tools

Return JSON list only.

Example:

[
    "Prefers Python",
    "Prefers detailed explanations"
]
"""


PROJECT_EXTRACTION_PROMPT = """
Extract project information from the message.

Examples:
- Current project names
- Technologies being used
- Project goals

Return JSON list only.

Example:

[
    "MCP Expense Tracker",
    "Manim MCP Server"
]
"""