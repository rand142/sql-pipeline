# SQL Server ETL Pipeline

A Python ETL pipeline that extracts data from SQL Server, loads data into a staging table, performs a MERGE-based upsert into a target table, and records execution logs.

## Features

- SQL Server connectivity using pyodbc
- Configuration-driven setup using config.json
- Data extraction using pandas
- Staging table loads
- MERGE upsert pattern
- Pipeline execution logging
- Error logging

## Technology Stack

- Python
- pandas
- SQLAlchemy
- SQL Server
- Git / GitHub

## Project Structure

```text
SQL_Pipeline
│
├── config.json
├── main.py
├── requirements.txt
└── logs/
```

## Future Enhancements

- Incremental loads
- Multi-table processing
- Task Scheduler automation
- Email notifications
- Unit testing
