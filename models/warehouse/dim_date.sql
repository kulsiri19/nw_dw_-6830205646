select
    row_number() over (order by date) as date_key,
    date,
    