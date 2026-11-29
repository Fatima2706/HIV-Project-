# HIV Risk Analytics
Academic demonstration only; fictional profiles, not clinical use.

## Deploy
Upload the contents of this folder to GitHub, including models/hiv_model.joblib and models/metadata.json. On Streamlit Community Cloud select your repository, main branch, app.py, Python 3.12. No training or dataset upload is needed. Reboot the existing app if necessary.

## Reproduce
Install requirements.txt and run `python train.py "HIV_dataset_505000_dirty (1).xlsx"`. The first 500,000 rows are assumed to be the original records, in original order; the appended 5,000 practice records are excluded. Do not use a reordered file. Gender is standardized, baseline viral load log-transformed, and imputation/encoding/scaling fitted in training folds. Class weights address imbalance. Two models are tuned using training CV F1; held-out metrics are in models/metadata.json. The supplied notebooks are retained as separate academic evidence; their results may differ from this deployment pipeline (including KNN and global IQR treatment). No raw patient data is included. Verify source/licence and instructor approval before public sharing. Scores are not calibrated clinical risks.
