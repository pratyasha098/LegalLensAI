"""
LegalLens AI - Clause Detection & Classification Module
=======================================================
Identifies critical legal clauses: Termination, Payment, Liability,
Confidentiality, Penalties, Renewal, Indemnification, and Dispute Resolution.
Extracts original text, produces plain-English explanations, and maps source context.
"""

import logging
from typing import Dict, Any, List

from langchain_ollama import ChatOllama
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate

from config.settings import DEFAULT_OLLAMA_MODEL, OLLAMA_BASE_URL
from prompts.prompt_templates import CLAUSE_DETECTION_PROMPT
from utils.helpers import check_ollama_status

logger = logging.getLogger(__name__)


class ClauseDetector:
    """
    Detects and categorizes essential legal clauses within agreements.
    """

    TARGET_CLAUSES = [
        "Termination",
        "Payment & Financial",
        "Liability & Damages",
        "Confidentiality & Non-Disclosure",
        "Penalty & Liquidated Damages",
        "Renewal & Extension",
        "Indemnification",
        "Dispute Resolution & Jurisdiction",
    ]

    def __init__(
        self,
        model_name: str = DEFAULT_OLLAMA_MODEL,
        base_url: str = OLLAMA_BASE_URL,
        temperature: float = 0.1
    ):
        self.model_name = model_name
        self.base_url = base_url
        self.temperature = temperature
        self._llm = None

    def get_llm(self) -> ChatOllama:
        """Initialize or retrieve cached ChatOllama instance."""
        status = check_ollama_status(self.base_url)
        if not status["running"]:
            raise ConnectionError(
                f"Cannot connect to Ollama at {self.base_url}. Please ensure Ollama is active."
            )

        if self._llm is None or self._llm.model != self.model_name:
            self._llm = ChatOllama(
                model=self.model_name,
                base_url=self.base_url,
                temperature=self.temperature,
                num_ctx=3072,
            )
        return self._llm

    def detect_clauses(
        self,
        document_text: str,
        max_context_chars: int = 14000
    ) -> Dict[str, Any]:
        """
        Analyzes document text to locate and explain key clauses.
        """
        if not document_text.strip():
            raise ValueError("Document text is empty. Cannot detect clauses.")

        sampled_text = document_text[:max_context_chars] if len(document_text) > max_context_chars else document_text

        prompt_template = PromptTemplate(
            input_variables=["document_text"],
            template=CLAUSE_DETECTION_PROMPT
        )

        llm = self.get_llm()
        chain = prompt_template | llm | StrOutputParser()

        try:
            analysis = chain.invoke({"document_text": sampled_text})
        except Exception as e:
            logger.error(f"Error during clause detection: {e}")
            raise RuntimeError(f"Ollama clause detection failed: {str(e)}")

        return {
            "analysis": analysis.strip(),
            "target_clauses": self.TARGET_CLAUSES,
            "model_used": self.model_name,
        }
