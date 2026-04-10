from sqlalchemy.orm import Session
from models import Car, Dealer
from schemas import CarCreate, CarUpdate, DealerCreate, DealerUpdate


# ---- Dealers ----

def get_dealers(db: Session):
    return db.query(Dealer).all()


def get_dealer(db: Session, dealer_id: int):
    return db.query(Dealer).filter(Dealer.id == dealer_id).first()


def create_dealer(db: Session, data: DealerCreate):
    dealer = Dealer(**data.model_dump())
    db.add(dealer)
    db.commit()
    db.refresh(dealer)
    return dealer


def update_dealer(db: Session, dealer_id: int, data: DealerUpdate):
    dealer = db.query(Dealer).filter(Dealer.id == dealer_id).first()
    if not dealer:
        return None
    for key, value in data.model_dump().items():
        setattr(dealer, key, value)
    db.commit()
    db.refresh(dealer)
    return dealer


def delete_dealer(db: Session, dealer_id: int):
    dealer = db.query(Dealer).filter(Dealer.id == dealer_id).first()
    if not dealer:
        return None
    db.delete(dealer)
    db.commit()
    return dealer


# ---- Cars ----

def get_cars(db: Session):
    return db.query(Car).all()


def get_car(db: Session, car_id: int):
    return db.query(Car).filter(Car.id == car_id).first()


def create_car(db: Session, data: CarCreate):
    car = Car(**data.model_dump())
    db.add(car)
    db.commit()
    db.refresh(car)
    return car


def update_car(db: Session, car_id: int, data: CarUpdate):
    car = db.query(Car).filter(Car.id == car_id).first()
    if not car:
        return None
    for key, value in data.model_dump().items():
        setattr(car, key, value)
    db.commit()
    db.refresh(car)
    return car


def delete_car(db: Session, car_id: int):
    car = db.query(Car).filter(Car.id == car_id).first()
    if not car:
        return None
    db.delete(car)
    db.commit()
    return car
