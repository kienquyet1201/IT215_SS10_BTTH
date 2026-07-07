from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from models import ShipmentModel
from schemas import ShipmentCreate

def create_shipment_service(db: Session, shipment_data: ShipmentCreate):
    existing_shipment = db.query(ShipmentModel).filter(
        ShipmentModel.tracking_number == shipment_data.tracking_number
    ).first()
    
    if existing_shipment:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Mã vận đơn này đã được khởi tạo trước đó"
        )
    
    new_shipment = ShipmentModel(tracking_number=shipment_data.tracking_number)
    db.add(new_shipment)
    db.commit()
    db.refresh(new_shipment)
    return new_shipment

def get_all_shipments_service(db: Session):
    return db.query(ShipmentModel).all()