# Data dictionary: FreshCart Grocery

All data is synthetic (seeded generator), created for training. Names, companies and figures are fictional.

## Files
- `p200_cities.csv`
- `p200_skus.csv`
- `p200_orders.csv`
- `p200_cart_events.csv`

## cities (4 rows)
| Column | Type | Example | Links to |
|---|---|---|---|
| city | text | Bengaluru |  |

## skus (120 rows)
| Column | Type | Example | Links to |
|---|---|---|---|
| sku_id | text | SKU0001 |  |
| sku_name | text | Tomato 1 |  |
| category | text | Vegetables |  |
| price_inr | integer | 286 |  |

## orders (14000 rows)
| Column | Type | Example | Links to |
|---|---|---|---|
| order_id | text | ORD0001 |  |
| order_date | date | 2026-11-30 |  |
| order_hour | text | 17 |  |
| city | text | Bengaluru | cities.city |
| customer_id | text | CU01980 |  |
| promised_minutes | integer | 45 |  |
| delivery_minutes | integer | 60 |  |
| order_value_inr | integer | 1308 |  |
| delivery_rating | text | 3 |  |

## cart_events (30000 rows)
| Column | Type | Example | Links to |
|---|---|---|---|
| event_id | text | EVT0001 |  |
| event_date | date | 2026-07-31 |  |
| city | text | Chennai | cities.city |
| sku_id | text | SKU0061 | skus.sku_id |
| added_to_cart | integer | 1 |  |
| purchased | integer | 1 |  |
| abandon_reason | text |  |  |

## Where to look for each brief question
| Question | Data |
|---|---|
| Peak ordering windows | orders.order_hour |
| Top abandonment SKUs | cart_events.sku_id, purchased |
| Delivery outliers | orders.delivery_minutes, promised_minutes |
| 4 KPIs filterable by city, weekly trend | orders.city, order_date, order_value_inr |
