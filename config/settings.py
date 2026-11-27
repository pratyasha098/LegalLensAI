"""
LegalLens AI - Configuration and Settings
========================================
Centralized configuration management for the LegalLens AI application.
Includes model configurations, RAG parameters, file paths, and legal definitions.
"""

import os
from pathlib import Path

# Base Paths
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
UPLOADS_DIR = DATA_DIR / "uploads"
VECTOR_STORE_DIR = DATA_DIR / "vector_stores"
SAMPLES_DIR = DATA_DIR / "sample_contracts"

# Ensure runtime directories exist
for path in [DATA_DIR, UPLOADS_DIR, VECTOR_STORE_DIR, SAMPLES_DIR]:
    path.mkdir(parents=True, exist_ok=True)

# App Brand Settings
APP_TITLE = "LegalLens AI"
APP_ICON = "⚖️"
APP_SUBTITLE = "AI-Powered Legal Document Intelligence Assistant"

# LLM & Embedding Settings
DEFAULT_EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
DEFAULT_OLLAMA_MODEL = "qwen2.5:3b"
DEFAULT_LLM_MODEL = DEFAULT_OLLAMA_MODEL
SUPPORTED_OLLAMA_MODELS = [
    "qwen2.5:3b",
    "qwen2.5:1.5b",
    "qwen2.5:7b",
    "llama3.2:3b",
    "llama3.2:1b",
    "mistral:7b",
    "gemma2:2b",
]
AVAILABLE_MODELS = SUPPORTED_OLLAMA_MODELS

PRIMARY_COLOR = "#D4AF37"
SECONDARY_COLOR = "#38BDF8"


OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")

# Text Chunking Settings (Optimized for Legal Documents)
CHUNK_SIZE = 800
CHUNK_OVERLAP = 150

# Retrieval Parameters
DEFAULT_TOP_K = 4
SIMILARITY_SCORE_THRESHOLD = 0.35

# Color Theme & Styling Constants (Deep Charcoal & Royal Gold)
THEME_COLORS = {
    "background": "#0B0F19",
    "surface": "#151C2C",
    "surface_secondary": "#1E273D",
    "primary": "#D4AF37",         # Metallic Royal Gold
    "primary_light": "#F3E5AB",
    "accent": "#C5A059",
    "text_primary": "#F8FAFC",
    "text_secondary": "#94A3B8",
    "border": "#2A364F",
    "risk_high": "#EF4444",       # Crimson Red
    "risk_medium": "#F59E0B",     # Amber Gold
    "risk_low": "#10B981",        # Emerald Green
}

# Pre-defined Legal Terminology Explanations
LEGAL_GLOSSARY = {
    "Indemnification": {
        "term": "Indemnification",
        "category": "Liability & Protection",
        "plain_definition": "A promise by one party to pay for the losses, damages, or legal costs incurred by the other party if something goes wrong.",
        "example": "If a tenant's guest breaks a pipe and floods the apartment, the tenant agrees to pay (indemnify) the landlord for the water repair bill.",
        "risk_level": "High - Can expose you to unbounded financial loss if not capped."
    },
    "Liability": {
        "term": "Liability",
        "category": "Responsibility",
        "plain_definition": "Legal responsibility for one's actions, debts, or obligations under the contract.",
        "example": "If a freelancer misses a deadline causing a client to lose money, liability determines whether the freelancer has to reimburse the client.",
        "risk_level": "High - Look for 'Limitation of Liability' clauses to cap financial exposure."
    },
    "Breach of Contract": {
        "term": "Breach of Contract",
        "category": "Enforcement",
        "plain_definition": "When one party fails to fulfill their obligations as promised in the signed contract without a lawful excuse.",
        "example": "If an employer stops paying agreed wages or an employee leaves without serving the notice period, that is a breach.",
        "risk_level": "High - Can trigger termination, lawsuits, and monetary damages."
    },
    "Force Majeure": {
        "term": "Force Majeure",
        "category": "Unforeseen Events",
        "plain_definition": "An 'act of God' or extraordinary event beyond anyone's control (e.g., war, earthquakes, epidemics) that excuses parties from performing their contractual duties.",
        "example": "If a hurricane destroys a concert hall, the venue owner cannot be sued for canceling the event due to the Force Majeure clause.",
        "risk_level": "Medium - Ensure pandemics or government restrictions are clearly addressed."
    },
    "Arbitration": {
        "term": "Arbitration",
        "category": "Dispute Resolution",
        "plain_definition": "A private method of settling disputes outside public courts, where an independent neutral person (arbitrator) makes a legally binding decision.",
        "example": "Instead of going to a public district court for a 2-year trial, the parties submit their dispute to a certified arbitrator in Bangalore.",
        "risk_level": "Medium - You waive your right to a jury/public court appeal."
    },
    "Jurisdiction": {
        "term": "Jurisdiction",
        "category": "Dispute Resolution",
        "plain_definition": "The specific geographic territory or court system that has the legal authority to resolve disputes arising from the agreement.",
        "example": "'The courts of New Delhi, India shall have exclusive jurisdiction' means you cannot file suit in Mumbai or London.",
        "risk_level": "Medium - If jurisdiction is set to a distant city or country, fighting a claim can be very expensive."
    },
    "Confidentiality / NDA": {
        "term": "Confidentiality / NDA",
        "category": "Intellectual Property",
        "plain_definition": "A legally binding duty not to disclose, share, or misuse private, sensitive, or proprietary information received from the other party.",
        "example": "An employee cannot share company source code, client emails, or financial metrics with competitors even after quitting.",
        "risk_level": "Medium - Check the survival period (e.g., does it last 2 years or forever?)."
    },
    "Liquidated Damages": {
        "term": "Liquidated Damages",
        "category": "Penalties",
        "plain_definition": "A pre-agreed sum of money that a party agrees to pay if they break a specific clause of the agreement.",
        "example": "If a contractor completes an office renovation 10 days late, they agree to pay $500 per day of delay as liquidated damages.",
        "risk_level": "High - Ensure the predetermined penalty is proportionate and not punitive."
    },
    "Severability": {
        "term": "Severability",
        "category": "Contract Structure",
        "plain_definition": "A clause stating that if any single part of the contract is found to be illegal or unenforceable by a court, the remainder of the contract stays in effect.",
        "example": "If a non-compete clause is struck down by a judge, the rest of your employment terms still remain valid.",
        "risk_level": "Low - Standard protective boilerplate clause."
    },
    "Non-Compete": {
        "term": "Non-Compete Clause",
        "category": "Restrictive Covenants",
        "plain_definition": "A restriction preventing a person from working for a competitor or starting a competing business for a certain period and within a certain region.",
        "example": "An engineer agrees not to work for a rival software firm within 50 km for 6 months after resigning.",
        "risk_level": "High - Check enforceability in your jurisdiction (e.g., Indian Contract Act Sec 27 limits restraints of trade)."
    }
}
