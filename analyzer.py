from openai import OpenAI
from pypdf import PdfReader

def extract_text_from_pdf(uploaded_file) -> str:
    """Extracts plain text from an uploaded PDF file."""
    reader = PdfReader(uploaded_file)
    text = "\n".join([page.extract_text() or "" for page in reader.pages])
    if not text.strip():
        raise ValueError("Could not extract readable text from the PDF.")
    return text

def get_demo_analysis(user_role: str) -> str:
    """Returns a realistic instant audit report when running in Demo Mode."""
    return f"""
### 📊 Overall Risk Score: **86 / 100 (High Risk)**
*Analyzed from the perspective of: **{user_role}***  
This agreement contains severe intellectual property overreach, delayed payment terms, and uncapped financial liability. **Do not sign without revisions.**

---

### 🚩 Top Red Flags & Hidden Traps
1. **Pre-existing IP Grab:** The clause *"all intellectual property created before or during this engagement"* transfers your prior tools, code libraries, and templates to the client.
2. **120-Day Conditional Payment:** Payment is delayed by 4 months and tied to subjective *"only if Client is satisfied"* wording, which allows non-payment.
3. **Uncapped Indemnification:** You bear unlimited financial liability for third-party claims, exceeding the total contract value.

---

### ✅ Safe Clause Rewrites (Copy-Paste to Negotiate)
* **IP Clause Fix:** *"Client shall own only deliverables specifically created and paid for under this Agreement. Contractor retains all pre-existing IP and reusable tools."*
* **Payment Clause Fix:** *"Invoices shall be paid within 15 days of milestone delivery. Approval shall not be unreasonably withheld beyond 5 business days."*
* **Liability Cap Fix:** *"Contractor's total cumulative liability under this Agreement shall not exceed the total fees paid by Client in the preceding 3 months."*

---

### 🛡️ Missing Protections to Add
* **Kill Fee / Termination Clause:** Require 50% payment if the client cancels mid-project.
* **Late Payment Interest:** Add a 1.5% monthly late fee on overdue invoices.
"""

def analyze_contract(contract_text: str, user_role: str, api_key: str = "", demo_mode: bool = False) -> str:
    """Audits contract text for legal/financial traps using OpenAI or Demo Mode."""
    if not contract_text or not contract_text.strip():
        raise ValueError("Contract text cannot be empty.")

    if demo_mode:
        return get_demo_analysis(user_role)

    if not api_key or not api_key.strip():
        raise ValueError("OpenAI API key is required when Demo Mode is off.")

    client = OpenAI(api_key=api_key)
    prompt = f"""
    You are an expert startup legal & compliance analyst. Audit this contract from the perspective of a **{user_role}**.
    
    Contract Text:
    {contract_text[:12000]}
    
    Provide a structured executive report in Markdown:
    1. **Overall Risk Score (0-100)** & 2-line summary.
    2. **Top Red Flags & Hidden Traps:** Bullet points explaining financial, IP, or legal risks.
    3. **Safe Clause Rewrites (Redlines):** Exact safer wording the user can copy-paste to negotiate.
    4. **Missing Protections:** Important clauses missing from this agreement.
    """
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2
    )
    return response.choices[0].message.content