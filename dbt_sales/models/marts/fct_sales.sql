select
  order_id,
  customer_id,
  customer_name,
  product,
  category,
  country,
  quantity,
  unit_price,
  line_amount,
  order_date,
  extract(year from order_date) as order_year,
  extract(month from order_date) as order_month,
  case when line_amount > 500 then true else false end as is_high_value_order
from {{ ref('stg_sales') }}
