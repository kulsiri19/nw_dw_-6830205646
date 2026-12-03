with shippers as (
    select
        row_number() over (order by shipper_id) as shipper_key,
        shipper_id,
        shipper_company
    from {{ ref('stg_shippers') }}

    union all

    select
        0 as shipper_key,
        0 as shipper_id,
        'Unknown' as shipper_company
)

select
    shipper_key,
    shipper_id,
    shipper_company,
    current_timestamp as insertion_timestamp
from shippers
