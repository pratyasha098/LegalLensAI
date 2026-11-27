"""
LegalLens AI - Main Streamlit Application
==========================================
AI-Powered Legal Document Understanding & Analysis Assistant.
100% Local, Private, and Free (No Paid APIs or Subscriptions).

Built with:
- Streamlit (SaaS-styled legal-tech interface)
- LangChain (RAG retrieval & conversational chains)
- Hugging Face / Sentence Transformers (Local MiniLM embeddings)
- FAISS (In-memory dense vector database)
- Ollama / Qwen 2.5 3B (Local open-source LLM)
- PyPDF (Preserving source filename & page numbers)
"""

import os
import sys
from pathlib import Path
import streamlit as st

# Ensure repository root is in Python sys.path
REPO_ROOT = Path(__file__).resolve().parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from config.settings import (
    APP_TITLE,
    APP_ICON,
    PRIMARY_COLOR,
    SECONDARY_COLOR,
    DEFAULT_LLM_MODEL,
    AVAILABLE_MODELS,
    OLLAMA_BASE_URL,
    SAMPLES_DIR,
    UPLOADS_DIR,
)
from utils.helpers import check_ollama_status, validate_pdf_file
from backend.document_processor import DocumentProcessor
from backend.embeddings import get_embedding_model
from backend.vector_store import VectorStoreManager
from backend.rag_pipeline import RAGPipeline
from backend.conversation import ConversationManager
from backend.summarizer import DocumentSummarizer
from backend.clause_detector import ClauseDetector
from backend.risk_analyzer import RiskAnalyzer
from backend.contract_comparator import ContractComparator
from frontend.styles import get_custom_css
from frontend.components import (
    render_header,
    render_sidebar,
    render_metric_cards,
    render_risk_badge,
    render_citation_box,
    render_glossary_term,
)

# ---------------------------------------------------------
# Streamlit Page Configuration
# ---------------------------------------------------------
st.set_page_config(
    page_title=APP_TITLE,
    page_icon=APP_ICON,
    layout="wide",
    initial_sidebar_state="expanded",
)

# Inject Dark & Gold SaaS CSS
st.markdown(get_custom_css(), unsafe_allow_html=True)


# ---------------------------------------------------------
# Session State Initialization
# ---------------------------------------------------------
if "uploaded_documents" not in st.session_state:
    st.session_state.uploaded_documents = []  # List of dicts with doc metadata, pages, chunks, text

if "vector_manager" not in st.session_state:
    st.session_state.vector_manager = None

if "conversation_manager" not in st.session_state:
    st.session_state.conversation_manager = ConversationManager()

if "doc_processor" not in st.session_state:
    st.session_state.doc_processor = DocumentProcessor()

if "selected_model" not in st.session_state:
    st.session_state.selected_model = DEFAULT_LLM_MODEL

if "cached_summaries" not in st.session_state:
    st.session_state.cached_summaries = {}

if "cached_clauses" not in st.session_state:
    st.session_state.cached_clauses = {}

if "cached_risks" not in st.session_state:
    st.session_state.cached_risks = {}

if "nav_target" not in st.session_state:
    st.session_state.nav_target = None

if st.session_state.get("nav_target"):
    st.session_state["main_navigation_radio"] = st.session_state["nav_target"]
    st.session_state["nav_target"] = None

if "comparison_result" not in st.session_state:
    st.session_state.comparison_result = None

if "suggested_question_to_ask" not in st.session_state:
    st.session_state.suggested_question_to_ask = None

if "upload_notifications" not in st.session_state:
    st.session_state.upload_notifications = []


def get_doc_filename(doc: dict) -> str:
    """Safe helper to extract document filename from document dictionary."""
    if not isinstance(doc, dict):
        return "Document.pdf"
    return doc.get("filename") or doc.get("stats", {}).get("filename", "Document.pdf")


# Sanitize any legacy or corrupted entries in uploaded_documents
clean_docs = []
for d in st.session_state.get("uploaded_documents", []):
    if isinstance(d, dict) and ("full_text" in d or "chunks" in d):
        fname = get_doc_filename(d)
        d["filename"] = fname
        if "stats" not in d or not isinstance(d.get("stats"), dict):
            d["stats"] = {
                "filename": fname,
                "total_pages": len(d.get("page_docs", [1])),
                "total_chunks": len(d.get("chunks", [1])),
                "total_words": len(d.get("full_text", "").split()),
                "total_characters": len(d.get("full_text", ""))
            }
        clean_docs.append(d)
