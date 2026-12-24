# Evaluation Metrics

Measured on 30 synthetic test notes kept separate from development data. Targets are proposed, pending mentor approval.

| Metric | Definition | Target |
|---|---|---|
| Precision, recall, F1 | Per field: diagnosis, medication, follow-up (exact match, ignoring case) | F1 of 0.85 or higher |
| Schema validity | Outputs passing validation | 100% |
| Invented facts | Summaries containing anything not in the transcript (manual check) | 0 |
| Omissions | Summaries missing a diagnosis, medication or follow-up | 2 of 30 or fewer |
