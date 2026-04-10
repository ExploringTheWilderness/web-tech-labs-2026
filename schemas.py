from pydantic import BaseModel
from typing import Optional


class DealerBase(BaseModel):
    name: str
    city: str
    address: str
    area: Optional[str] = None
    rating: Optional[float] = None


class DealerCreate(DealerBase):
    pass


class DealerUpdate(DealerBase):
    pass


class DealerResponse(DealerBase):
    id: int

    class Config:
        from_attributes = True


class CarBase(BaseModel):
    firm: str
    model: str
    year: int
    power: int
    color: str
    price: int
    dealer_id: int


class CarCreate(CarBase):
    pass


class CarUpdate(CarBase):
    pass


class CarResponse(CarBase):
    id: int

    class Config:
        from_attributes = True
