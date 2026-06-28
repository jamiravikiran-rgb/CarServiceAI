from sqlalchemy import Column, column, Integer, String, Float, DateTime

from backend.app.database.database import Base

class Car(Base):
    __tablename__ = "cars"

    id = Column(Integer, primary_key=True, index=True)
    brand = Column(String, index=True)
    model = Column(String, index=True)
    year = Column(Integer)
    price = Column(Float)