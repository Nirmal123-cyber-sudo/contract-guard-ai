import pytest
from analyzer import analyze_contract

def test_empty_contract_raises_error():
    with pytest.raises(ValueError):
        analyze_contract("   ", "Freelancer / Agency", demo_mode=True)

def test_missing_api_key_raises_error():
    with pytest.raises(ValueError):
        analyze_contract("Sample valid contract clause.", "Startup Founder / Client", api_key="", demo_mode=False)

def test_demo_mode_returns_risk_report():
    result = analyze_contract("Sample risky clause.", "Freelancer / Agency", demo_mode=True)
    assert "Overall Risk Score" in result
    assert "Safe Clause Rewrites" in result