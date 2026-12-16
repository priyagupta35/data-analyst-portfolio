# Dataset

Use the genuine historical daily sales and stock files published for the [Kaufland Datathon 2020 case](https://www.datasciencesociety.net/kaufland-case-2020/). Download the linked `sales_data.csv` and `master_data.csv` into `data/raw/`. The published schema describes item id/name/unit, order and transport quantities, min/max stock, priority, storage cost, expiry duration, sold quantity, end-of-day stock and date. The files use semicolon separators and decimal commas.

This source is store/item/day data. It does not include multiple warehouses, supplier identities, supplier histories, purchase orders or lead-time history. The case description states daily delivery with no delay. Use that as source context; any alternate lead time or service level is an explicitly labeled what-if scenario, not observed supplier performance. Do not describe illustrative scenarios as actual results.
