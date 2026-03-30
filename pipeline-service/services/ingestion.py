import os
import dlt
import requests
from sqlalchemy.orm import Session
from models.customer import Customer

MOCK_API_URL = os.getenv("MOCK_SERVER_URL", "http://mock-server:5000")

def _fetch_source_data():
    """Helper to pull all data from the mock server handling pagination"""
    page = 1
    limit = 10
    results = []
    
    while True:
        resp = requests.get(f"{MOCK_API_URL}/api/customers", params={"page": page, "limit": limit})
        resp.raise_for_status()
        json_data = resp.json()
        
        batch = json_data.get("data", [])
        if not batch:
            break
            
        results.extend(batch)
        
        # Stop if we've reached the total
        if len(results) >= json_data.get("total", 0):
            break
            
        page += 1
        
    return results

def run_ingestion():
    # 1. Get data from Flask
    data = _fetch_source_data()
    
    # 2. Setup dlt pipeline (using merge/upsert)
    pipeline = dlt.pipeline(
        pipeline_name="customer_sync",
        destination="postgres",
        dataset_name="public",
    )
    
    db_uri = os.getenv("DATABASE_URL")
    
    # 3. Load into Postgres
    load_info = pipeline.run(
        data,
        table_name="customers",
        write_disposition="merge",
        primary_key="customer_id",
        credentials=db_uri
    )
    
    print(f"Ingestion complete: {len(data)} records processed.")
    return len(data)
