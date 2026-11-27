"""
LegalLens AI - Premium Custom Styling
=====================================
Defines the visual design system: Deep Black & Charcoal background,
Metallic Royal Gold accents (#D4AF37), clean typography, modern glassmorphic cards,
and responsive badge designs.
"""

from config.settings import THEME_COLORS


def get_custom_css() -> str:
    """Returns custom CSS injected into the Streamlit application."""
    return f"""
    <style>
    /* Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&family=Cinzel:wght@600;700&display=swap');

    /* Global Body and Background */
    .stApp {{
        background-color: {THEME_COLORS["background"]};
        color: {THEME_COLORS["text_primary"]};
        font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
    }}

    /* Sidebar Styling */
    section[data-testid="stSidebar"] {{
        background-color: {THEME_COLORS["surface"]};
        border-right: 1px solid {THEME_COLORS["border"]};
    }}

    section[data-testid="stSidebar"] .stMarkdown h1, 
    section[data-testid="stSidebar"] .stMarkdown h2, 
    section[data-testid="stSidebar"] .stMarkdown h3 {{
        color: {THEME_COLORS["primary_light"]};
        font-family: 'Cinzel', serif;
        letter-spacing: 0.5px;
    }}

    /* Headers and Brand Identity */
    h1, h2, h3, h4 {{
        color: {THEME_COLORS["text_primary"]};
        font-weight: 700;
        letter-spacing: -0.02em;
    }}

    .brand-title {{
        font-family: 'Cinzel', serif;
        font-size: 2.2rem;
        font-weight: 700;
        background: linear-gradient(135deg, #FFF7D6 0%, #D4AF37 50%, #AA7C11 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.2rem;
        display: inline-block;
    }}

    .brand-tagline {{
        color: {THEME_COLORS["text_secondary"]};
        font-size: 0.95rem;
        font-weight: 400;
        margin-bottom: 1.5rem;
    }}

    /* LegalLens Metric and Stat Cards */
    .metric-card {{
        background: {THEME_COLORS["surface"]};
        border: 1px solid {THEME_COLORS["border"]};
        border-radius: 12px;
        padding: 1.2rem 1.4rem;
        margin-bottom: 1rem;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.25);
        transition: transform 0.2s ease, border-color 0.2s ease;
    }}

    .metric-card:hover {{
        border-color: {THEME_COLORS["primary"]};
        transform: translateY(-2px);
    }}

    .metric-number {{
        font-size: 2rem;
        font-weight: 800;
        color: {THEME_COLORS["primary"]};
        line-height: 1.1;
    }}

    .metric-label {{
        font-size: 0.85rem;
        color: {THEME_COLORS["text_secondary"]};
        text-transform: uppercase;
        letter-spacing: 0.05em;
        margin-top: 0.4rem;
    }}

    /* Feature Banner Card */
    .banner-card {{
        background: linear-gradient(135deg, rgba(21, 28, 44, 0.9) 0%, rgba(30, 39, 61, 0.9) 100%);
        border: 1px solid {THEME_COLORS["border"]};
        border-left: 4px solid {THEME_COLORS["primary"]};
        border-radius: 12px;
        padding: 1.5rem;
        margin-bottom: 1.5rem;
    }}

    /* Document Citation Box */
    .citation-box {{
        background-color: {THEME_COLORS["surface_secondary"]};
        border-left: 3px solid {THEME_COLORS["primary"]};
        border-radius: 8px;
        padding: 0.8rem 1rem;
        margin-top: 0.6rem;
        margin-bottom: 0.6rem;
        font-size: 0.88rem;
    }}

    /* Risk Badges */
    .badge-high {{
        background-color: rgba(239, 68, 68, 0.15);
        color: #F87171;
        border: 1px solid rgba(239, 68, 68, 0.4);
        padding: 3px 10px;
        border-radius: 20px;
        font-size: 0.75rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }}

    .badge-medium {{
        background-color: rgba(245, 158, 11, 0.15);
        color: #FBBF24;
        border: 1px solid rgba(245, 158, 11, 0.4);
        padding: 3px 10px;
        border-radius: 20px;
        font-size: 0.75rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }}

    .badge-low {{
        background-color: rgba(16, 185, 129, 0.15);
        color: #34D399;
        border: 1px solid rgba(16, 185, 129, 0.4);
        padding: 3px 10px;
        border-radius: 20px;
        font-size: 0.75rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }}

    .badge-doc {{
        background-color: rgba(212, 175, 55, 0.12);
        color: {THEME_COLORS["primary_light"]};
        border: 1px solid rgba(212, 175, 55, 0.3);
        padding: 4px 12px;
        border-radius: 6px;
        font-size: 0.82rem;
        font-weight: 600;
        display: inline-block;
        margin: 2px 4px 2px 0;
    }}

    /* Terminology Card */
    .glossary-card {{
        background: {THEME_COLORS["surface"]};
        border: 1px solid {THEME_COLORS["border"]};
        border-radius: 10px;
        padding: 1.2rem;
        margin-bottom: 1rem;
    }}
    .glossary-card:hover {{
        border-color: {THEME_COLORS["primary"]};
    }}

    /* Chat Styling */
    div[data-testid="stChatMessage"] {{
        background-color: {THEME_COLORS["surface"]};
        border: 1px solid {THEME_COLORS["border"]};
        border-radius: 12px;
        padding: 1rem 1.2rem;
        margin-bottom: 0.8rem;
    }}

    /* Custom Buttons */
    div.stButton > button {{
        background: linear-gradient(135deg, #D4AF37 0%, #B89025 100%);
        color: #0B0F19;
        font-weight: 700;
        border: none;
        border-radius: 8px;
        padding: 0.55rem 1.2rem;
        transition: all 0.2s ease-in-out;
        letter-spacing: 0.02em;
    }}

    div.stButton > button:hover {{
        background: linear-gradient(135deg, #F3E5AB 0%, #D4AF37 100%);
        color: #0B0F19;
        box-shadow: 0 4px 14px rgba(212, 175, 55, 0.35);
        transform: translateY(-1px);
    }}

    /* Secondary Buttons / Outlined */
    div.stButton > button[kind="secondary"] {{
        background: transparent;
        color: {THEME_COLORS["primary_light"]};
        border: 1px solid {THEME_COLORS["primary"]};
    }}

    /* Streamlit Status Box & Alerts */
    div.stAlert {{
        background-color: {THEME_COLORS["surface"]};
        border: 1px solid {THEME_COLORS["border"]};
        border-radius: 10px;
    }}

    /* Tabs styling */
    .stTabs [data-baseweb="tab-list"] {{
        gap: 8px;
        background-color: {THEME_COLORS["surface"]};
        padding: 6px;
        border-radius: 10px;
        border: 1px solid {THEME_COLORS["border"]};
    }}

    .stTabs [data-baseweb="tab"] {{
        border-radius: 6px;
        color: {THEME_COLORS["text_secondary"]};
        font-weight: 600;
        padding: 8px 16px;
    }}

    .stTabs [aria-selected="true"] {{
        background-color: {THEME_COLORS["surface_secondary"]};
        color: {THEME_COLORS["primary"]};
        border: 1px solid rgba(212, 175, 55, 0.4);
    }}
    </style>
    """
