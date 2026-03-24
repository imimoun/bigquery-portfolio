from google.cloud import bigquery
from google.api_core.client_options import ClientOptions
from google.auth import credentials

PROJECT_ID = "test"
ENDPOINT = "http://localhost:9050"


def get_bigquery_client():
    """
    Initializes a BigQuery client configured to communicate with a local emulator.

    Returns:
        bigquery.Client: A configured BigQuery client.
    """
    anon_credentials = credentials.AnonymousCredentials()
    options = ClientOptions(api_endpoint=ENDPOINT)

    return bigquery.Client(
        project=PROJECT_ID,
        client_options=options,
        credentials=anon_credentials,
    )

def init_bigquery_structure(client: bigquery.Client, dataset_name: str, table_name: str):
    """
    Creates the necessary dataset and table schema in the BigQuery emulator.

    Args:
        client: The BigQuery client instance.
        dataset_name: Name of the dataset to create.
        table_name: Name of the table to create.

    Returns:
        str: The full table ID (project.dataset.table).
    """
    # Create Dataset
    dataset_id = f"{client.project}.{dataset_name}"
    dataset = bigquery.Dataset(dataset_id)
    dataset.location = "US"
    client.create_dataset(dataset, exists_ok=True)

    # Define Table Schema
    table_id = f"{dataset_id}.{table_name}"
    schema = [
        bigquery.SchemaField("nom", "STRING", mode="REQUIRED"),
        bigquery.SchemaField("age", "INTEGER"),
    ]

    table = bigquery.Table(table_id, schema=schema)
    client.create_table(table, exists_ok=True)

    print(f"Structure initialized: Table {table_id} is ready.")
    return table_id

def seed_bigquery_data(client: bigquery.Client, table_id: str):
    """
    Populates the specified table with sample data and performs a test query.

    Args:
        client: The BigQuery client instance.
        table_id: The full ID of the target table.
    """
    rows_to_insert = [
        {"nom": "Alice", "age": 30},
        {"nom": "Bob", "age": 25},
    ]

    # Perform a streaming insert
    errors = client.insert_rows_json(table_id, rows_to_insert)

    if errors:
        print(f"Encountered errors while inserting rows: {errors}")
    else:
        print(f"Successfully inserted {len(rows_to_insert)} rows.")

    # Verify data with a SQL query
    print("Running verification query...")
    query = f"SELECT nom, age FROM `{table_id}` WHERE age > 20"
    query_job = client.query(query)

    for row in query_job:
        print(f"Result: {row.nom} is {row.age} years old.")

if __name__ == "__main__":
    # 1. Setup the client
    bq_client = get_bigquery_client()

    # 2. Setup the schema (Dataset/Table)
    target_table = init_bigquery_structure(
        client=bq_client,
        dataset_name="my_dataset",
        table_name="users"
    )

    # 3. Insert and verify data
    seed_bigquery_data(client=bq_client, table_id=target_table)
