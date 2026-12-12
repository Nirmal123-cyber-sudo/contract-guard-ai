import streamlit as st
from analyzer import analyze_contract, extract_text_from_pdf

st.set_page_config(page_title="ContractGuard AI", page_icon="⚖️", layout="wide")

st.title("⚖️ ContractGuard AI — Startup Legal & Compliance Copilot")
st.caption("Detect hidden IP traps, unfair payment terms, and liability risks before you sign.")

with st.sidebar:
    st.header("⚙️ Settings")
    demo_mode = st.toggle("Instant Demo Mode (No API Key Needed)", value=True)
    api_key = ""
    if not demo_mode:
        api_key = st.text_input("OpenAI API Key", type="password", placeholder="sk-...")
    user_role = st.selectbox(
        "I am signing as a:",
        ["Freelancer / Agency", "Startup Founder / Client", "Employee / Contractor"]
    )
    st.markdown("---")
    st.markdown("**Built for GeeksforGeeks × OpenAI Build with Codex**")

SAMPLE_CONTRACT = (
    "SERVICE AGREEMENT: The Contractor agrees that all intellectual property created before or during "
    "this engagement belongs exclusively to the Client. Payment shall be made within 120 days of project "
    "completion only if Client is satisfied. Contractor indemnifies Client for all third-party claims "
    "without any liability cap."
)

if "contract_text" not in st.session_state:
    st.session_state.contract_text = ""

col1, col2 = st.columns([1, 1], gap="large")

with col1:
    st.subheader("1. Upload Contract or Load Sample")
    uploaded_pdf = st.file_uploader("Upload Contract (PDF)", type=["pdf"])
    if uploaded_pdf:
        try:
            st.session_state.contract_text = extract_text_from_pdf(uploaded_pdf)
            st.success("PDF text extracted successfully!")
        except ValueError as err:
            st.error(str(err))

    if st.button("Load Sample Risky Contract 🧪"):
        st.session_state.contract_text = SAMPLE_CONTRACT

    text_input = st.text_area(
        "Contract Clauses:",
        value=st.session_state.contract_text,
        height=270,
        placeholder="Paste contract clauses here or click 'Load Sample Risky Contract'..."
    )
    scan_btn = st.button("Audit Contract for Risks 🚀", type="primary", use_container_width=True)

with col2:
    st.subheader("2. AI Risk Audit & Redline Rewrites")
    if scan_btn:
        try:
            with st.spinner("Auditing clauses for legal & financial traps..."):
                report = analyze_contract(text_input, user_role, api_key=api_key, demo_mode=demo_mode)
                st.markdown(report)
                st.download_button(
                    label="Download Audit Report (.md) 📥",
                    data=report,
                    file_name="contract_risk_audit.md",
                    mime="text/markdown"
                )
                st.info("⚠️ Disclaimer: AI-generated risk analysis for informational purposes only, not formal legal advice.")
        except ValueError as err:
            st.warning(str(err))
        except Exception as err:
            st.error(f"Analysis failed: {err}")