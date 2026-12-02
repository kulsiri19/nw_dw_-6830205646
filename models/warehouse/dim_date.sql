select
    row_number() over (order by date) as date_key,
    date,
    day,
    month,
    year,
    quarter,
    week,
    day_of_week,
    day_of_year,
    month_name,
    quarter_name,
    current_timestamp as insertion_timestamp
from {{ ref('stg_dates') }}
