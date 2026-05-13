from database import engine
from models import Base, Ticket

print("Creating database tables...")
Base.metadata.create_all(bind=engine)
print("Done.")