st.session_state.uploaded_documents = clean_docs


# Check Ollama System Status
ollama_status = check_ollama_status(OLLAMA_BASE_URL)

# Render Sidebar Navigation
current_page = render_sidebar(ollama_status, st.session_state.uploaded_documents)


# ---------------------------------------------------------
# Helper: Pre-cached Embedding Model & Indexing
# ---------------------------------------------------------
@st.cache_resource(show_spinner=False)
def load_cached_embeddings():
    """Caches the dense embedding model in RAM to ensure instant subsequent indexing."""
    return get_embedding_model()


def rebuild_vector_index():
    """Builds or refreshes the FAISS vector index with all active documents."""
    all_chunks = []
    for doc in st.session_state.uploaded_documents:
        all_chunks.extend(doc.get("chunks", []))

    if not all_chunks:
        st.session_state.vector_manager = None
        return

    with st.spinner("Indexing document chunks into FAISS vector store..."):
        emb_model = load_cached_embeddings()
        vm = VectorStoreManager(emb_model)
        vm.create_from_documents(all_chunks)
        st.session_state.vector_manager = vm


def load_sample_document(sample_filename: str):
    """Loads and indexes one of the pre-generated sample contracts."""
    sample_path = SAMPLES_DIR / sample_filename
    if not sample_path.exists():
        st.error(f"Sample file '{sample_filename}' was not found.")
        return

    # Check if already loaded
    if any(get_doc_filename(d) == sample_filename for d in st.session_state.uploaded_documents):
        st.info(f"'{sample_filename}' is already active.")
        return

    with st.spinner(f"Reading and analyzing '{sample_filename}'..."):
        try:
            with open(sample_path, "rb") as f:
                bytes_data = f.read()
            doc_data = st.session_state.doc_processor.process_pdf_file(bytes_data, sample_filename)
            doc_data["filename"] = sample_filename
            st.session_state.uploaded_documents.append(doc_data)
            rebuild_vector_index()
            st.session_state.upload_notifications = [{
                "type": "success",
                "msg": f"✅ Loaded '{sample_filename}' ({doc_data['stats']['total_pages']} pages, {doc_data['stats']['total_chunks']} chunks) successfully!"
            }]
        except Exception as e:
            st.error(f"Failed to load sample document: {e}")


