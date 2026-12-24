"""Template placeholder until an LLM is chosen."""


def summarise(record):
    dx = ", ".join(record["diagnosis"]) or "not stated"
    meds = ", ".join(f"{m['name']} {m['dosage']}" for m in record["medications"]) or "none stated"
    follow = record["follow_up"] or "Follow-up not stated."
    return f"Diagnosis: {dx}. Medication: {meds}. {follow}"
