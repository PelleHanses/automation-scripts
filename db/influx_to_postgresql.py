#!/usr/bin/env python3
# influx_to_postgres.py

import os
from dotenv import load_dotenv
import influx_to_postgresql_tables_config as tc  # Importera TABLES från konfigurationsfilen
from influxdb_client import InfluxDBClient, Point
import psycopg2
from datetime import datetime, timedelta

# Läs in miljövariabler från .env filen
load_dotenv()

# Anslut till InfluxDB
influx_url = os.getenv("INFLUXDB_HOST") + ":" + str(os.getenv("INFLUXDB_PORT"))
token = "your_token_here"  # Du kan ändra detta om du använder token-baserat autentisering
org = "your_org_here"
bucket = "your_bucket_here"

# Anslut till PostgreSQL
conn = psycopg2.connect(
    dbname=os.getenv("POSTGRES_DBNAME"),
    user=os.getenv("POSTGRES_USER"),
    password=os.getenv("POSTGRES_PASSWORD"),
    host=os.getenv("POSTGRES_HOST"),
    port=os.getenv("POSTGRES_PORT")
)
cur = conn.cursor()

# Skapa InfluxDB klient
client = InfluxDBClient(url=influx_url, token=token)

TABLES = tc.TABLES  # Importera TABLES från konfigurationsfilen

# Beräkna tidsintervall
end_time = datetime.utcnow()
start_time = end_time - timedelta(days=int(os.getenv('DAYS_BACK')))

# Skapa tabeller om de inte finns
for table_name, table_config in TABLES.items():
    column_defs = ", ".join([f"{name} {type_}" for name, type_ in table_config["columns"]])
    unique_clause = f"UNIQUE ({', '.join(table_config['unique'])})" if "unique" in table_config else ""
    
    create_table_query = f"""
    CREATE TABLE IF NOT EXISTS {table_name} (
        {column_defs},
        {unique_clause}
    )
    """
    cur.execute(create_table_query)
    conn.commit()

# Hitta minsta tid i PostgreSQL-databasen för att undvika dubletter
for table_name in TABLES:
    try:
        cur.execute(f"SELECT MIN(time) FROM {table_name}")
        earliest_recorded_time = cur.fetchone()[0]
    except Exception as e:
        print(f"Error fetching time from PostgreSQL: {e}")
        earliest_recorded_time = None

    if earliest_recorded_time is not None and earliest_recorded_time > start_time:
        start_time = earliest_recorded_time

# Fråga InfluxDB efter data
for table_name, table_config in TABLES.items():
    query = f'from(bucket:"{bucket}") |> range(start: {int(start_time.timestamp())}s, stop: {int(end_time.timestamp())}s) |> filter(fn:(r) => r["_measurement"] == "{table_name}")'
    
    results = client.query_api().query(query, org=org)

    for table in results:
        for record in table.records:
            columns = [name for name, _ in table_config["columns"]]
            values = tuple(record.values()) if all(name in record.keys() for name in columns) else None
            
            placeholders = ", ".join(["%s"] * len(columns))
            unique_columns = ", ".join(table_config['unique'])
            insert_query = f"""
            INSERT INTO {table_name} ({', '.join(columns)})
            VALUES ({placeholders})
            ON CONFLICT ({unique_columns}) DO NOTHING
            """
            try:
                cur.execute(insert_query, values)
            except Exception as e:
                print(f"Error inserting into PostgreSQL: {e}")

# Slutför transaktion och stäng anslutningar
conn.commit()
cur.close()
conn.close()

client.__del__()
