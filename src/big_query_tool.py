from langchain.tools import tool
from google.cloud import bigquery
from src.config import GCP_PROJECT_ID
import pandas as pd

@tool
def tool_bigquery(sql:str):
    """
    Executes a SQL query against Google BigQuery and returns the results as a string.
    """

    client = bigquery.Client(project = GCP_PROJECT_ID)

    try:
        result = client.query(sql)
        df = result.to_dataframe()

        return df.to_string()
    except Exception as e:
        return f"Error executing query: {e}"


