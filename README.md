# Scripts

## InfluxDB to PostgreSQL Data Transfer Script

This script is designed to transfer data from an InfluxDB instance to a PostgreSQL database. It leverages the configuration in `.env` and `tables_config.py` files to dynamically create tables and insert data into PostgreSQL while ensuring uniqueness based on specified columns.

### Table of Contents

- [Prerequisites](#prerequisites)
- [Configuration Files](#configuration-files)
  - [`.env`](#.env-file)
  - [`tables_config.py`](#tables-configpy-file)
- [How to Run the Script](#how-to-run-the-script)
- [Example with Crontab](#example-with-crontab)

### Prerequisites

Before running the script, ensure you have:

1. Python installed.
2. Required packages installed:
   ```bash
   pip install python-dotenv psycopg2 influxdb-client
3. .env and tables_config.py files configured as specified below.

### Configuration Files
#### .env File
This file contains environment variables for both InfluxDB and PostgreSQL configurations:
```
INFLUXDB_HOST=127.0.0.1
INFLUXDB_PORT=8086
INFLUXDB_DATABASE=mydb
INFLUXDB_USERNAME=myuser
INFLUXDB_PASSWORD=mypassword

POSTGRES_DBNAME=mydbname
POSTGRES_USER=myuser
POSTGRES_PASSWORD=mypassword
POSTGRES_HOST=localhost
POSTGRES_PORT=5432

DAYS_BACK=30  # Number of days to fetch data for
```
#### tables_config.py File
```
## tables_config.py

TABLES = {
    "event_muc_joined": {
        "columns": [
            ("time", "TIMESTAMPTZ"),
            ("affiliation", "TEXT"),
            ("component", "TEXT"),
            ("env", "TEXT"),
            ("host", "TEXT"),
            ("is_breakout", "BOOLEAN"),
            ("joined_at", "BIGINT"),
            ("namespace", "TEXT"),
            ("room_jid", "TEXT"),
            ("room_name", "TEXT"),
            ("room_prefix", "TEXT"),
            ("service", "TEXT"),
            ("tenant", "TEXT"),
            ("user_id", "TEXT"),
            ("user_org", "TEXT")
        ],
        "unique": ["time", "room_jid"]
    },
    # Add more tables as needed
}
```
## How to Run the Script
Ensure you have all prerequisites and configuration files set up.
Navigate to the directory containing influx_to_postgres.py.
Execute the script using Python:
```
python influx_to_postgres.py
```
### Example with Crontab
To automate the data transfer process, you can use a cron job. Here's an example of how to set up a daily cron job:

1. Open your crontab file for editing:
```
crontab -e
```
2. Add the following line to schedule the script to run every day at midnight (00:00):
```
0 0 * * * /usr/bin/python3 /path/to/influx_to_postgres.py >> /path/to/logfile.log 2>&1
```
Replace /path/to/influx_to_postgres.py with the actual path to your script and /path/to/logfile.log with the desired log file location.

### Input
- Data from InfluxDB measurements specified in tables_config.py.
- Configuration parameters from .env.
### Output
- PostgreSQL tables dynamically created if they do not exist.
- Data transferred into PostgreSQL tables, ensuring uniqueness based on specified columns.

Feel free to modify and adapt this script according to your specific needs!

