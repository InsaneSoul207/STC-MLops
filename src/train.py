import json
from pathlib import Path
import pandas as pd,yaml,mlflow,matplotlib.pyplot as plt
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder,StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score,f1_score,recall_score,ConfusionMatrixDisplay
x=yaml.safe_load(Path('params.yaml').read_text())['model'];tr=pd.read_csv('data/processed/train.csv');te=pd.read_csv('data/processed/test.csv');fs=['Type','Air temperature [K]','Process temperature [K]','Rotational speed [rpm]','Torque [Nm]','Tool wear [min]'];m=Pipeline([('p',ColumnTransformer([('n',StandardScaler(),fs[1:]),('c',OneHotEncoder(),['Type'])])),('m',LogisticRegression(C=x['C'],max_iter=x['max_iter'],class_weight='balanced'))]);m.fit(tr[fs],tr['Machine failure']);z=m.predict(te[fs]);v={'accuracy':accuracy_score(te['Machine failure'],z),'f1_failure':f1_score(te['Machine failure'],z),'recall_failure':recall_score(te['Machine failure'],z)};Path('artifacts/metrics.json').write_text(json.dumps(v,indent=2));ConfusionMatrixDisplay.from_predictions(te['Machine failure'],z);plt.savefig('artifacts/confusion_matrix.png');mlflow.set_tracking_uri('sqlite:///mlflow.db');mlflow.set_experiment('ai4i-assignment1-baseline');
with mlflow.start_run(): mlflow.log_params(x);mlflow.log_metrics(v);mlflow.set_tag('dvc_data_md5','f0adaa9c5e25366c6df1cc2684479871');mlflow.log_artifact('artifacts/confusion_matrix.png')
