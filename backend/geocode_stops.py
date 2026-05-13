from geopy.geocoders import Nominatim
from sqlalchemy.orm import Session
from database import engine
from models import Stop
import time

geolocator = Nominatim(user_agent="mangalore-bus-app")

db = Session(bind=engine)

stops = db.query(Stop).filter(
    Stop.latitude == None,
    Stop.longitude == None
).all()

for stop in stops:
    try:
        location = geolocator.geocode(f"{stop.stop_name} bus stand, near Mangalore, karnataka, India")
        if location:
            stop.latitude = location.latitude
            stop.longitude = location.longitude
            print(f"✅ {stop.stop_name}: {location.latitude}, {location.longitude}")
        else:
            print(f"❌ Not found: {stop.stop_name}")

        time.sleep(1)  # IMPORTANT: respect rate limit

    except Exception as e:
        print(f"⚠️ Error for {stop.stop_name}: {e}")

db.commit()
db.close()
