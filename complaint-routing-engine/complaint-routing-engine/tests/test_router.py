"""
test_router.py — Unit tests for the complaint routing engine.
Run: python -m pytest tests/ -v
"""
import sys
sys.path.insert(0, '../src')

from complaint_router import (
    preprocess_text,
    assess_priority,
    calculate_sla,
    route_to_team,
)


def test_preprocess_truncates():
    long_text = "a" * 600
    assert len(preprocess_text(long_text)) <= 512


def test_preprocess_cleans_special_chars():
    text = "Hello @#$% world!"
    result = preprocess_text(text)
    assert "@" not in result and "#" not in result


def test_priority_critical():
    assert assess_priority("My account was hacked!") == "Critical"


def test_priority_high():
    assert assess_priority("This is urgent, still down after 3 days") == "High"


def test_priority_medium():
    assert assess_priority("There is an issue with my bill") == "Medium"


def test_priority_low():
    assert assess_priority("I have a question about my plan") == "Low"


def test_sla_critical_security():
    sla = calculate_sla("Security", "Critical")
    assert sla <= 1  # 1 hr * 0.25 = 1 min → clamped to 1


def test_sla_high_network():
    sla = calculate_sla("Network", "High")
    assert sla == 2  # 4 * 0.5


def test_sla_medium_billing():
    sla = calculate_sla("Billing", "Medium")
    assert sla == 8  # 8 * 1.0


def test_route_critical_escalates():
    team = route_to_team("Security", "Critical")
    assert team == "CISO_Response"


def test_route_normal():
    team = route_to_team("Billing", "Medium")
    assert team == "Billing_Team"


def test_route_unknown_category():
    team = route_to_team("Unknown", "Low")
    assert team == "General_Support"


if __name__ == "__main__":
    tests = [
        test_preprocess_truncates,
        test_preprocess_cleans_special_chars,
        test_priority_critical,
        test_priority_high,
        test_priority_medium,
        test_priority_low,
        test_sla_critical_security,
        test_sla_high_network,
        test_sla_medium_billing,
        test_route_critical_escalates,
        test_route_normal,
        test_route_unknown_category,
    ]
    passed = 0
    for t in tests:
        try:
            t()
            print(f"  ✅ {t.__name__}")
            passed += 1
        except Exception as e:
            print(f"  ❌ {t.__name__}: {e}")
    print(f"\n{passed}/{len(tests)} tests passed")
