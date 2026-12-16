-- Supplier identity and purchase/receipt events are not present in this source. Do not calculate supplier KPIs.
SELECT 'Not measurable: no supplier, PO, or receipt history in source dataset' AS limitation;
