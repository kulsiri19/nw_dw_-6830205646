select
    id as product_id,
    cast(split_part(supplier_ids, ';', 1) as integer) as supplier_id,
    product_code,
    product_name,
    description,
    standard_cost,
    list_price,
    reorder_level,
    target_level,
    quantity_per_unit,
    cast(discontinued as boolean) as discontinued,
    minimum_reorder_quantity,
    replace(category, '`dl_northwind`.`products`', 'Dairy products') as category,
    -- case
    --     when category = 'Dairy `dl_northwind`.`products`' then 'Dairy products'
    --     else category
    -- end as category,
    attachments
from {{ source('raw', 'products') }}
