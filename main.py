import pandas as pd
import json
from sqlalchemy import create_engine, text
from urllib.parse import quote_plus
from datetime import datetime

# Connection string
with open("config.json") as f:
    config = json.load(f)

server = config["server"]
database = config["database"]

conn_str = (
    "DRIVER={ODBC Driver 18 for SQL Server};"
    f"SERVER={server};"
    f"DATABASE={database};"
    "Trusted_Connection=yes;"
    "TrustServerCertificate=yes;"
)

engine = create_engine(
    f"mssql+pyodbc:///?odbc_connect={quote_plus(conn_str)}"
)

# print(conn_str)

start_time = datetime.now()

try:

    # Extract data from source table
    query = """
    SELECT TOP 10
        BusinessEntityID,
        PersonType,
        FirstName,
        LastName
    FROM Person.Person
    """

    df = pd.read_sql(query, engine)

    # Load data into staging table
    df.to_sql(
        "Person_Stage",
        engine,
        schema="dbo",
        if_exists="replace",
        index=False
    )

    # Merge staging into target
    merge_sql = """
    MERGE dbo.Person_Test AS tgt
    USING dbo.Person_Stage AS src
        ON tgt.BusinessEntityID = src.BusinessEntityID

    WHEN MATCHED THEN
        UPDATE SET
            tgt.FirstName = src.FirstName,
            tgt.LastName = src.LastName

    WHEN NOT MATCHED THEN
        INSERT
        (
            BusinessEntityID,
            PersonType,
            FirstName,
            LastName
        )
        VALUES
        (
            src.BusinessEntityID,
            src.PersonType,
            src.FirstName,
            src.LastName
        );
    """

    with engine.begin() as conn:
        conn.execute(text(merge_sql))

    end_time = datetime.now()
    rows_loaded = len(df)

    # Success logging
    log_sql = """
    INSERT INTO dbo.PipelineRun
    (
        PipelineName,
        StartTime,
        EndTime,
        RowsLoaded,
        Status
    )
    VALUES
    (
        :pipeline_name,
        :start_time,
        :end_time,
        :rows_loaded,
        :status
    )
    """

    with engine.begin() as conn:
        conn.execute(
            text(log_sql),
            {
                "pipeline_name": "Person Pipeline",
                "start_time": start_time,
                "end_time": end_time,
                "rows_loaded": rows_loaded,
                "status": "SUCCESS"
            }
        )

    print(f"Pipeline completed successfully. Rows processed: {rows_loaded}")

except Exception as e:

    end_time = datetime.now()

    error_sql = """
    INSERT INTO dbo.PipelineErrors
    (
        ErrorDate,
        PipelineName,
        ErrorMessage
    )
    VALUES
    (
        GETDATE(),
        :pipeline_name,
        :msg
    )
    """

    with engine.begin() as conn:
        conn.execute(
            text(error_sql),
            {
                "pipeline_name": "Person Pipeline",
                "msg": str(e)
            }
        )

    print(f"Pipeline failed: {e}")

    raise