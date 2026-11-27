"""
LegalLens AI - Document Summarization Module
============================================
Produces structured legal summaries in both detailed (section-by-section)
and concise executive formats.
Translates complex contractual jargon into plain, actionable language.
"""

import logging
from typing import Dict, Any, Optional

from langchain_ollama import ChatOllama
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate

from config.settings import DEFAULT_OLLAMA_MODEL, OLLAMA_BASE_URL
from prompts.prompt_templates import SUMMARY_DETAILED_PROMPT, SUMMARY_SHORT_PROMPT
from utils.helpers import check_ollama_status

logger = logging.getLogger(__name__)


class DocumentSummarizer:
    """
    Summarizes legal agreements into structured plain-English overviews.
    Supports short executive summaries and comprehensive clause-by-clause breakdowns.
    """

    def __init__(
        self,
        model_name: str = DEFAULT_OLLAMA_MODEL,
        base_url: str = OLLAMA_BASE_URL,
        temperature: float = 0.2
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
                f"Cannot connect to Ollama at {self.base_url}. Please start the Ollama service."
            )

        if self._llm is None or self._llm.model != self.model_name:
            self._llm = ChatOllama(
                model=self.model_name,
                base_url=self.base_url,
                temperature=self.temperature,
                num_ctx=3072,  # Optimized context window for CPU inference
            )
        return self._llm

    def generate_summary(
        self,
        document_text: str,
        detailed: bool = True,
        max_context_chars: int = 15000,
    ) -> Dict[str, Any]:
        """
        Generates either a detailed structured summary or a concise executive summary.
        If document text exceeds max_context_chars, intelligent truncation or header sampling
        is applied to ensure optimal performance on 3B local LLMs.
        """
        if not document_text.strip():
            raise ValueError("Document text is empty. Cannot generate a summary.")

        # If document is exceptionally long, take introductory and concluding sections
        if len(document_text) > max_context_chars:
            head_size = max_context_chars // 2
            tail_size = max_context_chars // 2
            sampled_text = (
                document_text[:head_size]
                + "\n\n[... Middle sections omitted for summary brevity ...]\n\n"
                + document_text[-tail_size:]
            )
        else:
            sampled_text = document_text

        prompt_str = SUMMARY_DETAILED_PROMPT if detailed else SUMMARY_SHORT_PROMPT
        prompt_template = PromptTemplate(
            input_variables=["document_text"],
            template=prompt_str
        )

        llm = self.get_llm()
        chain = prompt_template | llm | StrOutputParser()

        try:
            summary = chain.invoke({"document_text": sampled_text})
        except Exception as e:
            logger.error(f"Error generating summary: {e}")
            raise RuntimeError(f"Ollama failed to generate summary: {str(e)}")

        return {
            "summary": summary.strip(),
            "mode": "detailed" if detailed else "short",
            "model_used": self.model_name,
            "char_count": len(sampled_text),
        }
