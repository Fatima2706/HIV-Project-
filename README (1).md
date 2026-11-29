# HIV Risk Analytics — CDS 4003
Academic prototype for exploring recorded five-year mortality outcomes using baseline variables. Not a clinical tool. Use fictional profiles only.

## Setup and deployment
Use Python 3.11 or 3.12. Extract this archive, then run:
```
python -m pip install -r requirements.txt
python train.py "data/hiv_dataset 1.xlsx"
streamlit run app.py
```
Place the original unaugmented workbook in data/ first. Training exports models/hiv_model.joblib and models/metadata.json. Do not upload patient-level data publicly. Commit the model only after confirming data licence and privacy permission. Upload the extracted repository files (not the ZIP) to GitHub. In https://share.streamlit.io/ select Create app, your repository, branch main, and app.py. Choose Python 3.12. Test fictional input and evaluation pages. Add the actual live URL here and to the first page of the group report.

## Repository map
- app.py: Streamlit interface
- train.py: reproducible model training, grouped split, tuning, export
- notebooks/: cleaning practice and original modeling notebook (reference workflow; run from directory containing input files). The deployment training script supersedes the original modeling notebook for evaluation to avoid augmented-copy leakage and whole-dataset imputation leakage.
- models/: generated artifacts
- docs/: evidence checklist and dictionary
- data/: fictional example only; original data must be obtained separately

## Required team evidence (complete yourselves)
Team members, roles, GitHub usernames: pending. Dataset public URL, licence, search evidence, instructor approval for synthetic additions: pending. Results: see models/metadata.json after training. Live URL: pending. Each member must make genuine commits. Disclose ChatGPT code assistance and cite it in your report; write individual assessment independently.

## Methodology
Logistic regression models log odds; decision tree learns recursive splits. Both tuned using grouped three-fold CV, selected by F1, evaluated on held-out groups with accuracy, precision, recall, F1, ROC-AUC and confusion matrix. Original notebook additionally compares KNN on a smaller training subset. Deployment uses original records only; the dirty augmented file is for cleaning practice. Baseline viral load is log1p base 10 transformed; follow-up fields and ID excluded. The original source, timing, calibration and external validity are not established. Do not use for real decisions.
