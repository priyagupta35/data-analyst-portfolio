# Dataset

Download the [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) from Kaggle and unzip CSVs into `raw/`. The source contains orders (status and lifecycle timestamps), customers, items (product/seller/price/freight), payments (method/value/installments), products, sellers, reviews, geolocation and Portuguese-to-English category mapping. See the Olist source page for license terms (CC BY-NC-SA 4.0). Never commit downloaded files.

The dataset has no explicit COD/RTO or return events. Do not interpret canceled orders as returns. Payment methods and counts must be computed from source values; multi-tender orders can have multiple payment rows.
