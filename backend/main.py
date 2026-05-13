from fastapi import FastAPI, Depends, Query
from sqlalchemy.orm import Session
from sqlalchemy import func
from database import SessionLocal, get_db
from models import Bus, Stop, Route, Ticket
from fastapi.middleware.cors import CORSMiddleware
from schemas import TicketCreate


app = FastAPI(title="Mangalore Bus Finder API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow all during development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/")
def root():
    return {"message": "Mangalore Bus Finder API is running"}


# 🔹 Get all bus stops
@app.get("/stops")
def get_stops(db: Session = Depends(get_db)):
    stops = db.query(Stop).order_by(Stop.stop_name).all()
    return stops


# 🔹 Get all buses
@app.get("/buses")
def get_buses(db: Session = Depends(get_db)):
    buses = db.query(Bus).order_by(Bus.bus_number).all()
    return buses


# 🔹 Get full route of a bus
@app.get("/bus/{bus_number}/route")
def get_bus_route(bus_number: str, db: Session = Depends(get_db)):
    bus = db.query(Bus).filter(Bus.bus_number == bus_number).first()
    if not bus:
        return {"error": "Bus not found"}

    route = (
        db.query(Stop.stop_name)
        .join(Route, Stop.id == Route.stop_id)
        .filter(Route.bus_id == bus.id)
        .order_by(Route.stop_order)
        .all()
    )

    return {
        "bus_number": bus_number,
        "route": [r[0] for r in route]
    }


def build_graph(db: Session):
    graph = {}

    routes = (
        db.query(Route, Stop.stop_name, Bus.bus_number)
        .join(Stop, Route.stop_id == Stop.id)
        .join(Bus, Route.bus_id == Bus.id)
        .order_by(Route.bus_id, Route.stop_order)
        .all()
    )

    prev = {}

    for route, stop_name, bus_number in routes:
        if route.bus_id not in prev:
            prev[route.bus_id] = stop_name
            continue

        prev_stop = prev[route.bus_id]

        # ✅ forward edge
        graph.setdefault(prev_stop, []).append({
            "to": stop_name,
            "bus": bus_number
        })

        # ✅ reverse edge (return trip)
        graph.setdefault(stop_name, []).append({
            "to": prev_stop,
            "bus": bus_number
        })

        prev[route.bus_id] = stop_name

    return graph


from collections import deque


def bfs_route(graph, source, destination):
    queue = deque()
    visited = set()

    # state: (current_stop, path_so_far, current_bus)
    queue.append((source, [], None))
    visited.add((source, None))

    while queue:
        stop, path, current_bus = queue.popleft()

        if stop == destination:
            return path

        for edge in graph.get(stop, []):
            next_stop = edge["to"]
            bus = edge["bus"]

            # allow bus change
            state = (next_stop, bus)

            if state in visited:
                continue

            visited.add(state)

            new_path = path + [{
                "from": stop,
                "to": next_stop,
                "bus": bus
            }]

            queue.append((next_stop, new_path, bus))

    return None


# 🔹 Find buses between two stops
@app.get("/routes/graph")
def find_route_graph(
    source: str,
    destination: str,
    db: Session = Depends(get_db)
):
    graph = build_graph(db)

    # Try forward direction
    path = bfs_route(graph, source, destination)
    reverse = False

    # 🔁 Try return direction if not found
    if not path:
        path = bfs_route(graph, destination, source)
        reverse = True

    if not path:
        return {"message": "No route found"}

    # 🔄 Reverse steps if return trip
    if reverse:
        path = [
            {
                "from": step["to"],
                "to": step["from"],
                "bus": step["bus"]
            }
            for step in reversed(path)
        ]

    return {
        "source": source,
        "destination": destination,
        "steps": path,
        "transfers": len(set(step["bus"] for step in path)) - 1
    }


@app.get("/stops/coords")
def get_stop_coords(db: Session = Depends(get_db)):
    stops = db.query(Stop).filter(
        Stop.latitude.isnot(None),
        Stop.longitude.isnot(None)
    ).all()

    return [
        {
            "name": s.stop_name,
            "lat": s.latitude,
            "lng": s.longitude
        }
        for s in stops
    ]

@app.get("/stops/search")
def search_stops(q: str, db: Session = Depends(get_db)):
    stops = (
        db.query(Stop.stop_name)
        .filter(Stop.stop_name.ilike(f"%{q}%"))
        .order_by(Stop.stop_name)
        .limit(10)
        .all()
    )

    return [s[0] for s in stops]


@app.get("/routes/all")
def get_all_routes(db: Session = Depends(get_db)):
    buses = db.query(Bus).order_by(Bus.bus_number).all()

    result = []

    for bus in buses:
        stops = (
            db.query(Stop.stop_name)
            .join(Route, Route.stop_id == Stop.id)
            .filter(Route.bus_id == bus.id)
            .order_by(Route.stop_order)
            .all()
        )

        result.append({
            "bus_number": bus.bus_number,
            "stops": [s[0] for s in stops]
        })

    return result


from models import Ticket

from schemas import TicketCreate

@app.post("/tickets/create")
def create_ticket(ticket: TicketCreate, db: Session = Depends(get_db)):
    new_ticket = Ticket(
        user_id=ticket.user_id,
        bus=ticket.bus,
        source=ticket.source,
        destination=ticket.destination,
        fare=ticket.fare,
        status="CONFIRMED"
    )

    db.add(new_ticket)
    db.commit()
    db.refresh(new_ticket)

    return {
        "message": "Ticket created successfully",
        "ticket_id": new_ticket.id
    }

@app.get("/tickets/my")
def get_my_tickets(user_id: int, db: Session = Depends(get_db)):
    tickets = db.query(Ticket).filter(Ticket.user_id == user_id).all()

    return [
        {
            "id": t.id,
            "bus": t.bus,
            "from": t.source,
            "to": t.destination,
            "fare": t.fare,
            "status": t.status
        }
        for t in tickets
    ]

@app.post("/tickets/cancel")
def cancel_ticket(ticket_id: int, user_id: int, db: Session = Depends(get_db)):
    ticket = (
        db.query(Ticket)
        .filter(Ticket.id == ticket_id, Ticket.user_id == user_id)
        .first()
    )

    if not ticket:
        return {"error": "Ticket not found"}

    if ticket.status == "CANCELLED":
        return {"error": "Ticket already cancelled"}

    ticket.status = "CANCELLED"
    db.commit()

    return {"message": "Ticket cancelled successfully"}
