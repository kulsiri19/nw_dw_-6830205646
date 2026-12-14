# nw_dw_6830205646

# นางสาวกุลศิริ เทศสนั่น 6830205646

# **Command Lines**

- Create python env. with the name: .venv
`python -m venv .venv`

```python

python -m venv .venv # create python env.
source .venv/bin/activate
pip install -r requirements.txt
python scripts/data_extract.py 
python scripts/qery.py "DESCRIBE raw_xxxx"  # ไม่ต้องมี sql ต่อท้าย
python scripts/query.py "SELECT table_name, table_type FROM information_schema.tables WHERE table_schema = 'main_staging' ORDER BY table_name" # เช็ค tables
python scripts/query.py "SELECT COUNT(*) AS row_count FROM main_warehouse.dim_shipper" # เช็คแถวของ dim นับ count
python scripts/query.py "SELECT * FROM main_warehouse.dim_shipper" # เหมือนกัน แค่โชว์เป็นแถว ไม่นับ count

dbt debug # ตรวจสอบ connection
dbt run
dbt run --select stg_xxxx
dbt test

streamlit run app2.py # เปิด app
print('Hello World')
```
