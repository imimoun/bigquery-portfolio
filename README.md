# Local BigQuery Emulator Environment
This project provides a local development setup for Google BigQuery using a Dockerized emulator.<br/>It allows for schema definition, data ingestion, and SQL querying without a GCP account or internet latency.

## Prerequisites
* Docker
* Python 3.9+
* Port 9050 available on the host machine

## Installation
### 1. Environment Setup
Create a virtual environment and install the required Google Cloud client libraries.
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt 
```

### 2. Start BigQuery Emulator
Run the emulator in a Docker container. The `--project=test` flag initializes a default project ID.<br/>
The emulator is powered by the [goccy/bigquery-emulator](https://github.com/goccy/bigquery-emulator) project.
```bash
docker pull ghcr.io/goccy/bigquery-emulator:latest
docker run -d -p 9050:9050 ghcr.io/goccy/bigquery-emulator:latest --project=test
```
*Note: The `-p 9050:9050` mapping is required for the Python client to reach the API.*

## Usage

### Run the Application
The `main.py` script initializes the dataset, creates a table with a predefined schema, seeds sample data, and executes a test query.
```bash
python3 main.py 
```

## Technical Details
* **Endpoint:** `http://localhost:9050`
* **Authentication:** Uses `AnonymousCredentials` for local access.
* **Persistence:** Data is stored in-memory within the container. Restarting the container will reset the database state.
