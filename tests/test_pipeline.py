from src.pipeline import run


def test_extracts_and_respects_negation():
    r = run("Diagnosis is influenza. No evidence of pneumonia. "
            "Take paracetamol 500 mg twice daily for 3 days. Follow up in a week.")
    assert r["diagnosis"] == ["influenza"]
    assert r["medications"][0]["name"] == "paracetamol"
    assert r["follow_up"] == "Follow up in a week."
