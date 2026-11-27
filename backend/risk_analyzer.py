"""
LegalLens AI - Contract Risk Analysis Module
============================================
Evaluates contracts for hidden risks, unbalanced obligations, harsh penalties,
and ambiguous provisions.
Categorizes observations into High, Medium, and Low Priority alerts with
protective recommendations.
"""

import logging
from typing import Dict, Any

from langchain_ollama import ChatOllama
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate

from config.settings import DEFAULT_OLLAMA_MODEL, OLLAMA_BASE_URL
from prompts.prompt_templates import RISK_ANALYSIS_PROMPT
from utils.helpers import check_ollama_status

logger = logging.getLogger(__name__)


class RiskAnalyzer:
    """
    Performs risk assessment on uploaded legal contracts.
    Identifies high-risk clauses, vague terms, and unmitigated liabilities.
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

    def analyze_risks(
        self,
        document_text: str,
        max_context_chars: int = 14000
    ) -> Dict[str, Any]:
        """
        Executes risk audit on document text and outputs priority-ranked findings.
        """
        if not document_text.strip():
            raise ValueError("Document text is empty. Cannot perform risk analysis.")

        sampled_text = document_text[:max_context_chars] if len(document_text) > max_context_chars else document_text

        prompt_template = PromptTemplate(
            input_variables=["document_text"],
            template=RISK_ANALYSIS_PROMPT
        )

        llm = self.get_llm()
        chain = prompt_template | llm | StrOutputParser()

        try:
            risk_report = chain.invoke({"document_text": sampled_text})
        except Exception as e:
            logger.error(f"Error during risk analysis: {e}")
            raise RuntimeError(f"Ollama risk analysis failed: {str(e)}")

        return {
            "risk_report": risk_report.strip(),
            "model_used": self.model_name,
        }
