import json
from openai import OpenAI
from pypdf import PdfReader

def extract_text_from_pdf(uploaded_file) -> str:
    """Extracts plain text from an uploaded PDF file."""
    reader = PdfReader(uploaded_file)
    text = "\n".join([page.extract_text() or "" for page in reader.pages])
    if not text.strip():
        raise ValueError("Could not extract readable text from the PDF.")
    return text

def get_demo_analysis(user_role: str, jurisdiction: str) -> dict:
    """Returns structured enterprise audit data in Demo Mode."""
    return {
        "risk_score": 86,
        "risk_level": "CRITICAL RISK",
        "financial_exposure": "Unlimited / Uncapped",
        "ip_safety": "High Danger (Pre-existing IP Loss)",
        "summary": f"Evaluated for **{user_role}** under **{jurisdiction}**. This contract transfers your prior intellectual property, delays payouts by 120 days, and exposes you to unlimited third-party liability.",
        "red_flags": [
            {
                "clause": "Intellectual Property Ownership",
                "severity": "High",
                "issue": "Claims ownership of IP created *before* this engagement.",
                "original": "All intellectual property created before or during this engagement belongs exclusively to Client.",
                "rewrite": "Client shall own only deliverables created and paid for under this Agreement. Contractor retains all pre-existing IP and tools."
            },
            {
                "clause": "Payment & Acceptance Terms",
                "severity": "High",
                "issue": "120-day delay with subjective 'satisfaction' loophole.",
                "original": "Payment shall be made within 120 days only if Client is satisfied.",
                "rewrite": "Invoices shall be paid within 15 days of milestone delivery. Approval shall not be unreasonably withheld beyond 5 business days."
            },
            {
                "clause": "Indemnification & Liability",
                "severity": "Medium",
                "issue": "No financial cap on indemnification claims.",
                "original": "Contractor indemnifies Client for all third-party claims without any liability cap.",
                "rewrite": "Contractor's total cumulative liability shall not exceed total fees paid in the preceding 3 months."
            }
        ],
        "missing_clauses": [
            "50% Kill-Fee / Mid-Project Cancellation Protection",
            "1.5% Monthly Late Payment Interest Clause",
            "Mutual Confidentiality (NDA) Obligation"
        ],
        "negotiation_email": f"Hi Team,\n\nThank you for sharing the agreement. We are excited to get started! After a quick compliance review under {jurisdiction}, we have proposed three standard industry adjustments to align IP ownership, Net-15 payment terms, and a mutual liability cap.\n\nPlease find the redlined clauses attached. Let us know if this works so we can sign today.\n\nBest regards,\n[{user_role}]"
    }

def analyze_contract(contract_text: str, user_role: str, jurisdiction: str = "Indian Contract Act, 1872", api_key: str = "", demo_mode: bool = False) -> dict:
    """Audits contract text and returns structured JSON intelligence."""
    if not contract_text or not contract_text.strip():
        raise ValueError("Contract text cannot be empty.")

    if demo_mode:
        return get_demo_analysis(user_role, jurisdiction)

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
    return json.loads(response.choices[0].message.content)