"""
LegalLens AI - Reusable UI Components
=====================================
Modular Streamlit visual components for header banners, metrics,
sidebar status indicators, citations, terminology cards, and risk badges.
"""

import streamlit as st
from typing import List, Dict, Any, Optional

from config.settings import THEME_COLORS, LEGAL_GLOSSARY


def render_header(title: str = "LegalLens AI", subtitle: str = "Intelligent Legal Document Understanding & Analysis"):
    """Renders the top branding header with Cinzel gold styling."""
    st.markdown(
        f"""
        <div style="margin-bottom: 1.5rem;">
            <div class="brand-title">⚖️ {title}</div>
            <div class="brand-tagline">{subtitle}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


def render_sidebar(ollama_status: Dict[str, Any], active_docs: List[Dict[str, Any]]) -> str:
    """
    Renders the unified sidebar containing navigation, Ollama server health,
    active model selection, and uploaded documents summary.
    Returns the selected page name.
    """
    with st.sidebar:
        st.markdown(
            """
            <div style="text-align: center; padding: 1rem 0; border-bottom: 1px solid #2A364F; margin-bottom: 1.2rem;">
                <span style="font-size: 2.2rem;">⚖️</span>
                <div style="font-family: 'Cinzel', serif; font-size: 1.4rem; font-weight: 700; color: #D4AF37;">LegalLens AI</div>
                <div style="font-size: 0.75rem; color: #94A3B8; letter-spacing: 0.05em;">PRECISION LEGAL INTELLIGENCE</div>
            </div>
            """,
            unsafe_allow_html=True
        )

        # Navigation Options
        pages = [
            "📊 Dashboard",
            "📄 Upload Documents",
            "📝 Document Summary",
            "💬 Ask LegalLens",
            "🔍 Clause Analysis",
            "⚠️ Risk Analysis",
            "⚖️ Contract Comparison",
            "📜 Conversation History"
        ]

        # Use radio for reliable navigation state
        selected_page = st.radio(
            "Navigation",
            pages,
            label_visibility="collapsed",
            key="main_navigation_radio"
        )

        st.markdown("---")

        # System & Ollama Status Widget
        st.markdown("<div style='font-size: 0.85rem; font-weight: 700; color: #D4AF37; margin-bottom: 0.5rem;'>⚡ SYSTEM STATUS</div>", unsafe_allow_html=True)
        if ollama_status["running"]:
            st.markdown(
                """
                <div style="display: flex; align-items: center; gap: 8px; background: rgba(16, 185, 129, 0.1); border: 1px solid rgba(16, 185, 129, 0.3); border-radius: 8px; padding: 6px 10px; margin-bottom: 0.8rem;">
                    <span style="height: 10px; width: 10px; background-color: #10B981; border-radius: 50%; display: inline-block;"></span>
                    <span style="font-size: 0.82rem; color: #34D399; font-weight: 600;">Ollama Active (Local LLM)</span>
                </div>
                """,
                unsafe_allow_html=True
            )
        else:
            # Check for cloud fallback
            from backend.llm_factory import get_configured_api_key
            cloud_key = get_configured_api_key()

            if cloud_key:
                st.markdown(
                    """
                    <div style="display: flex; align-items: center; gap: 8px; background: rgba(16, 185, 129, 0.1); border: 1px solid rgba(16, 185, 129, 0.3); border-radius: 8px; padding: 6px 10px; margin-bottom: 0.8rem;">
                        <span style="height: 10px; width: 10px; background-color: #10B981; border-radius: 50%; display: inline-block;"></span>
                        <span style="font-size: 0.82rem; color: #34D399; font-weight: 600;">Cloud AI Active (Groq Llama 3.3)</span>
                    </div>
                    """,
                    unsafe_allow_html=True
                )
            else:
                st.markdown(
                    """
                    <div style="background: rgba(245, 158, 11, 0.1); border: 1px solid rgba(245, 158, 11, 0.3); border-radius: 8px; padding: 8px 10px; margin-bottom: 0.8rem;">
                        <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 4px;">
                            <span style="height: 8px; width: 8px; background-color: #F59E0B; border-radius: 50%; display: inline-block;"></span>
                            <span style="font-size: 0.8rem; color: #FBBF24; font-weight: 600;">Cloud Mode Active</span>
                        </div>
                        <div style="font-size: 0.72rem; color: #CBD5E1;">Ollama is offline. To enable cloud inference, enter a free Groq API key below.</div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )
                with st.expander("🔑 Add Free Cloud API Key", expanded=False):
                    st.markdown("<span style='font-size:0.75rem; color:#94A3B8;'>Get a free key in 1 click at <a href='https://console.groq.com/keys' target='_blank' style='color:#D4AF37;'>console.groq.com</a> (No credit card needed).</span>", unsafe_allow_html=True)
                    user_key = st.text_input("Groq API Key", type="password", key="groq_key_input", placeholder="gsk_...")
                    if user_key:
                        st.session_state["custom_groq_key"] = user_key
                        st.rerun()

        # Active Documents Widget
        st.markdown("<div style='font-size: 0.85rem; font-weight: 700; color: #D4AF37; margin-bottom: 0.5rem;'>📚 ACTIVE CONTRACTS</div>", unsafe_allow_html=True)
        if active_docs:
            for doc in active_docs:
                name = doc.get("filename") or doc.get("stats", {}).get("filename", "Document")
                pages_cnt = doc.get("stats", {}).get("total_pages", 1)
                st.markdown(
                    f"""
                    <div style="background: #151C2C; border: 1px solid #2A364F; border-radius: 6px; padding: 6px 10px; margin-bottom: 6px; font-size: 0.8rem;">
                        <span style="color: #F8FAFC; font-weight: 600;">📄 {name}</span>
                        <div style="color: #94A3B8; font-size: 0.72rem;">{pages_cnt} pages indexed</div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )
        else:
            st.markdown(
                "<div style='font-size: 0.78rem; color: #94A3B8; font-style: italic;'>No documents uploaded yet. Go to 'Upload Documents' or load a sample contract.</div>",
                unsafe_allow_html=True
            )

        st.markdown("---")
        st.markdown(
            """
            <div style="font-size: 0.72rem; color: #64748B; text-align: center;">
                LegalLens AI v1.0<br/>
                Runs 100% locally with open-source Qwen 2.5 & FAISS.<br/>
                No external API subscriptions required.
            </div>
            """,
            unsafe_allow_html=True
        )

    return selected_page


def render_metric_cards(metrics: List[Dict[str, Any]]):
    """Renders a responsive row of high-contrast metric cards."""
    cols = st.columns(len(metrics))
    for col, m in zip(cols, metrics):
        with col:
            st.markdown(
                f"""
                <div class="metric-card">
                    <div class="metric-number">{m.get('value', '0')}</div>
                    <div class="metric-label">{m.get('label', '')}</div>
                </div>
                """,
                unsafe_allow_html=True
            )


def render_risk_item(priority: str, title: str, excerpt: str, explanation: str, action: str):
    """Renders a prioritized contract risk card with color coding."""
    p_upper = priority.upper()
    if "HIGH" in p_upper:
        badge_html = '<span class="badge-high">HIGH PRIORITY</span>'
        border_color = THEME_COLORS["risk_high"]
    elif "MED" in p_upper:
        badge_html = '<span class="badge-medium">MEDIUM PRIORITY</span>'
        border_color = THEME_COLORS["risk_medium"]
    else:
        badge_html = '<span class="badge-low">LOW PRIORITY</span>'
        border_color = THEME_COLORS["risk_low"]

    st.markdown(
        f"""
        <div style="background: {THEME_COLORS['surface']}; border-left: 4px solid {border_color}; border-top: 1px solid #2A364F; border-right: 1px solid #2A364F; border-bottom: 1px solid #2A364F; border-radius: 8px; padding: 1.2rem; margin-bottom: 1rem;">
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.6rem;">
                <span style="font-size: 1.05rem; font-weight: 700; color: #F8FAFC;">{title}</span>
                {badge_html}
            </div>
            <div style="font-size: 0.85rem; color: #CBD5E1; margin-bottom: 0.8rem; font-style: italic; background: rgba(0,0,0,0.25); padding: 8px 12px; border-radius: 6px;">
                "{excerpt}"
            </div>
            <div style="font-size: 0.9rem; color: #E2E8F0; margin-bottom: 0.6rem;">
                <b>Why this matters:</b> {explanation}
            </div>
            <div style="font-size: 0.85rem; color: #D4AF37; background: rgba(212, 175, 55, 0.08); padding: 6px 10px; border-radius: 6px;">
                <b>Recommended action:</b> {action}
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )


