import json
from openai import OpenAI
from pypdf import PdfReader

SAMPLE_CONTRACTS = {
    "🚨 Freelance Dev / Agency IP Trap": (
        "SERVICE AGREEMENT: The Contractor agrees that all intellectual property created before or during "
        "this engagement belongs exclusively to the Client. Payment shall be made within 120 days of project "
        "completion only if Client is satisfied. Contractor indemnifies Client for all third-party claims "
        "without any liability cap. Contractor cannot work with any tech company globally for 5 years."
    ),
    "💼 Startup SaaS Enterprise Vendor Deal": (
        "MSA AGREEMENT: Vendor guarantees 99.999% uptime with 50% monthly fee penalty for any 5-minute downtime. "
        "Client may terminate for convenience at any time with immediate full refund of annual fees. "
        "Vendor grants Client perpetual royalty-free license to Vendor's core proprietary algorithms."
    ),
    "👨‍💻 Senior Engineer Employment Offer": (
        "EMPLOYMENT CONTRACT: Employee assigns all inventions conceived even during personal weekends on personal "
        "laptops to Company. Company may relocate Employee internationally with 48 hours notice. Non-compete "
        "applies across all software industries worldwide for 36 months post-termination."
    )
}

def extract_text_from_pdf(uploaded_file) -> str:
    """Extracts plain text from an uploaded PDF file."""
    reader = PdfReader(uploaded_file)
    text = "\n".join([page.extract_text() or "" for page in reader.pages])
    if not text.strip():
        raise ValueError("Could not extract readable text from the PDF.")
    return text

def get_demo_analysis(contract_text: str, user_role: str, jurisdiction: str) -> dict:
    """Returns rich, dynamic structured audit data based on contract content."""
    is_saas = "MSA AGREEMENT" in contract_text
    is_emp = "EMPLOYMENT CONTRACT" in contract_text

    if is_saas:
        return {
            "risk_score": 82,
            "risk_level": "HIGH RISK",
            "financial_exposure": "100% Annual Fee Clawback",
            "ip_safety": "Critical (Core Algorithm Leak)",
            "compliance_score": 34,
            "category_scores": {"IP Ownership": 90, "Payment & Refunds": 85, "Liability Cap": 75, "Termination": 80},
            "summary": f"Audited for **{user_role}** under **{jurisdiction}**. Severe SLA penalties combined with 'termination for convenience' refund triggers create extreme revenue clawback risk.",
            "red_flags": [
                {
                    "clause": "Perpetual Core Algorithm License",
                    "severity": "Critical",
                    "issue": "Hands over your underlying SaaS engine instead of just service access.",
                    "original": "Vendor grants Client perpetual royalty-free license to Vendor's core proprietary algorithms.",
                    "rewrite": "Vendor grants Client a non-exclusive, non-transferable license to access the SaaS platform solely during the active Subscription Term."
                },
                {
                    "clause": "Termination for Convenience + Full Refund",
                    "severity": "High",
                    "issue": "Client can cancel on Day 360 and demand 100% of annual fees back.",
                    "original": "Client may terminate for convenience at any time with immediate full refund of annual fees.",
                    "rewrite": "Either party may terminate for material breach with 30 days written notice. Prepaid annual fees are non-refundable except for uncured Vendor breach."
                },
                {
                    "clause": "Unrealistic 99.999% SLA Penalty",
                    "severity": "High",
                    "issue": "5 minutes of downtime triggers a 50% monthly invoice wipeout.",
                    "original": "Vendor guarantees 99.999% uptime with 50% monthly fee penalty for any 5-minute downtime.",
                    "rewrite": "Vendor targets 99.9% monthly uptime. SLA service credits shall be capped at 10% of the affected monthly fee."
                }
            ],
            "missing_clauses": [
                "Data Processing Addendum (DPA) & Privacy Indemnity",
                "Force Majeure & Cloud Provider Outage Exclusion",
                "Auto-Renewal Notice Window (30 Days)"
            ],
            "negotiation_email": f"Hi Team,\n\nThank you for sending over the MSA. Our legal & compliance review under {jurisdiction} flagged three standard commercial items around SaaS license scope, SLA credit caps, and annual fee refundability.\n\nWe have inserted balanced enterprise redlines so we can onboard your team immediately.\n\nBest,\n[{user_role}]"
        }

    if is_emp:
        return {
            "risk_score": 79,
            "risk_level": "HIGH RISK",
            "financial_exposure": "3-Year Career Freeze",
            "ip_safety": "Danger (Side-Projects Claimed)",
            "compliance_score": 28,
            "category_scores": {"IP Ownership": 88, "Non-Compete": 92, "Mobility": 65, "Termination": 70},
            "summary": f"Audited for **{user_role}** under **{jurisdiction}**. Overbroad IP assignment captures personal weekend projects, and the 36-month global non-compete is unenforceable under Section 27 of the Indian Contract Act.",
            "red_flags": [
                {
                    "clause": "Weekend & Personal Laptop IP Grab",
                    "severity": "Critical",
                    "issue": "Claims ownership of open-source or personal apps built off-hours.",
                    "original": "Employee assigns all inventions conceived even during personal weekends on personal laptops to Company.",
                    "rewrite": "Employee assigns only inventions created during working hours or using Company resources directly related to Company's business."
                },
                {
                    "clause": "36-Month Global Non-Compete",
                    "severity": "High",
                    "issue": "Bars you from working in the entire tech sector for 3 years.",
                    "original": "Non-compete applies across all software industries worldwide for 36 months post-termination.",
                    "rewrite": "Post-termination restrictions are limited strictly to non-solicitation of Company clients and employees for 6 months."
                }
            ],
            "missing_clauses": [
                "Severance Pay & Garden Leave Compensation",
                "ESOP Vesting Acceleration on Acquisition",
                "Relocation Expense Reimbursement Guarantee"
            ],
            "negotiation_email": f"Hi HR / Legal Team,\n\nI'm thrilled about the offer! Before signing, could we align the IP assignment clause to exclude personal off-duty projects and narrow the post-termination restriction to standard non-solicitation per {jurisdiction}?\n\nExcited to join,\n[{user_role}]"
        }

    # Default Freelance / Agency IP Trap
    return {
        "risk_score": 88,
        "risk_level": "CRITICAL RISK",
        "financial_exposure": "Unlimited / Uncapped",
        "ip_safety": "Severe (Pre-existing IP Loss)",
        "compliance_score": 22,
        "category_scores": {"IP Ownership": 95, "Payment Terms": 85, "Liability Cap": 90, "Non-Compete": 82},
        "summary": f"Audited for **{user_role}** under **{jurisdiction}**. Transfers your pre-existing code/IP, delays payout by 120 days with subjective approval loopholes, and imposes uncapped liability.",
        "red_flags": [
            {
                "clause": "Pre-Existing Intellectual Property Grab",
                "severity": "Critical",
                "issue": "Transfers ownership of tools & code you built *before* this project.",
                "original": "All intellectual property created before or during this engagement belongs exclusively to Client.",
                "rewrite": "Client shall own only deliverables specifically created and paid for under this Agreement. Contractor retains all pre-existing IP and reusable libraries."
            },
            {
                "clause": "120-Day Subjective Payment Trap",
                "severity": "High",
                "issue": "4-month payment delay tied to subjective 'satisfaction' wording.",
                "original": "Payment shall be made within 120 days of project completion only if Client is satisfied.",
                "rewrite": "Invoices shall be paid within 15 days of milestone delivery. Acceptance shall not be unreasonably withheld beyond 5 business days."
            },
            {
                "clause": "Uncapped Third-Party Indemnification",
                "severity": "High",
                "issue": "Exposes your personal/company assets to unlimited lawsuits.",
                "original": "Contractor indemnifies Client for all third-party claims without any liability cap.",
                "rewrite": "Contractor's total cumulative liability shall not exceed total fees actually paid by Client in the preceding 3 months."
            }
        ],
        "missing_clauses": [
            "50% Kill-Fee Protection on Mid-Project Cancellation",
            "1.5% Monthly Late Payment Interest Penalty",
            "Mutual Confidentiality (NDA) Obligation"
        ],
        "negotiation_email": f"Hi Team,\n\nThank you for sharing the agreement. We are ready to kick off! After reviewing under {jurisdiction}, we proposed standard redlines for pre-existing IP retention, Net-15 milestone payouts, and a mutual liability cap.\n\nPlease review the attached redlines so we can execute today.\n\nBest regards,\n[{user_role}]"
    }

