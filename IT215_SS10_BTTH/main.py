from fastapi import FastAPI, Depends, status
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from schemas import ShipmentCreate, ShipmentResponse
from services import create_shipment_service, get_all_shipments_service

app = FastAPI()

@app.post("/shipments", response_model=ShipmentResponse, status_code=status.HTTP_201_CREATED)
def create_shipment(shipment_data: ShipmentCreate, db: Session = Depends(get_db)):
    return create_shipment_service(db=db, shipment_data=shipment_data)

@app.get("/shipments", response_model=List[ShipmentResponse], status_code=status.HTTP_200_OK)
def get_all_shipments(db: Session = Depends(get_db)):
    return get_all_shipments_service(db=db)