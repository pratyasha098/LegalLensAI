"""
LegalLens AI - Frontend Presentation Package
============================================
Contains custom styling and reusable Streamlit UI components
(headers, sidebar navigation, metric cards, citations, and glossary).
"""

from frontend.styles import get_custom_css
from frontend.components import (
    render_header,
    render_sidebar,
    render_metric_cards,
    render_risk_item,
    render_risk_badge,
    render_citation_box,
    render_glossary_section,
    render_glossary_term,
)

__all__ = [
    "get_custom_css",
    "render_header",
    "render_sidebar",
    "render_metric_cards",
    "render_risk_item",
    "render_risk_badge",
    "render_citation_box",
    "render_glossary_section",
    "render_glossary_term",
]
