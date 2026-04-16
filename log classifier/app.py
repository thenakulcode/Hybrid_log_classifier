import streamlit as st
import requests

st.set_page_config(
    page_title="Log Classifier",
    page_icon="📊",
    layout="centered",
)

st.markdown("""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans:wght@300;400;500;600&display=swap');

        html, body, [class*="css"] {
            font-family: 'IBM Plex Sans', sans-serif;
        }

        .main {
            background-color: #0e0e10;
        }

        .block-container {
            padding-top: 3rem;
            padding-bottom: 3rem;
            max-width: 680px;
        }

        /* Header */
        .header-label {
            font-family: 'IBM Plex Mono', monospace;
            font-size: 11px;
            letter-spacing: 0.15em;
            color: #5eead4;
            text-transform: uppercase;
            margin-bottom: 0.4rem;
        }

        h1 {
            font-size: 2rem !important;
            font-weight: 600 !important;
            color: #f1f5f9 !important;
            line-height: 1.2 !important;
            margin-bottom: 0.4rem !important;
        }

        .subtitle {
            font-size: 14px;
            color: #64748b;
            margin-bottom: 2.5rem;
            line-height: 1.6;
        }

        /* Divider */
        .divider {
            border: none;
            border-top: 1px solid #1e293b;
            margin: 2rem 0;
        }

        /* Upload zone */
        [data-testid="stFileUploader"] {
            background: #131318 !important;
            border: 1px dashed #1e3a5f !important;
            border-radius: 12px !important;
            padding: 1.5rem !important;
            transition: border-color 0.2s;
        }

        [data-testid="stFileUploader"]:hover {
            border-color: #3b82f6 !important;
        }

        [data-testid="stFileUploader"] label {
            color: #94a3b8 !important;
            font-size: 14px !important;
        }

        /* Uploaded file info */
        .file-info-card {
            background: #0f1a2e;
            border: 1px solid #1e3a5f;
            border-radius: 10px;
            padding: 1rem 1.25rem;
            display: flex;
            align-items: center;
            gap: 12px;
            margin-top: 1rem;
        }

        .file-icon {
            font-size: 22px;
        }

        .file-meta {
            font-size: 13px;
            color: #94a3b8;
        }

        .file-name {
            font-family: 'IBM Plex Mono', monospace;
            font-size: 13px;
            color: #e2e8f0;
            font-weight: 500;
        }

        /* Classify button */
        .stButton > button {
            width: 100%;
            background: #1d4ed8 !important;
            color: #fff !important;
            font-family: 'IBM Plex Sans', sans-serif !important;
            font-size: 14px !important;
            font-weight: 500 !important;
            border: none !important;
            border-radius: 8px !important;
            padding: 0.65rem 1.5rem !important;
            letter-spacing: 0.02em;
            transition: background 0.2s !important;
            cursor: pointer;
        }

        .stButton > button:hover {
            background: #2563eb !important;
        }

        .stButton > button:active {
            background: #1e40af !important;
        }

        /* Spinner */
        .stSpinner > div {
            border-top-color: #3b82f6 !important;
        }

        /* Status messages */
        .stSuccess {
            background: #052e16 !important;
            border: 1px solid #166534 !important;
            border-radius: 8px !important;
            color: #86efac !important;
            font-size: 14px !important;
        }

        .stError {
            background: #1c0a0a !important;
            border: 1px solid #7f1d1d !important;
            border-radius: 8px !important;
            color: #fca5a5 !important;
            font-size: 14px !important;
        }

        /* Download button */
        .stDownloadButton > button {
            width: 100%;
            background: transparent !important;
            color: #3b82f6 !important;
            font-family: 'IBM Plex Sans', sans-serif !important;
            font-size: 14px !important;
            font-weight: 500 !important;
            border: 1px solid #1d4ed8 !important;
            border-radius: 8px !important;
            padding: 0.6rem 1.25rem !important;
            transition: all 0.2s !important;
        }

        .stDownloadButton > button:hover {
            background: #1d4ed820 !important;
            border-color: #3b82f6 !important;
        }

        /* Step badges */
        .step-row {
            display: flex;
            gap: 1rem;
            margin-bottom: 2rem;
        }

        .step-badge {
            background: #131318;
            border: 1px solid #1e293b;
            border-radius: 8px;
            padding: 0.7rem 1rem;
            flex: 1;
            text-align: center;
        }

        .step-num {
            font-family: 'IBM Plex Mono', monospace;
            font-size: 10px;
            color: #3b82f6;
            letter-spacing: 0.1em;
            display: block;
            margin-bottom: 4px;
        }

        .step-label {
            font-size: 12px;
            color: #64748b;
        }
    </style>
""", unsafe_allow_html=True)


# ── Header ──────────────────────────────────────────────────────────
st.markdown('<p class="header-label">NLP + LLM Pipeline</p>', unsafe_allow_html=True)
st.markdown("# AI Log Classifier")
st.markdown('<p class="subtitle">Upload a structured CSV file — the pipeline will parse, classify, and return an annotated result in seconds.</p>', unsafe_allow_html=True)

# ── How it works ─────────────────────────────────────────────────────
st.markdown("""
<div class="step-row">
  <div class="step-badge"><span class="step-num">01</span><span class="step-label">Upload CSV</span></div>
  <div class="step-badge"><span class="step-num">02</span><span class="step-label">NLP + LLM analysis</span></div>
  <div class="step-badge"><span class="step-num">03</span><span class="step-label">Download result</span></div>
</div>
""", unsafe_allow_html=True)

st.markdown('<hr class="divider">', unsafe_allow_html=True)

# ── File Upload ───────────────────────────────────────────────────────
uploaded_file = st.file_uploader(
    "Drop your CSV file here, or click to browse",
    type=["csv"],
    label_visibility="visible",
)

if uploaded_file is not None:
    file_size_kb = round(len(uploaded_file.getvalue()) / 1024, 1)

    st.markdown(f"""
    <div class="file-info-card">
        <span class="file-icon">📄</span>
        <div>
            <div class="file-name">{uploaded_file.name}</div>
            <div class="file-meta">{file_size_kb} KB &nbsp;·&nbsp; text/csv</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    if st.button("⚡  Run Classification"):
        with st.spinner("Classifying logs — this may take a moment..."):
            try:
                response = requests.post(
                    "http://127.0.0.1:8000/classify/",
                    files={"file": (uploaded_file.name, uploaded_file.getvalue(), "text/csv")},
                    timeout=60,
                )

                if response.status_code == 200:
                    st.success("✓  Classification complete — your results are ready.")
                    st.markdown("<br>", unsafe_allow_html=True)
                    st.download_button(
                        label="⬇  Download classified output (CSV)",
                        data=response.content,
                        file_name="classified_output.csv",
                        mime="text/csv",
                    )
                else:
                    st.error(f"✗  Server returned status {response.status_code}. Please check the backend and try again.")

            except requests.exceptions.ConnectionError:
                st.error("✗  Could not connect to the backend at http://127.0.0.1:8000. Make sure it is running.")
            except requests.exceptions.Timeout:
                st.error("✗  Request timed out. The file may be too large, or the server is under load.")

else:
    st.markdown("""
    <p style="font-size:13px; color:#334155; text-align:center; margin-top:1rem;">
        Accepted format: CSV with a header row containing log entries
    </p>
    """, unsafe_allow_html=True)

st.markdown('<hr class="divider">', unsafe_allow_html=True)
st.markdown('<p style="font-size:12px; color:#1e293b; text-align:center; font-family: IBM Plex Mono, monospace;">Powered by Anthropic · FastAPI backend</p>', unsafe_allow_html=True)