def analyze_contract(contract_text: str, user_role: str, jurisdiction: str = "Indian Contract Act, 1872", api_key: str = "", demo_mode: bool = False) -> dict:
    """Audits contract text and returns structured JSON intelligence."""
def analyze_contract(contract_text: str, user_role: str, jurisdiction: str = "Indian Contract Act, 1872", api_key: str = "", demo_mode: bool = False) -> dict:
    """Audits contract text and returns structured JSON intelligence."""
    if not contract_text or not contract_text.strip():
        raise ValueError("Contract text cannot be empty.")

    if demo_mode:
        return get_demo_analysis(contract_text, user_role, jurisdiction)

    if not api_key or not api_key.strip():
        raise ValueError("OpenAI API key is required when Demo Mode is off.")

    client = OpenAI(api_key=api_key)
    prompt = f"""
    You are an elite corporate lawyer. Audit this contract for a **{user_role}** under **{jurisdiction}**.
    Return ONLY valid JSON with exact keys:
    - "risk_score" (int 0-100)
    - "risk_level" (string: LOW RISK / MODERATE RISK / CRITICAL RISK)
    - "financial_exposure" (short string)
    - "ip_safety" (short string)
    - "compliance_score" (int 0-100)
    - "category_scores" (dict with 4 keys like "IP Ownership", "Payment Terms", "Liability Cap", "Termination" and int values 0-100)
    - "summary" (2-sentence executive summary)
    - "red_flags" (list of objects with keys: "clause", "severity", "issue", "original", "rewrite")
    - "missing_clauses" (list of 3 strings)
    - "negotiation_email" (ready-to-send polite email string)

    Contract:
    {contract_text[:12000]}
    """
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        response_format={"type": "json_object"},
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2
    )
    return json.loads(response.choices[0].message.content)ss