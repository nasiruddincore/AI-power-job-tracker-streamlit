import streamlit as st

DARK_MULTI_COLOR_CSS = """
<style>
/* Deep multi-color dark background across the entire app */
.stApp {
    background:
        radial-gradient(circle at 12% 16%, rgba(99, 102, 241, 0.24), transparent 36%),
        radial-gradient(circle at 86% 14%, rgba(236, 72, 153, 0.20), transparent 38%),
        radial-gradient(circle at 80% 84%, rgba(20, 184, 166, 0.18), transparent 40%),
        radial-gradient(circle at 22% 84%, rgba(245, 158, 11, 0.14), transparent 38%),
        linear-gradient(145deg, #090d16 0%, #0f172a 52%, #131126 100%) !important;
    background-attachment: fixed !important;
    color: #f1f5f9 !important;
}

/* Main content area & typography contrast */
[data-testid="stAppViewContainer"],
[data-testid="stHeader"] {
    background: transparent !important;
    color: #f1f5f9 !important;
}

h1, h2, h3, h4, h5, h6, p, span, label, div {
    color: #f1f5f9;
}

.stCaption, [data-testid="stCaptionContainer"] {
    color: #cbd5e1 !important;
}

/* Dark multi-color gradient sidebar */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #090c18 0%, #17153b 52%, #24123a 100%) !important;
    border-right: 1px solid rgba(148, 163, 184, 0.18) !important;
}

section[data-testid="stSidebar"] * {
    color: #f8fafc !important;
}

/* Elevated dark cards & forms */
div[data-testid="stForm"],
div[data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(15, 23, 42, 0.86) !important;
    backdrop-filter: blur(12px);
    border: 1px solid rgba(129, 140, 248, 0.28) !important;
    border-radius: 16px !important;
    box-shadow: 0 12px 28px rgba(0, 0, 0, 0.42) !important;
}

/* Input fields, text areas & selectboxes */
input, textarea, [data-baseweb="select"] > div, [data-baseweb="input"] > div {
    background-color: #1e293b !important;
    color: #f8fafc !important;
    border-color: rgba(148, 163, 184, 0.35) !important;
}

input::placeholder, textarea::placeholder {
    color: #94a3b8 !important;
    opacity: 1 !important;
}

/* Dropdown popover menus */
[data-baseweb="popover"] ul,
[data-baseweb="menu"] {
    background-color: #1e293b !important;
    color: #f8fafc !important;
    border: 1px solid rgba(148, 163, 184, 0.3) !important;
}

[data-baseweb="menu"] li:hover {
    background-color: #334155 !important;
    color: #ffffff !important;
}

/* Metric cards */
div[data-testid="stMetric"] {
    background: linear-gradient(135deg, rgba(30, 41, 59, 0.92), rgba(15, 23, 42, 0.95)) !important;
    border: 1px solid rgba(129, 140, 248, 0.28) !important;
    border-left: 5px solid #818cf8 !important;
    border-radius: 14px !important;
    padding: 12px 16px !important;
    box-shadow: 0 8px 20px rgba(0, 0, 0, 0.35) !important;
}

[data-testid="stMetricValue"] {
    color: #ffffff !important;
}

[data-testid="stMetricLabel"] {
    color: #cbd5e1 !important;
}

/* Standard & primary buttons */
button {
    color: #f8fafc !important;
}

button[kind="secondary"] {
    background-color: #1e293b !important;
    border: 1px solid rgba(148, 163, 184, 0.35) !important;
    color: #f8fafc !important;
}

button[kind="secondary"]:hover {
    background-color: #334155 !important;
    border-color: #818cf8 !important;
}

button[kind="primary"] {
    background: linear-gradient(90deg, #6366f1 0%, #a855f7 52%, #ec4899 100%) !important;
    border: none !important;
    color: #ffffff !important;
    font-weight: 600 !important;
    border-radius: 10px !important;
}

button[kind="primary"]:hover {
    filter: brightness(1.1);
}

/* Tabs bar & active tab contrast */
[data-baseweb="tab-list"] {
    background-color: rgba(15, 23, 42, 0.72) !important;
    border-radius: 12px !important;
    padding: 4px !important;
    gap: 6px !important;
}

button[data-baseweb="tab"] {
    color: #cbd5e1 !important;
    font-weight: 600 !important;
    border-radius: 9px !important;
    background: transparent !important;
}

button[data-baseweb="tab"][aria-selected="true"] {
    background: linear-gradient(90deg, rgba(99, 102, 241, 0.35), rgba(236, 72, 153, 0.30)) !important;
    color: #ffffff !important;
}

/* Auth hero banner */
.auth-hero {
    background: linear-gradient(125deg, #312e81 0%, #6b21a8 52%, #9d174d 100%);
    border: 1px solid rgba(244, 114, 182, 0.35);
    padding: 24px 28px;
    border-radius: 18px;
    color: #ffffff;
    margin-bottom: 18px;
    box-shadow: 0 14px 30px rgba(0, 0, 0, 0.45);
}

.auth-hero h1 {
    color: #ffffff !important;
    margin: 0 0 6px 0;
    font-size: 2rem;
}

.auth-hero p {
    color: #f1f5f9 !important;
    margin: 0;
}

/* File uploader dropzone in dark mode */
[data-testid="stFileUploaderDropzone"] {
    background-color: #1e293b !important;
    border: 1px dashed rgba(129, 140, 248, 0.5) !important;
    color: #f1f5f9 !important;
}
</style>
"""


def apply_theme() -> None:
    st.markdown(DARK_MULTI_COLOR_CSS, unsafe_allow_html=True)