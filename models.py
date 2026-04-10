from sqlalchemy import Column, Integer, Text, Float, ForeignKey
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()


class Dealer(Base):
    __tablename__ = "dealers"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(Text, nullable=False)
    city = Column(Text, nullable=False)
    address = Column(Text, nullable=False)
    area = Column(Text)
    rating = Column(Float)

    cars = relationship("Car", back_populates="dealer")


class Car(Base):
    __tablename__ = "cars"

    id = Column(Integer, primary_key=True, autoincrement=True)
    firm = Column(Text, nullable=False)
    model = Column(Text, nullable=False)
    year = Column(Integer, nullable=False)
    power = Column(Integer, nullable=False)
    color = Column(Text, nullable=False)
    price = Column(Integer, nullable=False)
    dealer_id = Column(Integer, ForeignKey("dealers.id"), nullable=False)

    dealer = relationship("Dealer", back_populates="cars")
