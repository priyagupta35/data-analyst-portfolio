"""Load publisher-provided Kaufland CSVs (semicolon + decimal comma) and profile."""
from pathlib import Path
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]; RAW=ROOT/'data'/'raw'; OUT=ROOT/'data'/'processed'
def main():
 OUT.mkdir(parents=True,exist_ok=True)
 for name in ['sales_data.csv','master_data.csv']:
  p=RAW/name
  if not p.exists(): raise FileNotFoundError(f'Missing {p}; see data/README.md')
  df=pd.read_csv(p,sep=';',decimal=','); df.columns=[c.strip().lower() for c in df.columns]
  print(name, 'rows=',len(df),'columns=',list(df.columns),'duplicate rows=',int(df.duplicated().sum()))
  df.to_csv(OUT/name,index=False)
 print('Normalized files written. Review source columns and null profile before modeling.')
if __name__=='__main__': main()
