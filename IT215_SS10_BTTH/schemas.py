from pydantic import BaseModel

class ShipmentBase(BaseModel):
    tracking_number: str

class ShipmentCreate(ShipmentBase):
    pass

class ShipmentResponse(ShipmentBase):
    id: int
    status: str

    class Config:
        from_attributes = True