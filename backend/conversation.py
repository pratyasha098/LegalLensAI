"""
LegalLens AI - Conversational Context & Session Manager
======================================================
Maintains chat turns, formats conversational history for multi-turn prompt context,
enables follow-up question understanding, and provides conversation export.
"""

import json
from datetime import datetime
from typing import List, Dict, Any, Optional


class ConversationManager:
    """
    Tracks multi-turn legal discussions, retains source citations,
    and formats conversational context for RAG prompts.
    """

    def __init__(self, max_history_turns: int = 6):
        self.max_history_turns = max_history_turns
        self.messages: List[Dict[str, Any]] = []

    def add_user_message(self, message: str) -> None:
        """Add a user message to the conversation."""
        self.messages.append({
            "role": "user",
            "content": message,
            "timestamp": datetime.now().isoformat(),
        })

    def add_assistant_message(
        self,
        message: str,
        sources: Optional[List[Dict[str, Any]]] = None,
        model_used: Optional[str] = None
    ) -> None:
        """Add an assistant response with metadata and source citations."""
        self.messages.append({
            "role": "assistant",
            "content": message,
            "sources": sources or [],
            "model_used": model_used,
            "timestamp": datetime.now().isoformat(),
        })

    def get_formatted_history(self) -> str:
        """
        Formats recent conversation turns into a string for the RAG prompt.
        Allows the LLM to resolve pronouns ("it", "the deposit", "they")
        and maintain context across follow-up queries.
        """
        if not self.messages:
            return "No previous conversation history."

        # Take the most recent turns up to max_history_turns
        recent = self.messages[-(self.max_history_turns * 2):]
        history_lines = []

        for msg in recent:
            role = "User" if msg["role"] == "user" else "LegalLens AI"
            content = msg["content"].replace("\n", " ").strip()
            # Truncate very long past answers to conserve LLM context window
            if len(content) > 300 and role == "LegalLens AI":
                content = content[:300] + "..."
            history_lines.append(f"{role}: {content}")

        return "\n".join(history_lines)

    def clear(self) -> None:
        """Reset conversation history."""
        self.messages = []

    def export_as_markdown(self) -> str:
        """Export the conversation log as a clean Markdown document."""
        if not self.messages:
            return "# LegalLens AI - Conversation Transcript\n\n_No messages recorded._"

        lines = [
            "# LegalLens AI — Legal Consultation Transcript",
            f"*Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*",
            "\n---\n"
        ]

        for idx, msg in enumerate(self.messages, 1):
            role_label = "👤 **User**" if msg["role"] == "user" else "⚖️ **LegalLens AI**"
            time_str = msg.get("timestamp", "")
            lines.append(f"### {role_label} ({time_str})")
            lines.append(msg["content"])

            if msg.get("sources"):
                lines.append("\n**Source Citations:**")
                for s in msg["sources"]:
                    doc = s.get("source", "Document")
                    page = s.get("page", 1)
                    text = s.get("content", "").replace("\n", " ")[:150]
                    lines.append(f"- *{doc} (Page {page})*: \"{text}...\"")

            lines.append("\n---\n")

        return "\n".join(lines)

    def export_as_json(self) -> str:
        """Export the conversation log as raw JSON string."""
        return json.dumps(self.messages, indent=2)
