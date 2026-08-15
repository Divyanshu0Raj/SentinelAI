
"""
SentinelAI — AI Powered Disaster Assessment Platform
Frontend (Streamlit)

Talks to a FastAPI backend at http://127.0.0.1:8000/analyze which returns
Gemini Vision feature detections plus a Random Forest severity prediction.
This module owns presentation only; it does not modify or assume anything
about backend internals beyond the documented response contract.
"""

from __future__ import annotations

import io
from typing import Any

import requests
import streamlit as st
from PIL import Image, UnidentifiedImageError

# =====================================================================
# CONSTANTS
# =====================================================================

import os

API_URL = os.getenv(
    "BACKEND_URL",
    "http://127.0.0.1:8000"
) + "/analyze"
REQUEST_TIMEOUT_SECONDS = 30

FEATURE_ICONS: dict[str, str] = {
    "fire": "🔥",
    "smoke": "💨",
    "flood": "🌊",
    "building": "🏢",
    "road": "🛣️",
    "vehicles": "🚗",
    "people": "🧍",
    "trees": "🌳",
    "collapsed_structure": "🏚️",
}

SEVERITY_STYLE: dict[str, dict[str, str]] = {
    "High": {"icon": "🔴", "css_class": "badge-high"},
    "Medium": {"icon": "🟠", "css_class": "badge-medium"},
    "Low": {"icon": "🟢", "css_class": "badge-low"},
}

NAV_PAGES = ("Dashboard", "History", "About", "Settings")


# =====================================================================
# PAGE CONFIG (must run first)
# =====================================================================

st.set_page_config(
    page_title="SentinelAI",
    page_icon="🛰️",
    layout="wide",
    initial_sidebar_state="expanded",
)


# =====================================================================
# STYLING
# CSS is used only to restyle native Streamlit components (targeting
# Streamlit's own emitted classes / st.container(key=...) hooks). No
# layout is built from raw HTML — every structural element below is a
# real Streamlit component (st.container, st.columns, st.metric, etc).
# =====================================================================