# =========================================================
# PAGE 1: 📊 DASHBOARD
# =========================================================
if current_page == "📊 Dashboard":
    render_header(
        "LegalLens AI Dashboard",
        "AI-Powered Legal Document Intelligence • 100% Local & Confidential"
    )

    # Top Level Metrics
    total_docs = len(st.session_state.uploaded_documents)
    total_pages = sum(d.get("stats", {}).get("total_pages", 0) for d in st.session_state.uploaded_documents)
    total_chunks = sum(d.get("stats", {}).get("total_chunks", 0) for d in st.session_state.uploaded_documents)
    total_words = sum(d.get("stats", {}).get("total_words", 0) for d in st.session_state.uploaded_documents)

    render_metric_cards([
        {"value": str(total_docs), "label": "Active Contracts"},
        {"value": str(total_pages), "label": "Indexed Pages"},
        {"value": str(total_chunks), "label": "Semantic Chunks"},
        {"value": f"{total_words:,}", "label": "Total Words"},
    ])

    st.markdown("<br/>", unsafe_allow_html=True)

    # Quick Start & Samples Section
    st.markdown("### ⚡ Quick Start: Load Pre-Built Sample Contracts")
    st.markdown("Test LegalLens AI immediately without needing to upload your own files:")

    sample_cols = st.columns(3)
    with sample_cols[0]:
        st.markdown(
            """
            <div style="background: #151C2C; border: 1px solid #2A364F; border-radius: 8px; padding: 1rem; margin-bottom: 0.5rem;">
                <div style="color: #D4AF37; font-weight: 700; font-size: 0.95rem;">🏠 Residential Tenancy</div>
                <div style="color: #94A3B8; font-size: 0.78rem; margin: 4px 0 8px 0;">3-Page Bangalore Rental Agreement with rent ₹35,000, ₹70,000 deposit, 11 months, 18% p.a. penalty.</div>
            </div>
            """,
            unsafe_allow_html=True
        )
        if st.button("Load Tenancy Agreement", key="btn_load_sample_1", use_container_width=True):
            load_sample_document("Residential_Tenancy_Agreement.pdf")
            st.rerun()

    with sample_cols[1]:
        st.markdown(
            """
            <div style="background: #151C2C; border: 1px solid #2A364F; border-radius: 8px; padding: 1rem; margin-bottom: 0.5rem;">
                <div style="color: #D4AF37; font-weight: 700; font-size: 0.95rem;">🏢 Commercial Lease (V2)</div>
                <div style="color: #94A3B8; font-size: 0.78rem; margin: 4px 0 8px 0;">3-Year Commercial Agreement with ₹55,000 rent, ₹2,20,000 deposit, 24% late penalty & uncapped indemnity.</div>
            </div>
            """,
            unsafe_allow_html=True
        )
        if st.button("Load Commercial Lease", key="btn_load_sample_2", use_container_width=True):
            load_sample_document("Commercial_Lease_Agreement_V2.pdf")
            st.rerun()

    with sample_cols[2]:
        st.markdown(
            """
            <div style="background: #151C2C; border: 1px solid #2A364F; border-radius: 8px; padding: 1rem; margin-bottom: 0.5rem;">
                <div style="color: #D4AF37; font-weight: 700; font-size: 0.95rem;">🔒 Mutual NDA Contract</div>
                <div style="color: #94A3B8; font-size: 0.78rem; margin: 4px 0 8px 0;">2-Page Non-Disclosure Agreement with trade secret definitions and ₹10,00,000 liquidated damages.</div>
            </div>
            """,
            unsafe_allow_html=True
        )
        if st.button("Load Mutual NDA", key="btn_load_sample_3", use_container_width=True):
            load_sample_document("Non_Disclosure_Agreement_Mutual.pdf")
            st.rerun()

    st.markdown("---")

    # Architecture Flow Banner
    st.markdown("### 🏛️ RAG Pipeline Architecture")
    st.markdown(
        """
        <div class="banner-card">
            <div style="font-weight: 700; color: #D4AF37; font-size: 1.05rem; margin-bottom: 0.6rem;">
                How LegalLens AI Works Under the Hood
            </div>
            <div style="color: #CBD5E1; font-size: 0.88rem; line-height: 1.6;">
                1. <b>PDF Ingestion:</b> PyPDF parses text page-by-page, strictly maintaining source document and page number metadata.<br/>
                2. <b>Recursive Chunking:</b> Text is partitioned into 800-character overlapping chunks respecting legal clause boundaries.<br/>
                3. <b>Dense Embeddings:</b> Hugging Face's <code>all-MiniLM-L6-v2</code> transforms chunks into 384-dimensional semantic vectors.<br/>
                4. <b>FAISS Vector Index:</b> Fast vector indexing computes cosine distance to retrieve only relevant context.<br/>
                5. <b>Local LLM Generation:</b> Ollama runs <code>Qwen 2.5 3B Instruct</code> locally, synthesizing plain-English answers with verifiable page citations.
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    # Legal Glossary Section
    st.markdown("---")
    st.markdown("### 📖 Plain-English Legal Terminology Dictionary")
    st.markdown("Understand common Latin phrases and legal contract jargon instantly:")
    render_glossary_term()


# =========================================================
# PAGE 2: 📄 UPLOAD DOCUMENTS
# =========================================================
elif current_page == "📄 Upload Documents":
    render_header("Upload Legal Documents", "Secure local PDF parsing with automatic text extraction & FAISS vectorization")

    st.markdown(
        """
        Upload one or more legal agreements (Rental agreements, Employment contracts, Commercial leases, NDAs, etc.).
        Every document is processed **locally on your machine** and is never transmitted to any cloud or third-party servers.
        """
    )

    # Display persistent notifications from previous actions
    if st.session_state.upload_notifications:
        for notif in st.session_state.upload_notifications:
            if notif.get("type") == "success":
                st.success(notif.get("msg", ""))
            elif notif.get("type") == "warning":
                st.warning(notif.get("msg", ""))
            elif notif.get("type") == "error":
                st.error(notif.get("msg", ""))
        if st.button("✕ Dismiss Notification", key="dismiss_notifs"):
            st.session_state.upload_notifications = []
            st.rerun()

    uploaded_files = st.file_uploader(
        "Choose PDF Files",
        type=["pdf"],
        accept_multiple_files=True,
        help="Upload standard searchable PDF legal contracts"
    )

    if uploaded_files:
        already_indexed = {get_doc_filename(d) for d in st.session_state.uploaded_documents}
        new_files = [f for f in uploaded_files if f.name not in already_indexed]

        if new_files:
            st.markdown(f"**⚡ {len(new_files)} new contract(s) ready to index:** `{', '.join(f.name for f in new_files)}`")
            if st.button(f"⚡ Process & Index ({len(new_files)} New Contracts)", type="primary", use_container_width=True):
                st.session_state.upload_notifications = []
                progress_bar = st.progress(0)
                status_text = st.empty()
                processed_count = 0

                for i, uploaded_file in enumerate(new_files):
                    filename = uploaded_file.name
                    status_text.text(f"Extracting & chunking: {filename}...")

                    try:
                        bytes_data = uploaded_file.getvalue()
                        # Save backup to UPLOADS_DIR
                        save_path = UPLOADS_DIR / filename
                        save_path.write_bytes(bytes_data)

                        # Process directly from bytes
                        doc_data = st.session_state.doc_processor.process_pdf_file(bytes_data, filename)
                        doc_data["filename"] = filename
                        st.session_state.uploaded_documents.append(doc_data)
                        processed_count += 1
                        st.session_state.upload_notifications.append({
                            "type": "success",
                            "msg": f"✅ Successfully processed and indexed '{filename}' ({doc_data['stats']['total_pages']} pages, {doc_data['stats']['total_chunks']} chunks, {doc_data['stats']['total_words']} words)"
                        })
                    except Exception as e:
                        st.session_state.upload_notifications.append({
                            "type": "error",
                            "msg": f"❌ Failed to process '{filename}': {str(e)}"
                        })

                    progress_bar.progress((i + 1) / len(new_files))

                if processed_count > 0:
                    status_text.text("Rebuilding FAISS Vector Store...")
                    rebuild_vector_index()
                    st.rerun()
        else:
            st.info("All selected files are already indexed and active in AI memory.")

    st.markdown("---")

    # Quick Action Navigation if documents are present
    if st.session_state.uploaded_documents:
        st.markdown(
            """
            <div style="background: linear-gradient(135deg, rgba(212, 175, 55, 0.15) 0%, rgba(21, 28, 44, 0.9) 100%); border: 1px solid #D4AF37; border-radius: 10px; padding: 1.2rem; margin-bottom: 1.5rem;">
                <div style="color: #D4AF37; font-weight: 700; font-size: 1.1rem; margin-bottom: 0.4rem;">
                    🎉 Contracts Successfully Loaded into AI Memory!
                </div>
                <div style="color: #CBD5E1; font-size: 0.88rem; margin-bottom: 0.8rem;">
                    Your legal agreements are parsed, chunked, and indexed in FAISS. Where would you like to begin?
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )
        action_cols = st.columns(4)
        with action_cols[0]:
            if st.button("💬 Ask Questions", key="nav_ask_btn", type="primary", use_container_width=True):
                st.session_state.nav_target = "💬 Ask LegalLens"
                st.rerun()
        with action_cols[1]:
            if st.button("📝 View Summary", key="nav_summary_btn", use_container_width=True):
                st.session_state.nav_target = "📝 Document Summary"
                st.rerun()
        with action_cols[2]:
            if st.button("🔍 Clause Audit", key="nav_clause_btn", use_container_width=True):
                st.session_state.nav_target = "🔍 Clause Analysis"
                st.rerun()
        with action_cols[3]:
            if st.button("⚠️ Risk Analysis", key="nav_risk_btn", use_container_width=True):
                st.session_state.nav_target = "⚠️ Risk Analysis"
                st.rerun()

    # Display Current Active Documents Table
    st.markdown("### 📋 Active Indexed Contracts")
    if not st.session_state.uploaded_documents:
        st.info("No documents are currently indexed. Please upload files above or load a sample contract from the Dashboard.")
    else:
        for idx, doc in enumerate(st.session_state.uploaded_documents):
            stats = doc.get("stats", {})
            doc_name = get_doc_filename(doc)
            with st.expander(f"📄 {doc_name} — {stats.get('total_pages', 1)} Pages | {stats.get('total_chunks', 1)} Chunks", expanded=False):
                col1, col2, col3, col4 = st.columns(4)
                col1.metric("Pages", stats.get("total_pages", 1))
                col2.metric("Chunks", stats.get("total_chunks", 1))
                col3.metric("Word Count", f"{stats.get('total_words', 0):,}")
                col4.metric("Characters", f"{stats.get('total_characters', 0):,}")

                st.markdown("**Sample Extracted Text Preview (First 500 characters):**")
                st.code(doc.get("full_text", "")[:500] + "...", language="text")

                # Per-document delete option
                if st.button(f"🗑️ Remove '{doc_name}'", key=f"del_doc_{idx}"):
                    st.session_state.uploaded_documents.pop(idx)
                    st.session_state.cached_summaries.clear()
                    st.session_state.cached_clauses.clear()
                    st.session_state.cached_risks.clear()
                    rebuild_vector_index()
                    st.session_state.upload_notifications = [{"type": "info", "msg": f"Removed '{doc_name}' from AI memory."}]
                    st.rerun()

        if st.button("🗑️ Clear All Indexed Documents", type="secondary"):
            st.session_state.uploaded_documents = []
            st.session_state.vector_manager = None
            st.session_state.cached_summaries = {}
            st.session_state.cached_clauses = {}
            st.session_state.cached_risks = {}
            st.session_state.conversation_manager.clear()
            st.session_state.upload_notifications = [{"type": "info", "msg": "All indexed documents have been cleared."}]
            st.rerun()


