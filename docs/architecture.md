# Model Architecture

```mermaid
flowchart LR
  A[Transcript text] --> B[Preprocess]
  B --> C[Custom NER]
  C --> D[Negation check]
  D --> E[Schema validation]
  D --> F[LLM summary]
  A --> F
  E --> G[JSON record]
  F --> G
```

| Stage | Baseline (now) | Planned |
|---|---|---|
| Preprocess | Regex sentence split | spaCy |
| Entity extraction | Keyword and pattern rules | Custom spaCy NER for diagnosis, medication, dosage, frequency, duration, follow-up |
| Negation | Cue words | medspaCy ConText |
| Summary | Template | LLM from Hugging Face (model to be chosen in experiments) |
| Validation | Python checks | Pydantic |

Rules: never add information that is not in the transcript; leave missing values as null; a clinician reviews every output.
