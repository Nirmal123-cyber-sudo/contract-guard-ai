```python
import pandas as pd
import streamlit as st
from analyzer import SAMPLE_CONTRACTS, analyze_contract, extract_text_from_pdf

st.set_page_config(page_title="ContractGuard AI | Autonomous Legal Intelligence", page_icon="🛡️", layout="wide")

# Premium Dark Fintech/SaaS CSS
st.markdown("""
<style>
    .hero-box {
        background: linear-gradient(135deg, #1E293B 0%, #0F172A 100%);
        border: 1px solid #334155;
        padding: 24px 28px;
        border-radius: 16px;
        margin-bottom: 20px;
    }
    .badge {
        background-color: #1D4ED8;
        color: #DBEAFE;
        padding: 4px 12px;
        border-radius: 999px;
        font-size: 12px;
        font-weight: 600;
        letter-spacing: 0.5px;
    }
    .danger-card {
        background-color: rgba(239, 68, 68, 0.12);
        border: 1px solid rgba(239, 68, 68, 0.4);
        border-left: 5px solid #EF4444;
        padding: 16px;
        border-radius: 10px;
        color: #FEE2E2;
    }
    .safe-card {
        background-color: rgba(16, 185, 129, 0.12);
        border: 1px solid rgba(16, 185, 129, 0.4);
        border-left: 5px solid #10B981;
        padding: 16px;
        border-radius: 10px;
        color: #D1FAE5;
    }
</style>
""", unsafe_allow_html=True)

# Hero Banner
st.markdown("""
<div class="hero-box">
    <span class="badge">AUTONOMOUS LEGAL AI • CODEX POWERED</span>
    <h1 style="margin: 10px 0 4px 0; font-size: 32px;">🛡️ ContractGuard AI</h1>
    <p style="margin: 0; color: #94A3B8; font-size: 16px;">
        Enterprise-grade contract risk intelligence. Detect hidden IP grabs, liability traps, and generate instant legal redlines before you sign.
    </p>
</div>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.header("⚙️ Audit Engine")
    demo_mode = st.toggle("⚡ Instant Demo Mode (No Key)", value=True)
    api_key = ""
    if not demo_mode:
        api_key = st.text_input("OpenAI API Key", type="password", placeholder="sk-...")

    user_role = st.selectbox(
        "Signing Perspective:",
        ["Freelancer / Agency", "Startup Founder / Client", "Enterprise SaaS Vendor", "Employee / Contractor"]
    )
    jurisdiction = st.selectbox(
        "Governing Law:",
        ["Indian Contract Act, 1872", "US Delaware Corporate Law", "EU GDPR & Commercial Law", "UK English Law"]
    )
    st.markdown("---")
    st.markdown("### 🧪 Quick Test Presets")
    selected_preset = st.selectbox("Choose Real-World Contract:", list(SAMPLE_CONTRACTS.keys()))
    if st.button("Load Selected Contract 📥", use_container_width=True):
        st.session_state.contract_text = SAMPLE_CONTRACTS[selected_preset]

    st.markdown("---")
    st.caption("Built for GeeksforGeeks × OpenAI Build with Codex")

if "contract_text" not in st.session_state:
    st.session_state.contract_text = SAMPLE_CONTRACTS["🚨 Freelance Dev / Agency IP Trap"]
if "audit_result" not in st.session_state:
    st.session_state.audit_result = None

# Contract Workspace
col_left, col_right = st.columns([1.1, 1], gap="large")

with col_left:
    st.subheader("📄 Contract Document Workspace")
    uploaded_pdf = st.file_uploader("Drop PDF Contract Here (or edit sample below)", type=["pdf"])
    if uploaded_pdf:
        try:
            st.session_state.contract_text = extract_text_from_pdf(uploaded_pdf)
            st.success("✅ PDF parsed successfully!")
        except ValueError as err:
            st.error(str(err))

    text_input = st.text_area(
        "Active Contract Clauses:",
        value=st.session_state.contract_text,
        height=210
    )
    run_btn = st.button("🚀 Run Autonomous Risk & Redline Audit", type="primary", use_container_width=True)

with col_right:
    st.subheader("📊 Risk Breakdown & Live Telemetry")
    if run_btn:
        try:
            with st.spinner("Running multi-clause legal compliance simulation..."):
                st.session_state.audit_result = analyze_contract(
                    text_input, user_role, jurisdiction=jurisdiction, api_key=api_key, demo_mode=demo_mode
                )
        except Exception as err:
            st.error(str(err))

    if st.session_state.audit_result:
        res = st.session_state.audit_result
        c1, c2 = st.columns(2)
        c1.metric("Overall Risk Score", f"{res['risk_score']} / 100", res["risk_level"], delta_color="inverse")
        c2.metric("Compliance Health", f"{res['compliance_score']}%", "Needs Redlining", delta_color="inverse")

        df_scores = pd.DataFrame({
            "Risk Category": list(res["category_scores"].keys()),
            "Risk Severity (%)": list(res["category_scores"].values())
        }).set_index("Risk Category")
        st.bar_chart(df_scores, height=180, color="#EF4444")
    else:
        st.info("👈 Click **'Run Autonomous Risk & Redline Audit'** to generate live risk telemetry, redlines, and negotiation email.")

# Full-Width Detailed Intelligence Tabs
if st.session_state.audit_result:
    res = st.session_state.audit_result
    st.markdown("---")
    st.error(f"**Executive Verdict:** {res['summary']}")

    tab1, tab2, tab3, tab4 = st.tabs([
        "🚩 Redline Diff (Trap vs Safe Fix)",
        "🛡️ Missing Clauses",
        "✉️ One-Click Negotiation Email",
        "📥 Export Safe Contract"
    ])

    with tab1:
        for item in res["red_flags"]:
            st.markdown(f"#### ⚠️ {item['clause']} — `{item['severity']} Severity`")
            st.caption(f"**Legal Impact:** {item['issue']}")
            b1, b2 = st.columns(2)
            with b1:
                st.markdown(f"<div class='danger-card'><b>❌ Original Risky Clause:</b><br>{item['original']}</div>", unsafe_allow_html=True)
            with b2:
                st.markdown(f"<div class='safe-card'><b>✅ AI-Recommended Safe Redline:</b><br>{item['rewrite']}</div>", unsafe_allow_html=True)

    with tab2:
        for mc in res["missing_clauses"]:
            st.warning(f"➕ **Recommended Addition:** {mc}")

    with tab3:
        st.text_area("Ready-to-Send Counter-Offer Email:", value=res["negotiation_email"], height=190)

    with tab4:
        safe_doc = "REVISED SAFE AGREEMENT (GENERATED BY CONTRACTGUARD AI)\n\n" + "\n\n".join(
            [f"[{f['clause']}]\n{f['rewrite']}" for f in res["red_flags"]]
        )
        st.code(safe_doc, language="text")
        st.download_button(
            "Download Revised Safe Clauses (.txt) 📥",
            data=safe_doc,
            file_name="ContractGuard_Safe_Redlines.txt"
        )