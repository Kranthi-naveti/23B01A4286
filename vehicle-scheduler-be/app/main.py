from fastapi import FastAPI
from logger import Log
from app.services.scheduler_service import get_depots
from app.services.scheduler_service import get_vehicles
app = FastAPI(
    title="Vehicle Maintenance Scheduler"
)
Log(
    "backend",
    "info",
    "route",
    "Fetching depots"
)
@app.get("/")
def home():
    return {"message": "Vehicle Scheduler API Running"}
@app.get("/depots")
def depots():
    return get_depots()
@app.get("/vehicles")
def vehicles():
    return get_vehicles()
from app.services.scheduler_service import generate_schedule

@app.get("/schedule")
def schedule():

    return generate_schedule()