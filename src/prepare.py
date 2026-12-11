from pathlib import Path
import pandas as pd,yaml
from sklearn.model_selection import train_test_split
x=yaml.safe_load(Path('params.yaml').read_text())['split'];df=pd.read_csv('data/raw/ai4i2020.csv');tr,te=train_test_split(df,test_size=x['test_size'],random_state=x['random_state'],stratify=df['Machine failure']);Path('data/processed').mkdir(parents=True,exist_ok=True);tr.to_csv('data/processed/train.csv',index=False);te.to_csv('data/processed/test.csv',index=False);pd.DataFrame({'split':['train','test'],'no_failure':[(tr['Machine failure']==0).sum(),(te['Machine failure']==0).sum()],'failure':[tr['Machine failure'].sum(),te['Machine failure'].sum()]}).to_csv('artifacts/class_balance.csv',index=False)
