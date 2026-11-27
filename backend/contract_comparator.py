"""
LegalLens AI - Contract Comparison Module
=========================================
Compares two contracts (e.g., initial draft vs counter-proposal, or two versions)
across financial terms, termination conditions, liabilities, and obligations.
Highlights additions, deletions, and risk shifts.
"""

import logging
from typing import Dict, Any

from langchain_ollama import ChatOllama
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate

from config.settings import DEFAULT_OLLAMA_MODEL, OLLAMA_BASE_URL
from prompts.prompt_templates import CONTRACT_COMPARISON_PROMPT
from utils.helpers import check_ollama_status

logger = logging.getLogger(__name__)


class ContractComparator:
    """
    Performs comparative side-by-side analysis between two legal documents.
    """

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

    def compare_contracts(
        self,
        doc_a_name: str,
        doc_a_text: str,
        doc_b_name: str,
        doc_b_text: str,
        max_context_chars_per_doc: int = 8000
    ) -> Dict[str, Any]:
        """
        Compares two contract texts side-by-side.
        """
        if not doc_a_text.strip() or not doc_b_text.strip():
            raise ValueError("Both contracts must have non-empty text for comparison.")

        sampled_a = (
            doc_a_text[:max_context_chars_per_doc]
            if len(doc_a_text) > max_context_chars_per_doc
            else doc_a_text
        )
        sampled_b = (
            doc_b_text[:max_context_chars_per_doc]
            if len(doc_b_text) > max_context_chars_per_doc
            else doc_b_text
        )

        prompt_template = PromptTemplate(
            input_variables=["doc_a_text", "doc_b_text"],
            template=CONTRACT_COMPARISON_PROMPT
        )

        llm = self.get_llm()
        chain = prompt_template | llm | StrOutputParser()

        try:
            comparison = chain.invoke({
                "doc_a_text": f"--- Document A: {doc_a_name} ---\n{sampled_a}",
                "doc_b_text": f"--- Document B: {doc_b_name} ---\n{sampled_b}",
            })
        except Exception as e:
            logger.error(f"Error during contract comparison: {e}")
            raise RuntimeError(f"Ollama contract comparison failed: {str(e)}")

        return {
            "comparison": comparison.strip(),
            "doc_a": doc_a_name,
            "doc_b": doc_b_name,
            "model_used": self.model_name,
        }
