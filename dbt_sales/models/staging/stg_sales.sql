select
  order_id,
  customer_id,
  trim(customer_name) as customer_name,
  trim(product) as product,
  trim(category) as category,
  quantity,
  unit_price,
  quantity * unit_price as line_amount,
  cast(order_date as date) as order_date,
  cast(created_at as timestamp) as created_at,
  trim(country) as country
from raw_sales
where order_id is not null
  and quantity > 0
  and unit_price > 0