def render_glossary_section():
    """Renders the searchable interactive legal terms explainer."""
    st.markdown("### 📖 Legal Terminology Explainer")
    st.markdown("Understand complex legal jargon in plain English with real-life practical examples.")

    search_query = st.text_input("🔍 Search Legal Terms (e.g., Indemnification, Force Majeure, Jurisdiction)", "")
    
    filtered_terms = {
        k: v for k, v in LEGAL_GLOSSARY.items()
        if search_query.lower() in k.lower() or search_query.lower() in v["plain_definition"].lower()
    }

    if not filtered_terms:
        st.info("No legal terms matched your search. Try searching for 'Liability', 'Arbitration', or 'Breach'.")
        return

    cols = st.columns(2)
    for idx, (term_name, details) in enumerate(filtered_terms.items()):
        col = cols[idx % 2]
        with col:
            st.markdown(
                f"""
                <div class="glossary-card">
                    <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 6px;">
                        <span style="font-size: 1.1rem; font-weight: 700; color: {THEME_COLORS['primary_light']};">{details['term']}</span>
                        <span style="font-size: 0.72rem; color: #94A3B8; background: #1E273D; padding: 2px 8px; border-radius: 12px;">{details['category']}</span>
                    </div>
                    <div style="font-size: 0.88rem; color: #F1F5F9; margin-bottom: 8px; line-height: 1.4;">
                        <b>Plain Definition:</b> {details['plain_definition']}
                    </div>
                    <div style="font-size: 0.82rem; color: #CBD5E1; margin-bottom: 8px; background: rgba(0,0,0,0.25); padding: 6px 10px; border-radius: 6px;">
                        💡 <b>Real Example:</b> {details['example']}
                    </div>
                    <div style="font-size: 0.75rem; color: #E5C07B;">
                        ⚠️ <i>{details['risk_level']}</i>
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )


def render_citation_box(source: str, page: int, content: str, index: int = 1):
    """Renders a formatted citation snippet box."""
    st.markdown(
        f"""
        <div class="citation-box">
            <b>[{index}] {source}</b> — <i>Page {page}</i><br/>
            <span style="color: #CBD5E1;">"{content[:300]}..."</span>
        </div>
        """,
        unsafe_allow_html=True
    )


# Backward-compatible convenience aliases
render_risk_badge = render_risk_item
render_glossary_term = render_glossary_section
