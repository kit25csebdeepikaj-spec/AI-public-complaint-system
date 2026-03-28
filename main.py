import streamlit as st
import pandas as pd
from database import init_db, delete_complaint
from processor import process_complaint, get_all_complaints
import os

st.set_page_config(
    page_title="CitizenAI — Complaint Management System",
    page_icon="🏛️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown("""
<style>
    /* ─── Global ─────────────────────────────────────────── */
    html, body, [class*="css"] {
        background-color: #0d1117;
        color: #c9d1d9;
        font-family: 'Segoe UI', sans-serif;
    }
    .stApp {
        background-color: #0d1117;
    }

    /* ─── Cards ─────────────────────────────────────────── */
    .card {
        background-color: #161b22;
        border: 1px solid #30363d;
        border-radius: 12px;
        padding: 20px 24px;
        margin-bottom: 16px;
    }
    .card h3 { color: #58a6ff; margin-top: 0; }

    /* ─── Metric boxes ─────────────────────────────────────── */
    [data-testid="stMetric"] {
        background-color: #161b22;
        border: 1px solid #30363d;
        border-radius: 10px;
        padding: 14px 18px;
    }
    [data-testid="stMetricLabel"] { color: #8b949e !important; font-size: 13px; }
    [data-testid="stMetricValue"] { color: #58a6ff !important; font-size: 26px; font-weight: 700; }

    /* ─── Inputs ─────────────────────────────────────────── */
    input, textarea, .stTextInput input, .stTextArea textarea {
        background-color: #21262d !important;
        color: #c9d1d9 !important;
        border: 1px solid #30363d !important;
        border-radius: 8px !important;
    }
    .stSelectbox > div > div {
        background-color: #21262d !important;
        color: #c9d1d9 !important;
        border: 1px solid #30363d !important;
    }

    /* ─── Buttons ─────────────────────────────────────────── */
    .stButton > button {
        background-color: #238636 !important;
        color: #ffffff !important;
        border: none !important;
        border-radius: 8px !important;
        font-weight: 600 !important;
        padding: 10px 22px !important;
        transition: background 0.2s;
    }
    .stButton > button:hover {
        background-color: #2ea043 !important;
    }

    /* ─── Dataframe ─────────────────────────────────────────── */
    [data-testid="stDataFrame"] {
        border: 1px solid #30363d;
        border-radius: 10px;
        overflow: hidden;
    }

    /* ─── Status badges ─────────────────────────────────────── */
    .badge-pending  { background:#b45309; color:#fff; padding:3px 10px; border-radius:20px; font-size:12px; font-weight:600; }
    .badge-resolved { background:#166534; color:#fff; padding:3px 10px; border-radius:20px; font-size:12px; font-weight:600; }
    .badge-routed   { background:#1e40af; color:#fff; padding:3px 10px; border-radius:20px; font-size:12px; font-weight:600; }

    /* ─── Section headers ─────────────────────────────────────── */
    .section-header {
        font-size: 22px;
        font-weight: 700;
        color: #58a6ff;
        border-left: 4px solid #238636;
        padding-left: 12px;
        margin-bottom: 16px;
    }

    /* ─── App header ─────────────────────────────────────────── */
    .app-header {
        display: flex;
        align-items: center;
        gap: 14px;
        padding: 16px 0 8px 0;
        border-bottom: 1px solid #30363d;
        margin-bottom: 20px;
    }
    .app-header-title {
        font-size: 26px;
        font-weight: 700;
        color: #58a6ff;
    }
    .app-header-sub {
        font-size: 13px;
        color: #8b949e;
    }

    /* ─── Receipt box ─────────────────────────────────────────── */
    .receipt-box {
        background-color: #161b22;
        border: 1px solid #238636;
        border-radius: 10px;
        padding: 20px;
        font-family: 'Courier New', monospace;
        font-size: 13px;
        color: #c9d1d9;
        white-space: pre-wrap;
    }

    /* ─── Urgency color ─────────────────────────────────────────── */
    .urgency-high { color: #f85149; font-weight: 700; }
    .urgency-med  { color: #e3b341; font-weight: 700; }
    .urgency-low  { color: #56d364; font-weight: 700; }

    /* ─── Hide Streamlit defaults ─────────────────────────────── */
    #MainMenu, footer, header { visibility: hidden; }
    [data-testid="collapsedControl"] { display: none !important; }
    section[data-testid="stSidebar"] { display: none !important; }
    .stDeployButton { display: none; }
    .block-container { padding-top: 1.2rem; }
</style>
""", unsafe_allow_html=True)

init_db()


def check_api_key():
    key = os.environ.get("OPENAI_API_KEY", "")
    if not key:
        st.error("⚠️ **OpenAI API key not set.** Please add your `OPENAI_API_KEY` to Replit Secrets and restart the app.")
        st.stop()


def submit_page():
    st.markdown('<div class="section-header">Submit a Complaint</div>', unsafe_allow_html=True)

    with st.form("complaint_form", clear_on_submit=False):
        col1, col2 = st.columns([1, 1])

        with col1:
            user_name = st.text_input("Your Name *", placeholder="e.g. Jane Doe")
            text_complaint = st.text_area(
                "Describe your complaint",
                placeholder="Describe the issue in detail… (optional if uploading audio/image)",
                height=140
            )

        with col2:
            audio_file = st.file_uploader(
                "Upload Voice Complaint (optional)",
                type=["mp3", "wav", "m4a", "ogg", "webm"],
                help="Record or upload an audio description of your complaint."
            )
            image_file = st.file_uploader(
                "Upload Evidence Image (optional)",
                type=["jpg", "jpeg", "png", "webp"],
                help="A photo related to your complaint (pothole, damaged property, etc.)."
            )

        submitted = st.form_submit_button("🚀 Submit Complaint", use_container_width=True)

    if submitted:
        if not user_name.strip():
            st.error("Please enter your name before submitting.")
            return

        if not text_complaint.strip() and audio_file is None and image_file is None:
            st.error("Please provide at least one of: text, audio, or image.")
            return

        check_api_key()

        with st.spinner("🤖 AI is processing your complaint… This may take a few seconds."):
            audio_bytes = audio_file.read() if audio_file else None
            audio_name = audio_file.name if audio_file else "audio.wav"
            image_bytes = image_file.read() if image_file else None

            try:
                result = process_complaint(
                    user=user_name.strip(),
                    text=text_complaint.strip(),
                    audio_bytes=audio_bytes,
                    audio_filename=audio_name,
                    image_bytes=image_bytes,
                )
            except Exception as e:
                st.error(f"❌ Processing error: {e}")
                return

        st.success(f"✅ Complaint submitted successfully! Reference: **COMP-{result['id']:05d}**")

        c1, c2, c3, c4 = st.columns(4)
        with c1:
            st.metric("Category", result["category"])
        with c2:
            st.metric("Priority Score", f"{result['urgency_score']}/10")
        with c3:
            st.metric("Status", result["status"])
        with c4:
            st.metric("Sentiment", result["sentiment"])

        if result["transcribed_audio"] or result["image_analysis"]:
            with st.expander("🔍 AI Processing Details", expanded=True):
                if result["transcribed_audio"]:
                    st.markdown("**🎙️ Audio Transcription:**")
                    st.info(result["transcribed_audio"])
                if result["image_analysis"]:
                    st.markdown("**🖼️ Image Analysis:**")
                    st.info(result["image_analysis"])

        st.markdown("**📋 AI Resolution / Routing Note:**")
        st.info(f"🏢 **Routed to:** {result['department']}\n\n{result['resolution_note']}")

        st.markdown('<div class="section-header" style="margin-top:24px;">🧾 Resolution Receipt</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="receipt-box">{result["receipt"]}</div>', unsafe_allow_html=True)

        receipt_bytes = result["receipt"].encode("utf-8")
        st.download_button(
            label="⬇️ Download Receipt (.txt)",
            data=receipt_bytes,
            file_name=f"COMP-{result['id']:05d}_receipt.txt",
            mime="text/plain",
        )


@st.dialog("Confirm Deletion")
def confirm_delete_dialog(complaint_id: int, complaint_label: str):
    st.warning(f"Are you sure you want to permanently delete **{complaint_label}**?")
    st.markdown("This action **cannot be undone.**")
    col_yes, col_no = st.columns(2)
    with col_yes:
        if st.button("🗑️ Yes, Delete", use_container_width=True, type="primary"):
            success = delete_complaint(complaint_id)
            if success:
                st.session_state["delete_success"] = complaint_label
            st.rerun()
    with col_no:
        if st.button("Cancel", use_container_width=True):
            st.rerun()


def dashboard_page():
    st.markdown('<div class="section-header">Department Dashboard</div>', unsafe_allow_html=True)

    col_filter, col_refresh = st.columns([3, 1])
    with col_filter:
        status_filter = st.selectbox(
            "Filter by Status",
            ["All", "Pending", "Resolved", "Routed"],
            index=0
        )
    with col_refresh:
        st.markdown("<div style='height:28px'></div>", unsafe_allow_html=True)
        if st.button("🔄 Refresh", use_container_width=True):
            st.rerun()

    complaints = get_all_complaints(status_filter)

    if not complaints:
        st.markdown("""
        <div class="card" style="text-align:center; padding: 40px;">
            <div style="font-size:48px;">📭</div>
            <div style="color:#8b949e; margin-top:12px;">No complaints found for this filter.</div>
        </div>
        """, unsafe_allow_html=True)
        return

    total = len(complaints)
    pending = sum(1 for c in complaints if c["Status"] == "Pending")
    resolved = sum(1 for c in complaints if c["Status"] == "Resolved")
    routed = sum(1 for c in complaints if c["Status"] == "Routed")
    avg_urgency = round(sum(c["Urgency"] for c in complaints) / total, 1) if total else 0

    m1, m2, m3, m4, m5 = st.columns(5)
    m1.metric("Total", total)
    m2.metric("Pending", pending)
    m3.metric("Resolved", resolved)
    m4.metric("Routed", routed)
    m5.metric("Avg Priority", f"{avg_urgency}/10")

    st.markdown("---")

    df = pd.DataFrame(complaints)

    def style_status(val):
        colors = {"Pending": "#b45309", "Resolved": "#166534", "Routed": "#1e40af"}
        bg = colors.get(val, "#333")
        return f"background-color: {bg}; color: white; border-radius: 4px; padding: 2px 6px;"

    def style_urgency(val):
        if isinstance(val, (int, float)):
            if val >= 8:
                return "color: #f85149; font-weight: bold;"
            elif val >= 5:
                return "color: #e3b341; font-weight: bold;"
            else:
                return "color: #56d364; font-weight: bold;"
        return ""

    styled_df = df.style.applymap(style_status, subset=["Status"]).applymap(style_urgency, subset=["Urgency"])

    st.dataframe(styled_df, use_container_width=True, hide_index=True, height=420)

    with st.expander("📋 View Full Complaint Details", expanded=False):
        selected_id = st.selectbox("Select Complaint ID", [c["ID"] for c in complaints])
        selected = next((c for c in complaints if c["ID"] == selected_id), None)
        if selected:
            col_a, col_b = st.columns(2)
            with col_a:
                st.markdown(f"**ID:** {selected['ID']}")
                st.markdown(f"**User:** {selected['User']}")
                st.markdown(f"**Category:** {selected['Category']}")
                st.markdown(f"**Status:** {selected['Status']}")
            with col_b:
                st.markdown(f"**Urgency Score:** {selected['Urgency']}/10")
                st.markdown(f"**Sentiment:** {selected['Sentiment']}")
                st.markdown(f"**Department:** {selected['Department']}")
                st.markdown(f"**Timestamp:** {selected['Timestamp']}")
            st.markdown("**Complaint Summary:**")
            st.info(selected["Summary"] or "No text summary available.")
            st.markdown("**Resolution / Routing Note:**")
            st.info(selected["Resolution"] or "No resolution note.")

    st.markdown("---")
    st.markdown("#### 🗑️ Delete a Complaint")

    if st.session_state.get("delete_success"):
        st.success(f"✅ **{st.session_state['delete_success']}** was successfully deleted.")
        del st.session_state["delete_success"]

    complaint_ids = [c["ID"] for c in complaints]
    col_del_select, col_del_btn = st.columns([4, 1])
    with col_del_select:
        delete_target = st.selectbox(
            "Select complaint to delete",
            complaint_ids,
            key="delete_select",
            label_visibility="collapsed",
        )
    with col_del_btn:
        if st.button("🗑️ Delete", use_container_width=True, key="delete_btn"):
            raw_id = int(delete_target.replace("COMP-", ""))
            confirm_delete_dialog(raw_id, delete_target)


def main():
    st.markdown("""
    <div class="app-header">
        <div style="font-size:36px;">🏛️</div>
        <div>
            <div class="app-header-title">CitizenAI</div>
            <div class="app-header-sub">AI-Powered Complaint Management System &nbsp;·&nbsp; GPT-4o &nbsp;·&nbsp; Whisper</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    choice = st.segmented_control(
        "Select View",
        ["Submit Complaint", "Department Dashboard"],
        default="Submit Complaint",
    )

    st.markdown("---")

    if choice == "Submit Complaint":
        submit_page()
    elif choice == "Department Dashboard":
        dashboard_page()


if __name__ == "__main__":
    main()
