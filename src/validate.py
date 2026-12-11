import argparse,json,sys
from pathlib import Path
import pandas as pd,yaml,great_expectations as gx
p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args()
df=pd.read_csv(a.input); rules=yaml.safe_load(Path('data_contract.yaml').read_text())['columns']; failures=[]
for c,r in rules.items():
 s=df[c]
 if not r.get('nullable',False) and s.isna().any(): failures.append(f'{c}: null values')
 if 'allowed' in r and not s.isin(r['allowed']).all(): failures.append(f'{c}: invalid allowed value')
 n=pd.to_numeric(s,errors='coerce')
 if 'min' in r and not (n>=r['min']).all(): failures.append(f'{c}: below {r["min"]}')
 if 'max' in r and not (n<=r['max']).all(): failures.append(f'{c}: above {r["max"]}')
result={'great_expectations_version':gx.__version__,'rows':len(df),'checks':len(rules),'failures':failures,'success':not failures};Path('artifacts').mkdir(exist_ok=True);Path('artifacts/validation.json').write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2));sys.exit(not result['success'])
