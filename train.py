import argparse,json
from pathlib import Path
import numpy as np,pandas as pd,joblib,sklearn
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder,StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import StratifiedGroupKFold,GridSearchCV,StratifiedKFold,train_test_split
from sklearn.metrics import accuracy_score,precision_score,recall_score,f1_score,roc_auc_score,confusion_matrix
ROOT=Path(__file__).resolve().parent
NUM=['Age','Urban_Residence','Insurance_Status','Distance_To_Clinic_KM','Diagnosis_Year','Baseline_CD4_Count','Log10_Baseline_Viral_Load']
CAT=['Country','Income_Group','Gender','Education_Level']
TARGET='Mortality_5Yr_Outcome'
def prepare(d):
    d=d.copy(); d['Gender']=d['Gender'].astype('string').str.strip().str.lower().map({'f':'Female','female':'Female','m':'Male','male':'Male'}).astype(object); d['Log10_Baseline_Viral_Load']=np.log10(1+pd.to_numeric(d['Baseline_Viral_Load'],errors='coerce').where(lambda x:x>=0)); return d[NUM+CAT]
def main(path):
    # Use original records, not appended synthetic copies, for evaluation.
    d=pd.read_excel(path,keep_default_na=False,na_values=['']) if str(path).endswith('.xlsx') else pd.read_csv(path,keep_default_na=False,na_values=[''])
    d=d.iloc[:500000].copy(); d=d.drop_duplicates('Patient_ID'); d=d[d[TARGET].isin([0,1])].copy(); X=prepare(d); y=d[TARGET].astype(int); g=pd.util.hash_pandas_object(X,index=False)
    tr,te=next(StratifiedGroupKFold(5,shuffle=True,random_state=2001).split(X,y,g)) if g.duplicated().any() else train_test_split(np.arange(len(X)),test_size=.2,stratify=y,random_state=2001); assert not g.iloc[te].isin(g.iloc[tr]).any()
    # Fit preprocessing inside training folds to avoid leakage.
    pre=ColumnTransformer([('num',Pipeline([('impute',SimpleImputer(strategy='median')),('scale',StandardScaler())]),NUM),('cat',Pipeline([('impute',SimpleImputer(strategy='most_frequent')),('encode',OneHotEncoder(handle_unknown='ignore'))]),CAT)])
    cv=StratifiedGroupKFold(3,shuffle=True,random_state=2001) if g.duplicated().any() else StratifiedKFold(3,shuffle=True,random_state=2001); results=[]; best=None; bestscore=-1
    for name,model,grid in [('Logistic Regression',LogisticRegression(max_iter=500,class_weight="balanced",random_state=2001),{'model__C':[.1,1]}),('Decision Tree',DecisionTreeClassifier(random_state=2001,class_weight="balanced"),{'model__max_depth':[6,12],'model__min_samples_leaf':[20,100]})]:
        search=GridSearchCV(Pipeline([('prepare',pre),('model',model)]),grid,scoring='f1',cv=cv,n_jobs=1)
        search.fit(X.iloc[tr],y.iloc[tr],**({"groups":g.iloc[tr]} if g.duplicated().any() else {})); pred=search.predict(X.iloc[te]); prob=search.predict_proba(X.iloc[te])[:,1]
        results.append(dict(model=name,cv_f1=search.best_score_,parameters=search.best_params_,accuracy=accuracy_score(y.iloc[te],pred),precision=precision_score(y.iloc[te],pred,zero_division=0),recall=recall_score(y.iloc[te],pred,zero_division=0),f1=f1_score(y.iloc[te],pred,zero_division=0),auc=roc_auc_score(y.iloc[te],prob),confusion=confusion_matrix(y.iloc[te],pred,labels=[0,1]).tolist()))
        if search.best_score_>bestscore: bestscore=search.best_score_; best=search.best_estimator_; selected=name
    meta=dict(selected=selected,rows=len(d),train=len(tr),test=len(te),results=results,sklearn=sklearn.__version__,categories={c:sorted(X.iloc[tr][c].dropna().unique().tolist()) for c in CAT},outcomes={str(k):int(v) for k,v in y.value_counts().items()})
    joblib.dump(best,ROOT/'models/hiv_model.joblib',compress=3); (ROOT/'models/metadata.json').write_text(json.dumps(meta,indent=2)); print(json.dumps(meta,indent=2))
if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('dataset',help='Original unaugmented CSV or XLSX'); main(p.parse_args().dataset)
