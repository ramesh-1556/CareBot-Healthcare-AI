"""Rule-based baseline. A custom NER model will replace these rules."""
import re

DIAGNOSES = ["type 2 diabetes", "hypertension", "pneumonia", "anaemia",
             "influenza", "migraine", "gastroenteritis"]
NEGATIONS = r"\b(no|not|denies|without|ruled out)\b"
MEDICATION = re.compile(
    r"\b(?P<name>[A-Za-z]+)\s+(?P<dosage>\d+\s?(?:mg|mcg|g|ml))\b"
    r"(?:\s+(?P<frequency>once daily|twice daily|three times daily))?"
    r"(?:\s+for\s+(?P<duration>\d+\s+(?:days?|weeks?|months?)))?", re.I)


def extract(sentences):
    result = {"diagnosis": [], "medications": [], "follow_up": None}
    for s in sentences:
        low = s.lower()
        for d in DIAGNOSES:
            before = low.split(d)[0]
            if d in low and not re.search(NEGATIONS, before):
                if d not in result["diagnosis"]:
                    result["diagnosis"].append(d)
        result["medications"] += [m.groupdict() for m in MEDICATION.finditer(s)]
        if re.search(r"\b(follow[- ]?up|review|return)\b", low):
            result["follow_up"] = s
    return result
