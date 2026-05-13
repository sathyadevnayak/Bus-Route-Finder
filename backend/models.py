from sqlalchemy import Column, Integer, String, ForeignKey, Float
from database import Base

class Bus(Base):
    __tablename__ = "buses"

    id = Column(Integer, primary_key=True, index=True)
    bus_number = Column(String, unique=True, index=True)


class Stop(Base):
    __tablename__ = "stops"

    id = Column(Integer, primary_key=True, index=True)
    stop_name = Column(String, unique=True, index=True)
    latitude = Column(Float)
    longitude = Column(Float)



class Route(Base):
    __tablename__ = "routes"

    id = Column(Integer, primary_key=True, index=True)
    bus_id = Column(Integer, ForeignKey("buses.id"))
    stop_id = Column(Integer, ForeignKey("stops.id"))
    stop_order = Column(Integer)

class Ticket(Base):
    __tablename__ = "tickets"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, index=True)
    bus = Column(String)
    source = Column(String)
    destination = Column(String)
    fare = Column(Integer)
    status = Column(String)  # CONFIRMED / PENDING