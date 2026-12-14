import streamlit as st
import pandas as pd
import numpy as np
import duckdb
from pathlib import Path

st.title("Hello World This is my first Streamlit App: :blue[Miss Kulsiri Tessanan ID 683020564-6]")

DB_PATH = Path(__file__).resolve().parent / "northwind_dw.duckdb"
SCHEMA_NAMES = {
    "raw": "raw",
    "main_staging": "staging",
    "main_warehouse": "warehouse",
}


def quote_identifier(name: str) -> str:
    return '"' + name.replace('"', '""') + '"'

def query(sql: str) -> pd.DataFrame:
    con = duckdb.connect(str(DB_PATH), read_only=True)
    try:
        return con.execute(sql).fetchdf()
    finally:
        con.close()

@st.cache_data
def load_tables() -> list[dict[str, object]]:
    con = duckdb.connect(str(DB_PATH), read_only=True)
    try:
        rows = con.execute(
            """
            SELECT table_schema, table_name, table_type
            FROM information_schema.tables
            WHERE table_schema IN ('raw', 'main_staging', 'main_warehouse')
              AND NOT (
                  table_schema = 'main_warehouse'
                  AND table_name = 'dim_shipperP'
              )
            ORDER BY
                CASE table_schema
                    WHEN 'raw' THEN 1
                    WHEN 'main_staging' THEN 2
                    ELSE 3
                END,
                table_name
            """
        ).fetchall()

        tables = []
        for schema, table, table_type in rows:
            full_name = f"{quote_identifier(schema)}.{quote_identifier(table)}"
            row_count = con.execute(
                f"SELECT COUNT(*) FROM {full_name}"
            ).fetchone()[0]
            tables.append(
                {
                    "qualified_name": f"{schema}.{table}",
                    "schema": SCHEMA_NAMES[schema],
                    "table": table,
                    "type": table_type,
                    "rows": row_count,
                }
            )
        return tables
    finally:
        con.close()


tables = load_tables()

st.subheader("ตารางในคลังข้อมูล")
col1, col2, col3, col4 = st.columns(4)
counts = {
    schema: sum(row["schema"] == schema for row in tables)
    for schema in ("raw", "staging", "warehouse")
}
col1.metric("raw", counts["raw"])
col2.metric("staging", counts["staging"])
col3.metric("warehouse", counts["warehouse"])
col4.metric("ทั้งหมด", len(tables))

st.table(
    pd.DataFrame(tables)[["schema", "table", "type", "rows"]]
)
