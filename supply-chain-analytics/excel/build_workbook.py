"""Build formula-driven Excel inventory analysis starter from source extracts."""
from pathlib import Path
import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill
from openpyxl.worksheet.table import Table,TableStyleInfo
ROOT=Path(__file__).resolve().parents[1]; PROC=ROOT/'data'/'processed'; OUT=ROOT/'excel'/'Supply_Chain_Analysis.xlsx'
def add_df(ws,df,name):
 ws.append(list(df.columns))
 for row in df.itertuples(index=False,name=None): ws.append([None if pd.isna(x) else x for x in row])
 ws.freeze_panes='A2'; ws.auto_filter.ref=ws.dimensions
 if len(df):
  t=Table(displayName=name,ref=ws.dimensions); t.tableStyleInfo=TableStyleInfo(name='TableStyleMedium4',showRowStripes=True); ws.add_table(t)
 for c in ws[1]: c.font=Font(bold=True,color='FFFFFF'); c.fill=PatternFill('solid',fgColor='17365D')
def main():
 s=PROC/'sales_data.csv'; m=PROC/'master_data.csv'
 if not s.exists() or not m.exists(): raise FileNotFoundError('Run src/prepare_data.py after downloading source data.')
 sales=pd.read_csv(s); master=pd.read_csv(m); wb=Workbook(); ws=wb.active; ws.title='Assumptions & KPIs'
 for row in [['Input','Value','Notes'],['Assumed lead time (days)',1,'Scenario only; case describes daily delivery'],['Service Z',1.645,'Illustrative 95% one-sided normal factor'],['Ordering cost',0,'Scenario input; source does not supply'],['Annual holding cost per unit',0,'Scenario input; source does not supply'],['ROP','Average daily demand × lead time + safety stock','Specify unit and assumptions'],['Safety stock','Z × daily demand SD × SQRT(lead time)','Fixed lead-time assumption']]: ws.append(row)
 add_df(wb.create_sheet('Daily Sales'),sales,'DailySales'); add_df(wb.create_sheet('Item Master'),master,'ItemMaster')
 wb.create_sheet('Model Notes').append(['Add item-level formulas and ABC-XYZ after validating grain. EOQ requires annual demand, order cost, and holding cost; do not use zero/default scenario values as recommendations.'])
 wb.save(OUT); print(OUT)
if __name__=='__main__': main()
