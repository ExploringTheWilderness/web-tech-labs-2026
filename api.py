import os
from typing import List
from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session

import crud
from schemas import (
    CarCreate, CarUpdate, CarResponse,
    DealerCreate, DealerUpdate, DealerResponse,
)
from event_decorator import car_event

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "cars_dealers.db")

engine = create_engine(f"sqlite:///{DB_PATH}", connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine)

app = FastAPI(title="Cars & Dealers API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/static", StaticFiles(directory=BASE_DIR), name="static")


@app.get("/", include_in_schema=False)
def serve_frontend():
    return FileResponse(os.path.join(BASE_DIR, "index.html"))


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ---- Dealers ----

@app.get("/dealers", response_model=List[DealerResponse])
def read_dealers(db: Session = Depends(get_db)):
    return crud.get_dealers(db)


@app.get("/dealers/{dealer_id}", response_model=DealerResponse)
def read_dealer(dealer_id: int, db: Session = Depends(get_db)):
    dealer = crud.get_dealer(db, dealer_id)
    if not dealer:
        raise HTTPException(status_code=404, detail="Dealer not found")
    return dealer


@app.post("/dealers", response_model=DealerResponse, status_code=201)
def create_dealer(data: DealerCreate, db: Session = Depends(get_db)):
    return crud.create_dealer(db, data)


@app.put("/dealers/{dealer_id}", response_model=DealerResponse)
def update_dealer(dealer_id: int, data: DealerUpdate, db: Session = Depends(get_db)):
    dealer = crud.update_dealer(db, dealer_id, data)
    if not dealer:
        raise HTTPException(status_code=404, detail="Dealer not found")
    return dealer


@app.delete("/dealers/{dealer_id}", response_model=DealerResponse)
def delete_dealer(dealer_id: int, db: Session = Depends(get_db)):
    dealer = crud.delete_dealer(db, dealer_id)
    if not dealer:
        raise HTTPException(status_code=404, detail="Dealer not found")
    return dealer


# ---- Cars ----

@app.get("/cars", response_model=List[CarResponse])
def read_cars(db: Session = Depends(get_db)):
    return crud.get_cars(db)


@app.get("/cars/{car_id}", response_model=CarResponse)
def read_car(car_id: int, db: Session = Depends(get_db)):
    car = crud.get_car(db, car_id)
    if not car:
        raise HTTPException(status_code=404, detail="Car not found")
    return car


@app.post("/cars", response_model=CarResponse, status_code=201)
@car_event("car_created")
def create_car(data: CarCreate, db: Session = Depends(get_db)):
    return crud.create_car(db, data)


@app.put("/cars/{car_id}", response_model=CarResponse)
@car_event("car_updated")
def update_car(car_id: int, data: CarUpdate, db: Session = Depends(get_db)):
    car = crud.update_car(db, car_id, data)
    if not car:
        raise HTTPException(status_code=404, detail="Car not found")
    return car


@app.delete("/cars/{car_id}", response_model=CarResponse)
@car_event("car_deleted")
def delete_car(car_id: int, db: Session = Depends(get_db)):
    car = crud.delete_car(db, car_id)
    if not car:
        raise HTTPException(status_code=404, detail="Car not found")
    return car
