"""Validate source keys and create order-grain/item-grain extracts."""
from pathlib import Path
import pandas as pd

ROOT=Path(__file__).resolve().parents[1]; RAW=ROOT/'data'/'raw'; OUT=ROOT/'data'/'processed'
FILES={'orders':'olist_orders_dataset.csv','customers':'olist_customers_dataset.csv','items':'olist_order_items_dataset.csv','payments':'olist_order_payments_dataset.csv','products':'olist_products_dataset.csv','categories':'product_category_name_translation.csv'}
REQUIRED={'orders':{'order_id','customer_id','order_status','order_purchase_timestamp','order_delivered_customer_date','order_estimated_delivery_date'},'customers':{'customer_id','customer_unique_id','customer_state'},'items':{'order_id','order_item_id','product_id','price','freight_value'},'payments':{'order_id','payment_sequential','payment_type','payment_value'},'products':{'product_id','product_category_name'},'categories':{'product_category_name','product_category_name_english'}}
def main():
 OUT.mkdir(parents=True,exist_ok=True); data={}; report=[]
 for k,f in FILES.items():
  p=RAW/f
  if not p.exists(): raise FileNotFoundError(f'Missing {p}; follow data/README.md')
  d=pd.read_csv(p); missing=REQUIRED[k]-set(d.columns)
  if missing: raise ValueError(f'{f} missing {sorted(missing)}')
  data[k]=d; report.append({'table':k,'rows':len(d),'duplicate_rows':int(d.duplicated().sum()),'null_cells':int(d.isna().sum().sum())})
 o,i,p=data['orders'],data['items'],data['payments']
 for df,key,label in [(o,['order_id'],'orders'),(i,['order_id','order_item_id'],'items'),(p,['order_id','payment_sequential'],'payments')]:
  if df.duplicated(key).any(): raise ValueError(f'{label} has duplicate key {key}')
 it=i.groupby('order_id',as_index=False).agg(item_revenue=('price','sum'),freight=('freight_value','sum'),item_count=('order_item_id','count'))
 pay=p.groupby('order_id',as_index=False).agg(payment_value=('payment_value','sum'))
 cust=data['customers'][['customer_id','customer_unique_id','customer_city','customer_state']]
 mart=o.merge(cust,on='customer_id',how='left',validate='one_to_one').merge(it,on='order_id',how='left',validate='one_to_one').merge(pay,on='order_id',how='left',validate='one_to_one')
 mart.to_csv(OUT/'order_mart.csv',index=False)
 i.merge(data['products'],on='product_id',how='left',validate='many_to_one').merge(data['categories'],on='product_category_name',how='left',validate='many_to_one').to_csv(OUT/'item_analysis.csv',index=False)
 pd.DataFrame(report).to_csv(OUT/'data_quality_profile.csv',index=False)
 print(f'Created extracts for {len(mart):,} orders. Inspect data_quality_profile.csv before interpretation.')
if __name__=='__main__': main()
