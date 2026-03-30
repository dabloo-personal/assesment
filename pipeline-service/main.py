from fastapi import FastAPI, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from database import get_db, engine, Base
from models.customer import Customer
from services.ingestion import run_ingestion

app = FastAPI()

@app.post("/api/ingest")
async def ingest_endpoint():
    try:
        count = run_ingestion()
        return {"status": "success", "count": count}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Ingestion failed: {str(e)}")

@app.get("/api/customers")
def list_db_customers(
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db)
):
    offset = (page - 1) * limit
    items = db.query(Customer).offset(offset).limit(limit).all()
    count = db.query(Customer).count()
    
    return {
        "items": items,
        "total": count,
        "page": page,
        "size": limit
    }

@app.get("/api/customers/{id}")
def get_db_customer(id: str, db: Session = Depends(get_db)):
    res = db.query(Customer).filter(Customer.customer_id == id).first()
    if not res:
        raise HTTPException(status_code=404, detail="Customer not found")
    return res
