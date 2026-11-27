"""
LegalLens AI - Engineered Legal Prompt Templates
================================================
Prompt templates tailored for plain-English legal document analysis,
zero-hallucination RAG answering, clause extraction, risk assessment, and contract comparison.
"""

from prompts.prompt_templates import (
    RAG_PROMPT_TEMPLATE,
    SUMMARY_DETAILED_PROMPT,
    SUMMARY_SHORT_PROMPT,
    CLAUSE_DETECTION_PROMPT,
    RISK_ANALYSIS_PROMPT,
    CONTRACT_COMPARISON_PROMPT,
)

__all__ = [
    "RAG_PROMPT_TEMPLATE",
    "SUMMARY_DETAILED_PROMPT",
    "SUMMARY_SHORT_PROMPT",
    "CLAUSE_DETECTION_PROMPT",
    "RISK_ANALYSIS_PROMPT",
    "CONTRACT_COMPARISON_PROMPT",
]
