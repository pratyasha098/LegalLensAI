# ⚖️ LegalLens AI

> **AI-Powered Legal Document Understanding & Analysis Assistant**  
> *Translating complicated legal contracts into simple, actionable English with 100% local, privacy-first Generative AI.*

[![Python 3.11+](https://img.shields.io/badge/Python-3.11%20%7C%203.12-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.40+-FF4B4B.svg)](https://streamlit.io/)
[![LangChain](https://img.shields.io/badge/LangChain-0.2+-green.svg)](https://python.langchain.com/)
[![FAISS](https://img.shields.io/badge/Vector%20DB-FAISS-yellow.svg)](https://github.com/facebookresearch/faiss)
[![Hugging Face](https://img.shields.io/badge/Embeddings-all--MiniLM--L6--v2-orange.svg)](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2)
[![Ollama](https://img.shields.io/badge/Local%20LLM-Qwen2.5--3B-purple.svg)](https://ollama.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-gold.svg)](LICENSE)

---

## 📌 Project Overview

Legal contracts—such as residential rental agreements, commercial leases, employment contracts, and NDAs—are intentionally dense, filled with archaic legalese, and difficult for non-lawyers to evaluate. Critical terms like indemnification clauses, unilateral termination rules, and harsh interest penalties often go unnoticed until it is too late.

**LegalLens AI** is an end-to-end Generative AI application built to democratize legal comprehension. By combining **Retrieval-Augmented Generation (RAG)**, dense semantic vector search, and open-source local Large Language Models (LLMs), LegalLens AI enables users to upload legal PDFs and converse with them in plain English.

### 🌟 Key Highlights
* **Zero Paid API Costs:** Operates completely offline without OpenAI, Anthropic, or proprietary APIs.
* **100% Data Confidentiality:** Legal contracts never leave your machine; all embeddings, vector storage, and inference run locally.
* **Verifiable Source Citations:** Every single answer cites the document name, page number, and original text excerpt to eliminate contractual hallucinations.
* **Conversational Context:** Handles pronouns and follow-up inquiries naturally (e.g., *"What is the deposit?"* followed by *"When will I get it back?"*).

---

## 🏛️ RAG Architecture & Pipeline Flow

```
+-------------------------------------------------------------------------+
|                           LegalLens AI Architecture                     |
+-------------------------------------------------------------------------+
                                    |
                         [ Upload Legal PDFs ]
                                    |
                                    v
                         [ PyPDF Text Extraction ]
                         (Preserves Document & Page #)
                                    |
                                    v
                 [ Recursive Character Text Splitter ]
                     (800 chars / 150 overlap)
                                    |
                                    v
                 [ Hugging Face Sentence Transformers ]
                 (sentence-transformers/all-MiniLM-L6-v2)
                                    |
                                    v
                        [ FAISS Vector Database ]
                      (Local Dense Indexing & Cache)
                                    |
    [ User Question ] --------------> [ Semantic Similarity Search (Top-K) ]
           |                                       |
           v                                       v
[ Conversation Memory ] -----------------> [ Dynamic Legal Prompt ]
                                                   |
                                                   v
                                        [ Local Ollama LLM ]
                                       (Qwen 2.5 3B Instruct)
                                                   |
                                                   v
                                    [ Grounded Answer + Citations ]
```

---

## 🚀 Core Features

### 1. 📊 Executive Dashboard
* Real-time metrics tracking active contracts, indexed pages, semantic chunks, and total words.
* **One-Click Sample Contract Loaders:** Pre-loaded with three realistic legal contracts:
  * `Residential_Tenancy_Agreement.pdf` (11-month Bangalore residential lease).
  * `Commercial_Lease_Agreement_V2.pdf` (3-year commercial contract with escalations and uncapped indemnity).
  * `Non_Disclosure_Agreement_Mutual.pdf` (2-year mutual NDA with liquidated damages).
* Interactive **Legal Terminology Explainer** for instant lookup of tricky legal definitions (Force Majeure, Indemnification, Arbitration, Jurisdiction, etc.).

### 2. 📄 Multi-Document Ingestion & Validation
* Upload multiple legal PDF files simultaneously.
* PDF header verification and corruption checks.
* Preserves source file metadata and precise page numbers.
* Detects image-only/scanned PDFs lacking extractable text layers.

### 3. 📝 Structured AI Document Summaries
* **Detailed Mode:** Breaks down document overview, parties involved, key dates, financial terms, rights & duties, obligations, termination conditions, penalties, and renewal options.
* **Concise Mode:** 2-minute executive brief focusing on high-risk aspects.
* Instant Markdown export for offline reading.

### 4. 💬 Conversational Q&A ("Ask LegalLens")
* Ask natural questions: *"What happens if I terminate early?"*, *"What are my repair duties?"*
* **Multi-Turn Context Resolution:** Accurately interprets pronouns like *"it"*, *"they"*, and *"the fee"*.
* **Clickable Suggested Questions:** Instantly triggers common legal questions tailored to uploaded documents.
* **Expandable Source Citations:** Inspect the exact original clauses on the exact pages backing every claim.

### 5. 🔍 Important Clause Detection
* Automatically extracts and interprets 8 critical clause types:
  * Termination & Exit Clauses
  * Payment & Financial Terms
  * Liability & Limitation of Liability
  * Confidentiality & NDAs
  * Penalties & Liquidated Damages
  * Renewal & Escalation Terms
  * Indemnification Clauses
  * Dispute Resolution & Jurisdiction

### 6. ⚠️ Prioritized Risk Analysis
* Audits agreements for ambiguous provisions, harsh forfeitures, and one-sided liabilities.
* Tri-level priority classification:
  * **[HIGH PRIORITY]:** Uncapped financial liabilities, deposit forfeiture traps, unilateral cancellation rights.
  * **[MEDIUM PRIORITY]:** Vague notice periods, automatic rent escalations, restrictive covenants.
  * **[LOW PRIORITY]:** Minor procedural formalities and standard boilerplates.
* Recommends actionable negotiation adjustments without making unsupported claims of illegality.

### 7. ⚖️ Side-by-Side Contract Comparison
* Select two contracts (e.g., initial proposal vs revised counter-draft).
* Highlights added clauses, modified monetary terms, notice timelines, and shifts in legal exposure.
* Generates a final summary recommendation table.

### 8. 📜 Conversation History & Audit Trail
* Full chronological transcript of all legal inquiries and responses.
* Single-click export as clean Markdown (`.md`) or raw JSON (`.json`).

---

## 🛠️ Technology Stack

| Component | Technology | Rationale |
| :--- | :--- | :--- |
| **Backend & Core Logic** | Python 3.11 / 3.12 | Primary language for modern Generative AI engineering. |
| **Frontend UI** | Streamlit | Fast, pythonic, high-performance SaaS dashboard. |
| **Orchestration** | LangChain | Clean prompt management, document loaders, and LCEL chaining. |
| **Embeddings** | Hugging Face (`all-MiniLM-L6-v2`) | High-speed 384-dim semantic embeddings running locally on CPU/CUDA. |
| **Vector Database** | FAISS (`faiss-cpu`) | Sub-millisecond vector indexing and retrieval without server overhead. |
| **Local LLM Runtime** | Ollama | Industry standard for running quantized open-source weights locally. |
| **Language Model** | Qwen 2.5 3B Instruct | Outstanding legal reasoning, instruction following, and multilingual support. |
| **PDF Extraction** | PyPDF | Fast, zero-dependency PDF text and page boundary extraction. |

---

## 📂 Project Structure

```
LegalLens-AI/
├── app.py                      # Main Streamlit dashboard application
├── requirements.txt            # Python dependencies
├── README.md                   # Technical documentation & guide
├── .gitignore                  # Git ignore rules
│
├── config/
│   └── settings.py             # Global constants, paths, themes, legal glossary
│
├── backend/
│   ├── document_processor.py   # PDF text extraction, validation, recursive chunking
│   ├── embeddings.py           # Hugging Face embeddings wrapper & device caching
│   ├── vector_store.py         # FAISS vector store manager (create, search, save, load)
│   ├── rag_pipeline.py         # RAG pipeline with Ollama LLM & citation extraction
│   ├── conversation.py         # Multi-turn context manager & transcript export
│   ├── summarizer.py           # Section-by-section & executive document summarizer
│   ├── clause_detector.py      # 8-clause classification and plain-English translation
│   ├── risk_analyzer.py        # Priority-ranked legal risk audit engine
│   └── contract_comparator.py  # Side-by-side comparative contract analyzer
│
├── prompts/
│   └── prompt_templates.py     # Carefully engineered system prompts for RAG
│
├── frontend/
│   ├── components.py           # Reusable UI widgets (cards, badges, citations, sidebar)
│   └── styles.py               # Deep Charcoal & Metallic Gold CSS design system
│
├── utils/
│   └── helpers.py              # PDF validation, formatting, and Ollama health checks
│
├── data/
│   ├── create_sample_contracts.py  # Generates realistic sample legal contracts
│   └── sample_contracts/      # Pre-generated sample contracts for instant testing
│
└── tests/
    ├── test_document_processor.py  # Unit tests for PDF parsing & chunking
    ├── test_vector_store.py       # Unit tests for embeddings & FAISS indexing
    ├── test_rag.py                # Standalone end-to-end RAG verification
    └── test_llm_features.py       # Integration tests for multi-turn QA & analysis
```

---

## ⚡ Installation & Setup Guide

### Prerequisites
* **Operating System:** Windows 10/11, macOS, or Linux.
* **RAM:** 8 GB minimum (16 GB recommended).
* **Python:** Version 3.11 or 3.12.

### Step 1: Clone the Repository
```bash
git clone https://github.com/your-username/LegalLens-AI.git
cd LegalLens-AI
```

### Step 2: Create and Activate Virtual Environment
```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# macOS / Linux
python3 -m venv .venv
source .venv/bin/activate
```

### Step 3: Install Python Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Install and Start Ollama
1. Download Ollama from [ollama.com](https://ollama.com/download) (or install via `winget install Ollama.Ollama`).
2. Start the Ollama server:
   ```bash
   ollama serve
   ```
3. Pull the initial language model (`qwen2.5:3b`):
   ```bash
   ollama pull qwen2.5:3b
   ```

### Step 5: Generate Sample Contracts (Optional)
To generate the three realistic test agreements:
```bash
python data/create_sample_contracts.py
```

### Step 6: Launch LegalLens AI
```bash
streamlit run app.py
```
Open your browser at `http://localhost:8501`.

---

## 🧪 Running Automated Tests

Run the full automated test suite to verify functionality:

```bash
# Test Document Processing (PyPDF & Recursive Splitting)
python -m unittest tests/test_document_processor.py

# Test Vector Database & Hugging Face Embeddings
python -m unittest tests/test_vector_store.py

# Test Full RAG QA & LLM Inference
python -m unittest tests/test_llm_features.py
```

---

## 🎓 Placement & Technical Interview Q&A

### 1. Why use Retrieval-Augmented Generation (RAG) instead of fine-tuning the LLM?
* **Zero Hallucination of Specific Facts:** In legal documents, specific figures (₹35,000 rent, 15-day refund window) must be retrieved with 100% precision. Fine-tuning alters probabilistic parametric memory and can still hallucinate numbers. RAG provides exact, cited non-parametric retrieval.
* **Dynamic Documents:** Fine-tuning requires hours of training every time a user uploads a new contract. RAG indexes a new PDF in seconds using FAISS.
* **Data Privacy:** Local embeddings and local vector indexing ensure confidential agreements are never baked into model weights or leaked outside the user's host.

### 2. Why choose `sentence-transformers/all-MiniLM-L6-v2`?
* It maps sentences into a dense 384-dimensional vector space.
* It is extremely lightweight (~80 MB) and executes fast on standard consumer CPUs without requiring an expensive GPU, making it ideal for client-side legal tech tools.

### 3. How does LegalLens AI resolve pronouns in follow-up questions?
* The `ConversationManager` formats recent dialogue turns into the system prompt's `chat_history` variable.
* When a user asks *"What is the security deposit?"* and subsequently asks *"When will I get it back?"*, the LLM resolves the antecedent *"it"* by conditioning on the previous turn before generating the answer.

### 4. How does the application avoid hallucinating legal terms?
* The prompt template explicitly instructs the model: *"Answer ONLY based on the provided document excerpts. If information is unavailable, explicitly state that the uploaded document does not contain sufficient information."*
* Every answer links back to the retrieved top-$k$ FAISS chunks with source document and page number verification.

---

## 📄 License
Distributed under the MIT License. See `LICENSE` for more information.

---

## 👨‍💻 Author
Developed as an applied Generative AI project demonstrating local LLM orchestration, semantic search, and legal document intelligence.
