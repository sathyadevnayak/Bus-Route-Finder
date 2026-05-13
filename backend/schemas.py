from pydantic import BaseModel

class TicketCreate(BaseModel):
    user_id: int
    bus: str
    source: str
    destination: str
    fare: int
