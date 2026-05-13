import csv
from database import engine, SessionLocal
from models import Base, Bus, Stop, Route

# Create tables
Base.metadata.create_all(bind=engine)

db = SessionLocal()

stop_cache = {}

with open("routes.csv", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        # Insert bus
        bus = Bus(bus_number=row["bus_number"])
        db.add(bus)
        db.commit()
        db.refresh(bus)

        # Split route into stops
        stops = [s.strip() for s in row["route"].split("–")]

        for order, stop_name in enumerate(stops):
            if stop_name not in stop_cache:
                stop = Stop(stop_name=stop_name)
                db.add(stop)
                db.commit()
                db.refresh(stop)
                stop_cache[stop_name] = stop.id

            route = Route(
                bus_id=bus.id,
                stop_id=stop_cache[stop_name],
                stop_order=order
            )
            db.add(route)

        db.commit()

db.close()
print("✅ Database created and data imported successfully.")
