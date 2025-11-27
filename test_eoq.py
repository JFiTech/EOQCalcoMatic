"""EOQ Calculator Unit Tests

Provides Unit Test functionality to the eoq.py file.
"""
import pytest
from eoq import (eoq_basic,
                eoq_discounts,
                select_eoq_type_prompt,
                lead_time_prompt)

def test_eoq_basic_with_lead_time():
    """Test eoq_basic with lead time provided."""
    result = eoq_basic(D=1000, S=50, H=2, lt=5, d=10, periodo=365)
    assert result['eoq'] == pytest.approx(223.6068, rel=1e-4)
    assert result['N'] == pytest.approx(4.4721, rel=1e-4)
    assert result['T'] == pytest.approx(81.6165, rel=1e-4)
    assert result['rop'] == 50.0

def test_eoq_basic_without_lead_time():
    """Test eoq_basic without lead time."""
    result = eoq_basic(D=1000, S=50, H=2, lt=None, d=None, periodo=365)
    assert result['eoq'] == pytest.approx(223.6068, rel=1e-4)
    assert result['N'] == pytest.approx(4.4721, rel=1e-4)
    assert result['T'] == pytest.approx(81.6165, rel=1e-4)
    assert result['rop'] == "No aplica"

def test_eoq_discounts():
    """Test eoq_discounts (currently incomplete, so basic check)."""
    # Since the function is a pass, just ensure it doesn't raise errors
    try:
        eoq_discounts(D=1000, S=50, H=2)
    except Exception as e:
        pytest.fail(f"eoq_discounts raised an exception: {e}")

# For prompt functions, uses monkeypatch to simulate input and capsys to capture output
def test_select_eoq_type_prompt(monkeypatch, capsys):
    """Test select_eoq_type_prompt with valid input."""
    monkeypatch.setattr('builtins.input', lambda _: "1")
    result = select_eoq_type_prompt()
    assert result == "1"
    captured = capsys.readouterr()
    assert "EOQ Básico" in captured.out

def test_lead_time_prompt(monkeypatch, capsys):
    """Test lead_time_prompt with valid input."""
    monkeypatch.setattr('builtins.input', lambda _: "1")
    result = lead_time_prompt()
    assert result == "1"
    captured = capsys.readouterr()
    assert "Si" in captured.out

# Run tests with: pytest test_eoq.py
