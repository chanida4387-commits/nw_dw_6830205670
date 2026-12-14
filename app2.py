from pathlib import Path
import duckdb
import streamlit as st

st.markdown(
    '## Hello world: This is my first streamlit app : <span style="color: #00ACC1; font-weight: bold;">🎄Miss Chanida Pomsuwan🎅 ID 6830205670🍂</span>',
    unsafe_allow_html=True
)

DB_PATH = Path("northwind.duckdb")

def query(sql: str):
    con = duckdb.connect(str(DB_PATH), read_only=True)
    try:
        return con.execute(sql).df()
    finally:
        con.close()

tables = query("""
    select table_schema as schema,
           table_name as "table",
           table_type as type
    from information_schema.tables
    where table_schema not in ('information_schema', 'pg_catalog')
      and table_name not ilike '%.csv%'
    order by schema, "table"
""")

tables["rows"] = [
    query(f'select count(*) as n from "{schema}"."{table}"')["n"][0]
    for schema, table in zip(tables["schema"], tables["table"])
]

st.dataframe(
    tables,
    hide_index=True,
    use_container_width=True,
    height=(len(tables) + 1) * 35 + 3
)