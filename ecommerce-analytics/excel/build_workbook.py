"""Create a formula-linked Excel starter from verified processed extracts."""
from pathlib import Path
import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
from openpyxl.worksheet.table import Table, TableStyleInfo
ROOT=Path(__file__).resolve().parents[1]; PROC=ROOT/'data'/'processed'; OUT=ROOT/'excel'/'Ecommerce_Analysis.xlsx'
def add_frame(ws,df,name):
 ws.append(list(df.columns))
 for row in df.itertuples(index=False,name=None): ws.append([None if pd.isna(x) else x for x in row])
 ws.freeze_panes='A2'; ws.auto_filter.ref=ws.dimensions
 if len(df):
  tab=Table(displayName=name,ref=ws.dimensions); tab.tableStyleInfo=TableStyleInfo(name='TableStyleMedium2',showRowStripes=True,showColumnStripes=False); ws.add_table(tab)
 for c in ws[1]: c.font=Font(color='FFFFFF',bold=True); c.fill=PatternFill('solid',fgColor='17365D')
def main():
 p=PROC/'order_mart.csv'; q=PROC/'item_analysis.csv'
 if not p.exists() or not q.exists(): raise FileNotFoundError('Run src/prepare_data.py after downloading source data.')
 a=pd.read_csv(p); b=pd.read_csv(q); wb=Workbook(); dash=wb.active; dash.title='KPI Summary'
 dash.append(['Metric','Formula / definition']); dash.append(['Total orders','=COUNTA(Orders[order_id])']); dash.append(['Delivered orders','=COUNTIFS(Orders[order_status],"delivered")']); dash.append(['Cancelled orders','=COUNTIFS(Orders[order_status],"canceled")']); dash.append(['Cancellation rate','=IFERROR(B4/B2,0)']); dash.append(['Delivered item value','Item-level price sum filtered to delivered orders (PivotTable recommended)']); dash.append(['On-time delivery rate','Delivered with actual <= estimated / delivered with both dates']); dash.append(['Refresh note','Compare each KPI with SQL and Python before sharing.'])
 for c in dash[1]: c.font=Font(bold=True,color='FFFFFF'); c.fill=PatternFill('solid',fgColor='17365D')
 add_frame(wb.create_sheet('Orders'),a,'Orders'); add_frame(wb.create_sheet('Items'),b,'Items')
 wb.create_sheet('Pivot Specs').append(['Build in Excel: month/status, payment type, category item value, state delivery, customer repeat cohort. Power Query refreshes source extracts; see README.'])
 wb.save(OUT); print(OUT)
if __name__=='__main__': main()
