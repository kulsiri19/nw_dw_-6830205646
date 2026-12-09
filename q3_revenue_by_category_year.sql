-- Q3 ยอดขายรวมทุกปีของพนักงานแต่ละคน
select
 concat(e.first_name, ' ', e.last_name) as employee,
 d.year,
 round(sum(f.net_amount), 2) as revenue
from main_warehouse.fact_sales f
join main_warehouse.dim_employee e using (employee_key)
join main_warehouse.dim_date d on d.date_key = f.order_date_key
group by e.employee_id, employee, d.year
order by d.year, revenue desc