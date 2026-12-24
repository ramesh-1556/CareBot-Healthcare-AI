**CareBot Healthcare AI: Data Pack Inventory**

Files provided: three data files. The project brief also lists the tools
in section 4.

**1. aiml_healthcare_symptoms.csv**

**Contents:** 800 rows and 17 columns: patient ID, age, gender, seven
symptom flags, BMI, blood pressure, SpO2, glucose, HbA1c and diagnosis
(8 classes, 100 rows each).

**Quality problems:**

- No clinical text, medication or follow-up fields.

- HbA1c never exceeds 5.5 and blood pressure never exceeds 130/84,
  despite diabetes and hypertension classes.

- No haemoglobin column, although anaemia is a class.

**Supports:** Diagnosis extraction only, if rows are turned into
synthetic notes. Not reliable for clinical conclusions.

**2. aiml_healthcare_test_cases.txt**

**Contents:** 10 input and expected-output cases covering triage,
screening, model evaluation, explainability and data splitting.

**Quality problems:**

- 10 cases, not the 30 test notes required.

- Shared across several healthcare projects, and none is a doctor
  transcript.

- No expected medication, follow-up or summary.

- Some values (HbA1c 7.2, BP 158/98) are outside the CSV's range.

**Supports:** Partly diagnosis extraction and structured output.

**3. aiml_labelled_samples.json**

**Contents:** 56 home-service requests (AC repair, plumbing, painting
and others), each with a label and confidence score.

**Quality problems:**

- Wrong domain: no medical content.

- Only 53 unique texts.

**Supports:** None of the deliverables.

**4. Tools listed in the brief**

- Python 3.11 and VS Code: writing the pipeline.

- Google Colab and Kaggle (optional): notebooks and GPU training.

- HuggingFace: pre-trained models.

- pip packages (pandas, numpy, matplotlib, seaborn, scikit-learn,
  fastapi, uvicorn, mlflow, jupyter, xgboost, shap): data work,
  evaluation and API.

- Git and GitHub: version control and submission.

- Gap: the brief's install command leaves out spaCy and transformers.

**Deliverable coverage**

| **Deliverable**                                                 | **Data pack support**                  | **What is needed**              |
|-----------------------------------------------------------------|----------------------------------------|---------------------------------|
| Extract diagnosis, medications and follow-up from 30 test notes | Diagnosis only, partial                | 30 notes with correct answers   |
| Structured JSON output                                          | Partial                                | A target JSON schema            |
| Summary paragraph                                               | None                                   | Reference summaries             |
| No real patient data                                            | CSV has no names and appears synthetic | Confirmation of the data source |
| GitHub submission                                               | No data file needed                    | A repository                    |