def inject_css() -> None:
    """Inject global styling. Styling only — no layout markup."""
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600;700&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500&display=swap');

        :root{
            --bg:#08080D;
            --surface:rgba(255,255,255,0.04);
            --border:rgba(255,255,255,0.08);
            --purple:#7C3AED;
            --blue:#2563EB;
            --cyan:#06B6D4;
            --text-primary:#F5F5F7;
            --text-secondary:#9CA3AF;
            --success:#10B981;
            --warning:#F59E0B;
            --danger:#EF4444;
        }

        html, body, [data-testid="stAppViewContainer"]{
            background:
                radial-gradient(circle at 15% 0%, rgba(124,58,237,0.12), transparent 45%),
                radial-gradient(circle at 85% 15%, rgba(6,182,212,0.10), transparent 40%),
                var(--bg);
            color:var(--text-primary);
            font-family:'Inter', sans-serif;
        }

        h1, h2, h3, h4 { font-family:'Space Grotesk', sans-serif; letter-spacing:-0.01em; }

        header[data-testid="stHeader"]{ background:transparent; }
        #MainMenu, footer { visibility:hidden; }

        .block-container{ padding-top:1.5rem; max-width:1280px; }

        /* ---------- Sidebar ---------- */
        section[data-testid="stSidebar"]{
            background:#0B0B12;
            border-right:1px solid var(--border);
        }
        section[data-testid="stSidebar"] .st-key-sidebar_logo{
            padding:8px 4px 18px 4px;
            border-bottom:1px solid var(--border);
            margin-bottom:18px;
        }

        /* ---------- Glass card containers (via st.container(key=...)) ---------- */
        .st-key-hero_card, .st-key-upload_card, .st-key-report_card,
        .st-key-status_card, .st-key-preview_card, .st-key-feature_card{
            background:var(--surface);
            backdrop-filter:blur(18px);
            border:1px solid var(--border);
            border-radius:20px;
            padding:6px 8px;
        }

        .st-key-report_card{ border-left:4px solid var(--blue); border-radius:14px; }

        /* ---------- Typography helpers ---------- */
        .eyebrow{
            text-transform:uppercase;
            letter-spacing:0.14em;
            font-size:12px;
            color:var(--cyan);
            font-weight:600;
        }
        .gradient-title{
            font-size:46px;
            font-weight:700;
            margin:2px 0 6px 0;
            background:linear-gradient(90deg, var(--purple), var(--blue), var(--cyan));
            -webkit-background-clip:text;
            -webkit-text-fill-color:transparent;
        }
        .subtitle{ color:var(--text-secondary); font-size:17px; margin-bottom:6px; }
        .mono{ font-family:'JetBrains Mono', monospace; }

        /* ---------- Live pulse indicator (signature element) ---------- */
        .pulse-dot{
            display:inline-block;
            width:8px; height:8px;
            border-radius:50%;
            background:var(--success);
            margin-right:8px;
            box-shadow:0 0 0 0 rgba(16,185,129,0.6);
            animation:pulse 2s infinite;
            vertical-align:middle;
        }
        .pulse-dot.idle{ background:#4B5563; animation:none; box-shadow:none; }
        @keyframes pulse{
            0%   { box-shadow:0 0 0 0 rgba(16,185,129,0.55); }
            70%  { box-shadow:0 0 0 8px rgba(16,185,129,0); }
            100% { box-shadow:0 0 0 0 rgba(16,185,129,0); }
        }
        .status-line{ font-size:14px; color:var(--text-secondary); margin:6px 0; }

        /* ---------- Severity badge ---------- */
        .badge{
            display:inline-block;
            padding:10px 20px;
            border-radius:40px;
            font-weight:700;
            font-size:15px;
        }
        .badge-high{ background:rgba(239,68,68,0.16); color:#FCA5A5; border:1px solid rgba(239,68,68,0.4); }
        .badge-medium{ background:rgba(245,158,11,0.16); color:#FCD34D; border:1px solid rgba(245,158,11,0.4); }
        .badge-low{ background:rgba(16,185,129,0.16); color:#6EE7B7; border:1px solid rgba(16,185,129,0.4); }

        /* ---------- File uploader ---------- */
        [data-testid="stFileUploaderDropzone"]{
            background:rgba(124,58,237,0.05);
            border-radius:16px;
            border:1.5px dashed rgba(124,58,237,0.5);
        }

        /* ---------- Buttons ---------- */
        div.stButton>button, div.stDownloadButton>button{
            width:100%;
            border-radius:14px;
            font-weight:600;
            border:none;
            transition:transform .15s ease, box-shadow .15s ease;
        }
        div.stButton>button[kind="primary"]{
            background:linear-gradient(90deg, var(--blue), var(--purple));
            color:white;
        }
        div.stButton>button[kind="primary"]:hover{
            transform:translateY(-1px);
            box-shadow:0 10px 26px rgba(37,99,235,0.35);
        }
        div.stDownloadButton>button{
            background:rgba(255,255,255,0.06);
            color:var(--text-primary);
            border:1px solid var(--border);
        }

        /* ---------- Sidebar nav (radio restyled as a nav list) ---------- */
        section[data-testid="stSidebar"] div[role="radiogroup"] label{
            padding:8px 10px;
            border-radius:10px;
            margin-bottom:2px;
        }

        img{ border-radius:16px; }

        /* Respect reduced-motion preference */
        @media (prefers-reduced-motion: reduce){
            .pulse-dot{ animation:none; }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


# =====================================================================
# SESSION STATE
# =====================================================================

def init_session_state() -> None:
    """Create all session_state keys exactly once."""
    defaults: dict[str, Any] = {
        "uploaded_name": None,
        "analysis_data": None,
        "nav_page": "Dashboard",
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


# =====================================================================
# BACKEND CALL
# =====================================================================

def call_backend(
    file_bytes: bytes, filename: str, mimetype: str
) -> tuple[dict[str, Any] | None, str | None]:
    """POST an image to the analysis endpoint.

    Returns (data, error_message). Exactly one of the two is not None.
    """
    try:
        response = requests.post(
            API_URL,
            files={"file": (filename, file_bytes, mimetype)},
            timeout=REQUEST_TIMEOUT_SECONDS,
        )
        response.raise_for_status()
    except requests.exceptions.ConnectionError:
        return None, (
            "Can't reach the SentinelAI backend. Make sure the FastAPI "
            f"server is running at {API_URL.rsplit('/', 1)[0]}."
        )
    except requests.exceptions.Timeout:
        return None, "The backend took too long to respond. Try again."
    except requests.exceptions.HTTPError as exc:
        return None, f"The backend returned an error ({exc.response.status_code})."
    except requests.exceptions.RequestException as exc:
        return None, f"Request failed: {exc}"

    try:
        return response.json(), None
    except ValueError:
        return None, "The backend response wasn't valid JSON."


def validate_image(file_bytes: bytes) -> str | None:
    """Return an error message if the bytes aren't a readable image, else None."""
    try:
        Image.open(io.BytesIO(file_bytes)).verify()
        return None
    except UnidentifiedImageError:
        return "This file doesn't look like a valid image. Try a PNG, JPG, or WEBP."
    except Exception:
        return "Couldn't read this image file. Try a different one."


# =====================================================================
# SIDEBAR
# =====================================================================

def render_sidebar() -> str:
    """Render the sidebar logo and visual navigation. Returns the active page."""
    with st.sidebar:
        with st.container(key="sidebar_logo"):
            st.markdown(
                '<span style="font-size:28px;">🛰️</span> '
                '<span style="font-family:\'Space Grotesk\',sans-serif;'
                'font-weight:700;font-size:20px;">SentinelAI</span>',
                unsafe_allow_html=True,
            )
            st.caption("Disaster Intelligence Console")

        page = st.radio(
            "Navigation",
            NAV_PAGES,
            index=NAV_PAGES.index(st.session_state.nav_page),
            label_visibility="collapsed",
            key="nav_radio",
        )
        st.session_state.nav_page = page

        st.divider()
        st.caption("v1.0 · Gemini Vision + Random Forest")

    return page


# =====================================================================
# DASHBOARD — HERO
# =====================================================================

def render_hero() -> None:
    with st.container(key="hero_card"):
        col_text, col_icon = st.columns([3, 1], vertical_alignment="center")
        with col_text:
            st.markdown('<div class="eyebrow">DISASTER INTELLIGENCE</div>', unsafe_allow_html=True)
            st.markdown('<div class="gradient-title">SentinelAI</div>', unsafe_allow_html=True)
            st.markdown(
                '<div class="subtitle">AI Powered Disaster Assessment Platform</div>',
                unsafe_allow_html=True,
            )
            st.write(
                "Upload a scene and SentinelAI reads it with Gemini Vision, "
                "scores severity with a trained Random Forest model, and "
                "returns a response-ready assessment in seconds."
            )
        with col_icon:
            st.markdown(
                '<div style="text-align:center;font-size:64px;">🌍</div>',
                unsafe_allow_html=True,
            )


# =====================================================================
# DASHBOARD — UPLOAD
# =====================================================================

def render_upload() -> Any:
    with st.container(key="upload_card"):
        st.markdown("#### 📤 Upload a scene")
        st.caption("PNG, JPG, JPEG, or WEBP — aerial, satellite, or ground-level images work best.")
        uploaded = st.file_uploader(
            "Upload a disaster scene image",
            type=["png", "jpg", "jpeg", "webp"],
            label_visibility="collapsed",
            key="scene_uploader",
        )
    return uploaded


# =====================================================================
# DASHBOARD — PREVIEW + STATUS COLUMN
# =====================================================================

def render_preview_and_status(uploaded: Any) -> None:
    """Renders the two-column layout: image preview (left) and
    severity / confidence / system status (right). Also owns the
    Analyze button and triggers the backend call.
    """
    left, right = st.columns([1.15, 1], gap="large")

    with left:
        with st.container(key="preview_card"):
            st.markdown("#### 🖼️ Uploaded image")
            try:
                st.image(Image.open(uploaded), caption=uploaded.name, use_container_width=True)
            except Exception:
                st.error("Couldn't preview this image, but you can still try analyzing it.")

    with right:
        with st.container(key="status_card"):
            st.markdown("#### 📊 Assessment")

            analyze_clicked = st.button(
                "🚀 Analyze scene",
                type="primary",
                use_container_width=True,
                key="analyze_button",
            )

            if analyze_clicked:
                file_bytes = uploaded.getvalue()
                image_error = validate_image(file_bytes)
                if image_error:
                    st.session_state.analysis_data = None
                    st.error(image_error)
                else:
                    with st.status("Running assessment…", expanded=True) as status:
                        st.write("Sending image to the backend…")
                        data, error = call_backend(file_bytes, uploaded.name, uploaded.type)
                        if error:
                            status.update(label="Assessment failed", state="error")
                            st.session_state.analysis_data = None
                            st.error(error)
                        else:
                            st.write("Gemini Vision — features extracted")
                            st.write("Random Forest — severity scored")
                            status.update(label="Assessment complete", state="complete")
                            st.session_state.analysis_data = data

            data = st.session_state.analysis_data

            if data is None:
                st.markdown(
                    '<div class="status-line"><span class="pulse-dot idle"></span>Waiting for an image to analyze</div>',
                    unsafe_allow_html=True,
                )
                return

            prediction = data.get("prediction", {})
            severity = prediction.get("severity", "Low")
            confidence = float(prediction.get("confidence", 0.0))
            style = SEVERITY_STYLE.get(severity, SEVERITY_STYLE["Low"])

            st.markdown(
                f'<span class="badge {style["css_class"]}">{style["icon"]} {severity.upper()} SEVERITY</span>',
                unsafe_allow_html=True,
            )
            st.write("")
            st.metric("Confidence", f"{confidence:.0%}")
            st.progress(min(max(confidence, 0.0), 1.0))

            st.markdown(
                '<div class="status-line"><span class="pulse-dot"></span>Gemini Vision connected</div>'
                '<div class="status-line"><span class="pulse-dot"></span>Random Forest model loaded</div>',
                unsafe_allow_html=True,
            )


# =====================================================================
# RESULTS — DETECTED FEATURES
# =====================================================================

def render_features(vision_result: dict[str, Any]) -> None:
    with st.container(key="feature_card"):
        st.markdown("#### 🧩 Detected features")
        for feature_key, icon in FEATURE_ICONS.items():
            feature_data = vision_result.get(feature_key, {})
            confidence = float(feature_data.get("confidence", 0.0))
            detected = bool(feature_data.get("detected", False))

            col_label, col_bar, col_value = st.columns([2, 3, 1], vertical_alignment="center")
            with col_label:
                st.write(f"{icon} **{feature_key.replace('_', ' ').title()}**")
            with col_bar:
                st.progress(min(max(confidence, 0.0), 1.0))
            with col_value:
                if detected:
                    st.success(f"{confidence:.0%}")
                else:
                    st.caption(f"{confidence:.0%}")


# =====================================================================
# RESULTS — AI SUMMARY + ACTIONS + DEVELOPER VIEW
# =====================================================================

def render_summary_and_actions(data: dict[str, Any]) -> None:
    vision_result = data.get("vision_result", {})
    summary = vision_result.get("summary", "No summary available.")

    with st.container(key="report_card"):
        st.markdown("#### 📝 AI assessment report")
        st.write(summary)

    col_download, col_reset = st.columns(2)
    with col_download:
        st.download_button(
            "⬇️ Download report",
            data=summary,
            file_name="SentinelAI_Report.txt",
            mime="text/plain",
            use_container_width=True,
            key="download_report_button",
        )
    with col_reset:
        if st.button("🔄 Analyze another image", use_container_width=True, key="reset_button"):
            st.session_state.analysis_data = None
            st.session_state.uploaded_name = None
            st.rerun()

    with st.expander("🛠️ Developer view — raw response", expanded=False):
        st.json(data)


# =====================================================================
# OTHER SIDEBAR PAGES (visual navigation targets)
# =====================================================================

def render_history_page() -> None:
    st.markdown("### 🕓 History")
    st.info("Past assessments will appear here once SentinelAI starts logging runs.")


def render_about_page() -> None:
    st.markdown("### ℹ️ About SentinelAI")
    st.write(
        "SentinelAI pairs Gemini Vision's scene understanding with a "
        "Random Forest severity model behind a FastAPI backend, so "
        "response teams can triage disaster imagery in seconds instead "
        "of minutes."
    )
    st.markdown("**Stack**")
    st.write("FastAPI · Gemini Vision · Random Forest · Streamlit")


def render_settings_page() -> None:
    st.markdown("### ⚙️ Settings")
    st.text_input("Backend endpoint", value=API_URL, disabled=True, key="settings_endpoint")
    st.caption("Endpoint configuration is managed server-side for this release.")


# =====================================================================
# DASHBOARD PAGE ORCHESTRATION
# =====================================================================

def render_dashboard_page() -> None:
    render_hero()
    uploaded = render_upload()

    # Reset stale results whenever a different file is uploaded.
    if uploaded is not None and st.session_state.uploaded_name != uploaded.name:
        st.session_state.uploaded_name = uploaded.name
        st.session_state.analysis_data = None

    if uploaded is None:
        st.info("Upload an image above, then click 🚀 Analyze scene to see results.")
        return

    render_preview_and_status(uploaded)

    data = st.session_state.analysis_data
    if not data:
        return

    if data.get("status") == "error":
        st.error(f"Vision analysis failed: {data.get('message', 'Unknown error')}")
        return

    st.divider()
    render_features(data.get("vision_result", {}))
    st.divider()
    render_summary_and_actions(data)


# =====================================================================
# ENTRY POINT
# =====================================================================

def main() -> None:
    init_session_state()
    inject_css()
    page = render_sidebar()

    if page == "Dashboard":
        render_dashboard_page()
    elif page == "History":
        render_history_page()
    elif page == "About":
        render_about_page()
    elif page == "Settings":
        render_settings_page()


if __name__ == "__main__":
    main()