# KPI definitions

- Total orders: distinct order_id, all statuses.
- Delivered item value: sum order_items.price for delivered orders (gross item price; not profit).
- Average order value: delivered item value / delivered distinct orders.
- Cancellation rate: canceled orders / all orders in the selected cohort.
- On-time rate: delivered orders with actual and estimated date where actual <= estimate / delivered orders with both dates.
- Repeat customer rate: unique customer_unique_id with >1 delivered order / unique customers with >=1 delivered order.
- Payment method order count: distinct orders with a payment record for the method; multi-method orders may appear in multiple method rows.