# =========================================================
# PAGE 3: 📝 DOCUMENT SUMMARY
# =========================================================
elif current_page == "📝 Document Summary":
    render_header("AI Document Summarization", "Comprehensive, structured summaries in plain, everyday English")

    if not st.session_state.uploaded_documents:
        st.warning("⚠️ No documents uploaded yet. Please upload a PDF contract or load a sample contract from the Dashboard.")
    else:
        doc_names = [get_doc_filename(d) for d in st.session_state.uploaded_documents]
        selected_doc_name = st.selectbox("Select Document to Summarize", doc_names)

        selected_doc = next((d for d in st.session_state.uploaded_documents if get_doc_filename(d) == selected_doc_name), None)

        if not selected_doc:
            st.warning("Selected document could not be found.")
        else:
            summary_mode = st.radio(
                "Summary Detail Level",
                ["Detailed Clause-by-Clause Summary", "Concise Executive Summary (Quick Read)"],
                horizontal=True
            )
            is_detailed = (summary_mode == "Detailed Clause-by-Clause Summary")

            cache_key = f"{selected_doc_name}_{'detailed' if is_detailed else 'short'}"

            if st.button("Generate AI Summary", type="primary"):
                with st.spinner(f"Analyzing {selected_doc_name} with {st.session_state.selected_model}..."):
                    try:
                        summarizer = DocumentSummarizer(model_name=st.session_state.selected_model)
                        result = summarizer.generate_summary(selected_doc["full_text"], detailed=is_detailed)
                        st.session_state.cached_summaries[cache_key] = result["summary"]
                    except Exception as e:
                        st.error(f"Error generating summary: {str(e)}")

            # Display Summary
            if cache_key in st.session_state.cached_summaries:
                st.markdown("---")
                st.markdown(
                    f"""
                    <div class="banner-card">
                        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.8rem;">
                            <span style="font-size: 1.15rem; font-weight: 700; color: #D4AF37;">📜 Summary: {selected_doc_name}</span>
                            <span class="badge-doc">{'Detailed Breakdown' if is_detailed else 'Executive Brief'}</span>
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )
                st.markdown(st.session_state.cached_summaries[cache_key])

                # Download Summary Option
                st.download_button(
                    label="📥 Download Summary as Markdown",
                    data=st.session_state.cached_summaries[cache_key],
                    file_name=f"{selected_doc_name}_summary.md",
                    mime="text/markdown"
                )


# =========================================================
# PAGE 4: 💬 ASK LEGALLENS (CONVERSATIONAL RAG)
# =========================================================
elif current_page == "💬 Ask LegalLens":
    render_header("Ask LegalLens — Conversational Contract QA", "Ask questions in plain English with verifiable page citations")

    if not st.session_state.vector_manager or not st.session_state.uploaded_documents:
        st.warning("⚠️ No documents indexed. Please upload contracts or load a sample contract from the Dashboard to start questioning.")
    else:
        # Suggested Questions Pills
        st.markdown("<div style='font-size: 0.88rem; font-weight: 600; color: #D4AF37; margin-bottom: 0.4rem;'>💡 Suggested Questions (Click to Ask):</div>", unsafe_allow_html=True)
        suggested_q_cols = st.columns(3)
        sample_questions = [
            "What is the security deposit and when will I get it back?",
            "What happens if I terminate the agreement early?",
            "Are there any late payment penalties or interest charges?",
            "Who is responsible for repairs and maintenance?",
            "What are the notice period requirements?",
            "Which clauses require my special attention?"
        ]

        for i, q in enumerate(sample_questions):
            col = suggested_q_cols[i % 3]
            with col:
                if st.button(f"❓ {q}", key=f"sugg_q_{i}", use_container_width=True):
                    st.session_state.suggested_question_to_ask = q
                    st.rerun()

        st.markdown("---")

        # Display Chat History
        for msg in st.session_state.conversation_manager.messages:
            if msg["role"] == "user":
                with st.chat_message("user"):
                    st.markdown(f"**You:** {msg['content']}")
            else:
                with st.chat_message("assistant", avatar="⚖️"):
                    st.markdown(msg["content"])
                    if msg.get("sources"):
                        with st.expander("📚 View Supporting Source Excerpts & Citations", expanded=False):
                            for idx, s in enumerate(msg["sources"], 1):
                                st.markdown(
                                    f"""
                                    <div class="citation-box">
                                        <b>[{idx}] {s.get('source', 'Contract')}</b> — <i>Page {s.get('page', 1)}</i><br/>
                                        <span style="color: #CBD5E1;">"{s.get('content', '')[:300]}..."</span>
                                    </div>
                                    """,
                                    unsafe_allow_html=True
                                )

        # Check if a suggested question was clicked
        pending_question = None
        if st.session_state.suggested_question_to_ask:
            pending_question = st.session_state.suggested_question_to_ask
            st.session_state.suggested_question_to_ask = None

        # Chat Input Box
        user_input = st.chat_input("Ask any question about your uploaded legal contracts...") or pending_question

        if user_input:
            # 1. Add User Message
            st.session_state.conversation_manager.add_user_message(user_input)
            with st.chat_message("user"):
                st.markdown(f"**You:** {user_input}")

            # 2. Generate Assistant Response
            with st.chat_message("assistant", avatar="⚖️"):
                try:
                    rag_pipeline = RAGPipeline(
                        vector_store_manager=st.session_state.vector_manager,
                        model_name=st.session_state.selected_model
                    )
                    history_context = st.session_state.conversation_manager.get_formatted_history()

                    with st.spinner("Searching vector index for relevant clauses..."):
                        token_stream, sources = rag_pipeline.answer_question_stream(
                            question=user_input,
                            chat_history=history_context
                        )

                    # Stream response live in real-time
                    answer_text = st.write_stream(token_stream)

                    # Display Sources
                    if sources:
                        with st.expander("📚 View Supporting Source Excerpts & Citations", expanded=True):
                            for idx, s in enumerate(sources, 1):
                                st.markdown(
                                    f"""
                                    <div class="citation-box">
                                        <b>[{idx}] {s.get('source', 'Contract')}</b> — <i>Page {s.get('page', 1)}</i><br/>
                                        <span style="color: #CBD5E1;">"{s.get('content', '')[:300]}..."</span>
                                    </div>
                                    """,
                                    unsafe_allow_html=True
                                )

                    # Record in conversation manager
                    st.session_state.conversation_manager.add_assistant_message(
                        message=answer_text,
                        sources=sources,
                        model_used=st.session_state.selected_model
                    )

                except Exception as e:
                    st.error(f"❌ Error retrieving answer: {str(e)}")


# =========================================================
# PAGE 5: 🔍 CLAUSE ANALYSIS
# =========================================================
elif current_page == "🔍 Clause Analysis":
    render_header("Important Clause Detection", "Extract, categorize, and interpret vital contractual provisions")

    if not st.session_state.uploaded_documents:
        st.warning("⚠️ No documents uploaded yet. Please upload a contract or load a sample contract from the Dashboard.")
    else:
        doc_names = [get_doc_filename(d) for d in st.session_state.uploaded_documents]
        selected_doc_name = st.selectbox("Select Contract to Analyze", doc_names)
        selected_doc = next((d for d in st.session_state.uploaded_documents if get_doc_filename(d) == selected_doc_name), None)

        if not selected_doc:
            st.warning("Selected document could not be found.")
        else:
            st.markdown(
                """
                This module automatically scans for 8 critical contractual clauses:
                **Termination, Payment, Liability, Confidentiality, Penalties, Renewal, Indemnification, and Dispute Resolution.**
                """
            )

            if st.button("Scan & Detect Clauses", type="primary"):
                with st.spinner(f"Extracting clauses from {selected_doc_name}..."):
                    try:
                        detector = ClauseDetector(model_name=st.session_state.selected_model)
                        analysis_result = detector.detect_clauses(selected_doc["full_text"])
                        st.session_state.cached_clauses[selected_doc_name] = analysis_result["analysis"]
                    except Exception as e:
                        st.error(f"Error detecting clauses: {str(e)}")

            if selected_doc_name in st.session_state.cached_clauses:
                st.markdown("---")
                st.markdown(
                    f"""
                    <div class="banner-card">
                        <div style="font-weight: 700; font-size: 1.15rem; color: #D4AF37;">
                            🔍 Clause Audit Report: {selected_doc_name}
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )
                st.markdown(st.session_state.cached_clauses[selected_doc_name])


