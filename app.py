from pathlib import Path
import json,joblib,pandas as pd,streamlit as st
from train import prepare
ROOT=Path(__file__).resolve().parent
st.set_page_config(page_title='HIV Risk Analytics')
st.title('HIV Risk Analytics')
st.caption('CDS 4003 | Five-year recorded mortality outcome | Academic demonstration')
st.warning('Use fictional profiles only. Not clinically validated; do not use for diagnosis, prognosis, treatment or allocation of care. No patient identifiers are requested.')
@st.cache_resource
def load():
    return joblib.load(ROOT/'models/hiv_model.joblib'),json.loads((ROOT/'models/metadata.json').read_text())
page=st.sidebar.radio('Explore',['Overview','Prediction lab','Model evaluation','Methodology'])
if page=='Overview':
    st.header('Understanding baseline factors and recorded outcomes')
    st.write('Explore how baseline variables relate to a recorded five-year outcome in an academic dataset. The prototype illustrates model evaluation and hypothetical scenarios, not clinical decisions.')
    st.success('Trained model files available.') if (ROOT/'models/hiv_model.joblib').exists() else st.info('Model files missing.')
if page in ['Prediction lab','Model evaluation']:
    try: model,meta=load()
    except FileNotFoundError:
        st.error('Model not yet trained. Run train.py on the original dataset and commit both files in models/.'); st.stop()
    if page=='Prediction lab':
        with st.form('fictional'):
            v={}
            for c,choices in meta['categories'].items(): v[c]=st.selectbox(c.replace('_',' '),choices)
            v['Age']=st.number_input('Age (years)',0,120,35)
            v['Diagnosis_Year']=st.number_input('Diagnosis year',1990,2024,2020)
            v['Urban_Residence']=int(st.checkbox('Urban residence',True)); v['Insurance_Status']=int(st.checkbox('Insurance coverage'))
            v['Distance_To_Clinic_KM']=st.number_input('Distance to clinic (km)',0.,1000.,10.)
            v['Baseline_CD4_Count']=st.number_input('Baseline CD4 count',0,5000,350)
            v['Baseline_Viral_Load']=st.number_input('Baseline viral load',0,100000000,10000)
            ok=st.form_submit_button('Predict fictional sample')
        if ok:
            x=prepare(pd.DataFrame([v])); pred=int(model.predict(x)[0]); p=float(model.predict_proba(x)[0,1]); st.metric('Model output class',str(pred)); st.metric('Model score for class 1',f'{p:.1%}'); st.caption('Class 1 = recorded mortality outcome; class 0 = other recorded outcome. Score is not a calibrated personal prognosis.')
    else:
        st.header('Held-out model evaluation'); st.write('Selected by training cross-validation F1:',meta['selected']); st.write(f"Records: {meta['rows']:,} | Training: {meta['train']:,} | Test: {meta['test']:,}")
        t=pd.DataFrame(meta['results']).set_index('model'); cols=['accuracy','precision','recall','f1','auc']; st.dataframe(t[cols+['cv_f1']]); st.bar_chart(t[cols]); st.bar_chart(pd.Series(meta['outcomes'],name='Recorded outcomes'))
        for r in meta['results']:
            st.subheader(r['model']); st.dataframe(pd.DataFrame(r['confusion'],index=['Actual 0','Actual 1'],columns=['Predicted 0','Predicted 1'])); st.json(r['parameters'])
        st.caption('Recall measures captured positive labels; precision measures correctness of positive predictions. Accuracy alone can hide minority-class errors.')
if page=='Methodology':
    st.header('From data to deployment'); st.markdown('1. Define the business problem\n2. Verify dataset provenance and approval\n3. Audit and clean data\n4. Explore and log-transform baseline viral load\n5. Compare classifiers\n6. Tune with grouped cross-validation\n7. Deploy and test')
    st.write('Training excludes appended practice copies, identifiers and follow-up measurements. Measurement timing, external validity, fairness and calibration remain unverified.')
