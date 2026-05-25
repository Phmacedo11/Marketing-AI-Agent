import pandas as pd
from google.cloud import bigquery
import sys
sys.path.append(".")
from src.config import GCP_PROJECT_ID, BQ_DATASET, BQ_TABLE

client = bigquery.Client()

table_id = f"{GCP_PROJECT_ID}.{BQ_DATASET}.{BQ_TABLE}"

df = pd.read_csv(r"C:\Users\pedro\Projetos pessoais\LLM Project\data\marketing_campaign_dataset.csv")

job = client.load_table_from_dataframe(df, table_id)
job.result()

table = client.get_table(table_id) 
print(
    "Loaded {} rows and {} columns to {}".format(
        table.num_rows, len(table.schema), table_id
    )
)