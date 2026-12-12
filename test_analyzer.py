import pytest
from analyzer import analyze_contract

def test_empty_contract_raises_error():
    with pytest.raises(ValueError):
        analyze_contract("   ", "Freelancer / Agency", demo_mode=True)

def test_missing_api_key_raises_error():
    with pytest.raises(ValueError):
        analyze_contract("Valid clause text.", "Startup Founder", api_key="", demo_mode=False)

def test_demo_mode_returns_structured_dict():
    result = analyze_contract("Sample risky clause.", "Freelancer / Agency", demo_mode=True)
    assert result["risk_score"] == 88
    assert len(result["red_flags"]) >= 3
    assert "negotiation_email" in results