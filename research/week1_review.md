# Week 1: Research Review

## 1. Van Veen et al., "Adapted large language models can outperform medical experts in clinical text summarization", Nature Medicine, 2024
https://doi.org/10.1038/s41591-024-02855-5
- **What:** Adapted eight LLMs to four clinical summarisation tasks, including doctor-patient dialogue; 10 physicians compared summaries with expert ones.
- **Finding:** In most cases the best adapted model was rated equal or better. Errors and fabricated details still occur.
- **For CareBot:** Adapt the prompt or model to the task and check every summary for invented facts.

## 2. medspaCy (repository; Eyre et al., 2021)
https://github.com/medspacy/medspacy
- **What:** Clinical NLP library built on spaCy, with rule-based matching, section detection and ConText.
- **Finding:** ConText marks negation and uncertainty.
- **For CareBot:** Use it so "no evidence of pneumonia" is not extracted as a diagnosis.

## 3. ACI-Bench (repository; Yim et al., Scientific Data, 2023)
https://github.com/wyim/aci-bench
- **What:** Role-played doctor-patient conversations paired with clinical notes (CC BY 4.0).
- **For CareBot:** A source of realistic, non-real-patient text for development. It does not replace our 30 labelled test notes.