# =========================================================
# PAGE 6: ⚠️ RISK ANALYSIS
# =========================================================
elif current_page == "⚠️ Risk Analysis":
    render_header("Contract Risk & Fairness Assessment", "Identify concerning clauses, hidden penalties, and one-sided liabilities")

    if not st.session_state.uploaded_documents:
        st.warning("⚠️ No documents uploaded yet. Please upload a contract or load a sample contract from the Dashboard.")
    else:
        doc_names = [get_doc_filename(d) for d in st.session_state.uploaded_documents]
        selected_doc_name = st.selectbox("Select Contract to Audit for Risks", doc_names)
        selected_doc = next((d for d in st.session_state.uploaded_documents if get_doc_filename(d) == selected_doc_name), None)

        if not selected_doc:
            st.warning("Selected document could not be found.")
        else:
            st.markdown(
                """
                The Risk Analysis engine audits agreements for:
                - **High Priority Risks:** Uncapped liabilities, harsh forfeitures, or one-sided termination rights.
                - **Medium Priority Risks:** Vague deadlines, automatic escalations, or restrictive covenants.
                - **Low Priority Risks:** Minor procedural formalities or standard boilerplate conditions.
                """
            )

            if st.button("Run Risk Audit", type="primary"):
                with st.spinner(f"Auditing legal risks in {selected_doc_name}..."):
                    try:
                        analyzer = RiskAnalyzer(model_name=st.session_state.selected_model)
                        report = analyzer.analyze_risks(selected_doc["full_text"])
                        st.session_state.cached_risks[selected_doc_name] = report["risk_report"]
                    except Exception as e:
                        st.error(f"Error auditing risks: {str(e)}")

            if selected_doc_name in st.session_state.cached_risks:
                st.markdown("---")
                st.markdown(
                    f"""
                    <div class="banner-card">
                        <div style="font-weight: 700; font-size: 1.15rem; color: #D4AF37;">
                            ⚠️ Prioritized Risk Report: {selected_doc_name}
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )
                st.markdown(st.session_state.cached_risks[selected_doc_name])


# =========================================================
# PAGE 7: ⚖️ CONTRACT COMPARISON
# =========================================================
elif current_page == "⚖️ Contract Comparison":
    render_header("Contract Comparison Engine", "Side-by-side comparative analysis of two legal agreements")

    if len(st.session_state.uploaded_documents) < 2:
        st.warning("⚠️ Contract comparison requires at least 2 active documents.")
        st.markdown("You can quickly load both **Residential Tenancy** and **Commercial Lease (V2)** from the **Dashboard**!")
    else:
        doc_names = [get_doc_filename(d) for d in st.session_state.uploaded_documents]

        col1, col2 = st.columns(2)
        with col1:
            doc_a_name = st.selectbox("Select First Contract (Document A)", doc_names, index=0)
        with col2:
            default_b_idx = 1 if len(doc_names) > 1 else 0
            doc_b_name = st.selectbox("Select Second Contract (Document B)", doc_names, index=default_b_idx)

        if doc_a_name == doc_b_name:
            st.info("Please select two distinct contracts to generate a comparative analysis.")
        else:
            doc_a = next((d for d in st.session_state.uploaded_documents if get_doc_filename(d) == doc_a_name), None)
            doc_b = next((d for d in st.session_state.uploaded_documents if get_doc_filename(d) == doc_b_name), None)

            if not doc_a or not doc_b:
                st.warning("One or both selected contracts could not be found.")
            else:
                if st.button("Compare Contracts Side-by-Side", type="primary"):
                    with st.spinner(f"Comparing '{doc_a_name}' vs '{doc_b_name}' with {st.session_state.selected_model}..."):
                        try:
                            comparator = ContractComparator(model_name=st.session_state.selected_model)
                            result = comparator.compare_contracts(
                                doc_a_name=doc_a_name,
                                doc_a_text=doc_a["full_text"],
                                doc_b_name=doc_b_name,
                                doc_b_text=doc_b["full_text"]
                            )
                            st.session_state.comparison_result = result
                        except Exception as e:
                            st.error(f"Error during contract comparison: {str(e)}")

                if st.session_state.comparison_result:
                    res = st.session_state.comparison_result
                    st.markdown("---")
                    st.markdown(
                        f"""
                        <div class="banner-card">
                            <div style="font-weight: 700; font-size: 1.15rem; color: #D4AF37;">
                                ⚖️ Comparative Analysis: {res['doc_a']} vs {res['doc_b']}
                            </div>
                        </div>
                        """,
                        unsafe_allow_html=True
                    )
                    st.markdown(res["comparison"])


# =========================================================
# PAGE 8: 📜 CONVERSATION HISTORY
# =========================================================
elif current_page == "📜 Conversation History":
    render_header("Consultation Transcript & History", "Review previous Q&A discussions and export consultation notes")

    messages = st.session_state.conversation_manager.messages

    if not messages:
        st.info("No conversation history recorded yet. Questions asked in 'Ask LegalLens' will appear here.")
    else:
        st.markdown(f"**Total Q&A Turns:** {len(messages) // 2} exchanges")

        # Export Buttons
        btn_col1, btn_col2, btn_col3 = st.columns([1, 1, 2])
        with btn_col1:
            st.download_button(
                label="📥 Export as Markdown (.md)",
                data=st.session_state.conversation_manager.export_as_markdown(),
                file_name="LegalLens_Consultation_Transcript.md",
                mime="text/markdown",
                use_container_width=True
            )
        with btn_col2:
            st.download_button(
                label="📥 Export as JSON (.json)",
                data=st.session_state.conversation_manager.export_as_json(),
                file_name="LegalLens_Consultation_Transcript.json",
                mime="application/json",
                use_container_width=True
            )
        with btn_col3:
            if st.button("🗑️ Clear Transcript History", use_container_width=True):
                st.session_state.conversation_manager.clear()
                st.success("Conversation history cleared.")
                st.rerun()

        st.markdown("---")

        for idx, msg in enumerate(messages, 1):
            role = "👤 User" if msg["role"] == "user" else "⚖️ LegalLens AI"
            time_str = msg.get("timestamp", "")[:19].replace("T", " ")

            with st.container():
                st.markdown(f"**{role}** &nbsp;•&nbsp; <span style='font-size:0.75rem; color:#94A3B8;'>{time_str}</span>", unsafe_allow_html=True)
                st.markdown(msg["content"])

                if msg.get("sources"):
                    with st.expander(f"📚 {len(msg['sources'])} Cited Sources", expanded=False):
                        for s_idx, s in enumerate(msg["sources"], 1):
                            st.markdown(
                                f"""
                                <div class="citation-box">
                                    <b>[{s_idx}] {s.get('source', 'Contract')}</b> — <i>Page {s.get('page', 1)}</i><br/>
                                    <span style="color: #CBD5E1;">"{s.get('content', '')[:250]}..."</span>
                                </div>
                                """,
                                unsafe_allow_html=True
                            )
                st.markdown("<br/>", unsafe_allow_html=True)
