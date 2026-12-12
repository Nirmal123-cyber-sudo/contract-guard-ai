import streamlit as st
from analyzer import analyze_contract, extract_text_from_pdf

st.set_page_config(page_title="ContractGuard AI | Enterprise Legal Copilot", page_icon="🛡️", layout="wide")

# Custom Enterprise Styling
st.markdown("""
<style>
    .metric-card {
        background-color: #1E293B;
        padding: 18px;
        border-radius: 12px;
        border-left: 5px solid #3B82F6;
        color: white;
    }
    .danger-card {
        background-color: #2B161B;
        padding: 16px;
        border-radius: 10px;
        border-left: 5px solid #EF4444;
        margin-bottom: 12px;
    }
    .safe-card {
        background-color: #132A22;
        padding: 16px;
        border-radius: 10px;
        border-left: 5px solid #10B981;
        margin-bottom: 12px;
    }
</style>
""", unsafe_allow_html=True)

# Header Banner
st.title("🛡️ ContractGuard AI — Autonomous Legal & Compliance Copilot")
st.markdown("**AI-powered contract intelligence** to detect hidden liability traps, protect IP, and auto-generate negotiation redlines.")

# Sidebar Configuration
with st.sidebar:
    st.header("⚙️ Engine Configuration")
    demo_mode = st.toggle("⚡ Instant Demo Mode (No API Key)", value=True)
    api_key = ""
    if not demo_mode:
        api_key = st.text_input("OpenAI API Key", type="password", placeholder="sk-...")

    user_role = st.selectbox(
        "Your Legal Role:",
        ["Freelancer / Agency", "Startup Founder / Client", "Enterprise Vendor", "Employee / Contractor"]
    )
    jurisdiction = st.selectbox(
        "Compliance Jurisdiction:",
        ["Indian Contract Act, 1872", "US Delaware Corporate Law", "EU GDPR & Commercial Law", "UK English Law"]
    )
    st.markdown("---")
    st.caption("🏆 GeeksforGeeks × OpenAI Build with Codex")

SAMPLE_CONTRACT = (
    "SERVICE AGREEMENT: The Contractor agrees that all intellectual property created before or during "
    "this engagement belongs exclusively to the Client. Payment shall be made within 120 days of project "
    "completion only if Client is satisfied. Contractor indemnifies Client for all third-party claims "
    "without any liability cap."
)

if "contract_text" not in st.session_state:
    st.session_state.contract_text = ""
if "audit_result" not in st.session_state:
    st.session_state.audit_result = None

# Input Section
with st.expander("📄 Step 1: Upload Contract PDF or Load Sample Agreement", expanded=True):
    c1, c2 = st.columns([1, 2])
    with c1:
        uploaded_pdf = st.file_uploader("Upload Contract (PDF)", type=["pdf"])
        if uploaded_pdf:
            try:
                st.session_state.contract_text = extract_text_from_pdf(uploaded_pdf)
                st.success("✅ PDF extracted successfully!")
            except ValueError as err:
                st.error(str(err))
        if st.button("🧪 Load High-Risk Sample Contract", use_container_width=True):
            st.session_state.contract_text = SAMPLE_CONTRACT

    with c2:
        text_input = st.text_area(
            "Contract Clauses to Audit:",
            value=st.session_state.contract_text,
            height=160,
            placeholder="Paste contract text here or click 'Load High-Risk Sample Contract'..."
        )

    if st.button("🚀 Run Deep AI Risk & Compliance Audit", type="primary", use_container_width=True):
        try:
            with st.spinner("Scanning clauses against legal benchmarks..."):
                st.session_state.audit_result = analyze_contract(
                    text_input, user_role, jurisdiction=jurisdiction, api_key=api_key, demo_mode=demo_mode
                )
        except Exception as err:
            st.error(str(err))

# Executive Dashboard Output
if st.session_state.audit_result:
    res = st.session_state.audit_result
    st.markdown("---")
    st.subheader("📊 Executive Risk Intelligence Dashboard")

    # Top KPI Metrics Row
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Overall Risk Score", f"{res['risk_score']} / 100", res["risk_level"], delta_color="inverse")
    m2.metric("Financial Exposure", res["financial_exposure"])
    m3.metric("IP Protection Status", res["ip_safety"])
    m4.metric("Red Flags Detected", f"{len(res['red_flags'])} Critical Issues")

    st.progress(res["risk_score"] / 100)
    st.info(res["summary"])

    # Interactive Tabs (Looks like a real B2B SaaS)
    tab1, tab2, tab3 = st.tabs(["🚩 Redline Comparison (Before vs After)", "🛡️ Missing Protections", "✉️ Auto-Negotiation Email"])

    with tab1:
        for item in res["red_flags"]:
            st.markdown(f"#### ⚠️ {item['clause']} (`{item['severity']} Risk`)")
            st.caption(f"**Why it's dangerous:** {item['issue']}")
            col_bad, col_good = st.columns(2)
            with col_bad:
                st.markdown(f"<div class='danger-card'><b>❌ Original Trap:</b><br>{item['original']}</div>", unsafe_allow_html=True)
            with col_good:
                st.markdown(f"<div class='safe-card'><b>✅ Safe Redline Rewrite:</b><br>{item['rewrite']}</div>", unsafe_allow_html=True)

    with tab2:
        st.markdown("### Recommended Clauses Missing From Your Contract")
        for mc in res["missing_clauses"]:
            st.warning(f"➕ **Add Clause:** {mc}")

    with tab3:
        st.markdown("### One-Click Counter-Offer Email to Send Client/Vendor")
        st.text_area("Copy and send this email:", value=res["negotiation_email"], height=200)