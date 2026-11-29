# Data dictionary (deployment inputs)
| Field | Type | Meaning |
|---|---|---|
| Age | Numeric | Age in years |
| Urban_Residence | Binary | Urban residence indicator |
| Insurance_Status | Binary | Insurance indicator |
| Distance_To_Clinic_KM | Numeric | Distance in km |
| Diagnosis_Year | Integer | Recorded diagnosis year |
| Baseline_CD4_Count | Numeric | Baseline CD4 measurement |
| Baseline_Viral_Load | Numeric | Baseline viral load |
| Log10_Baseline_Viral_Load | Numeric | log10(1 + baseline viral load) |
| Country | Category | Recorded country |
| Income_Group | Category | Recorded income group |
| Gender | Category | Recorded gender |
| Education_Level | Category | Recorded education level |
| Mortality_5Yr_Outcome | Binary | Recorded five-year mortality outcome, target |
| Patient_ID | Identifier | Excluded from model |

Other workbook fields concern ART, follow-up measurements, comorbidities and hospitalization; excluded because timing relative to diagnosis is not verified. Confirm units and definitions against original source.
