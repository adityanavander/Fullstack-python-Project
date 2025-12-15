# Frontend ---> API ---> logic ---> db ---> Response
# api/main.py

import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from src.logic import VehicleManager


# ------------------------------- App Setup -------------------------------
app = FastAPI(
    title="Vehicle Management system",
    version="1.0"
)

# Allow frontend (Streamlit / React) to call the API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow all origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create an VehicleManager instance (business logic)
vehicle_manager = VehicleManager()

# ------------------------- Data Models -------------------------
class VehicleCreate(BaseModel):
    """
    Schema for creating an vehicle
    """
    vehicle_number: str = None
    vehicle_type: str = None
    manufacturer: str 
    year_of_manufacture: int
    date_of_registration: str

class VehicleUpdate(BaseModel):
    """
    Schema for updating an vehicle
    """
    updates: dict

# ------------------------- Endpoints -------------------------
@app.get("/")
def home():
    """
    Check if the API is running
    """
    return {"message": "vehicle management system API is running!"}

@app.get("/vehicles")
def get_vehicles():
    """
    Get all vehicles
    """
    return vehicle_manager.get_vehicles()

@app.get("/vehicles/{vehicle_id}")
def get_vehicle(vehicle_id: int):
    """
    Get a single vehicle by ID
    """
    result = vehicle_manager.get_vehicle(vehicle_id)
    if not result.get("Success"):
        raise HTTPException(status_code=404, detail=result.get("Message"))
    return result

@app.post("/vehicles")
def create_vehicle(vehicle: VehicleCreate):
    """
    Create a new vehicle
    """
    result = vehicle_manager.add_vehicle(
        vehicle.vehicle_number,
        vehicle.vehicle_type,
        vehicle.manufacturer,
        vehicle.year_of_manufacture,
        vehicle.date_of_registration
    )
    if not result.get("Success"):
        raise HTTPException(status_code=400, detail=result.get("Message"))
    return result

@app.put("/vehicles/{vehicle_id}")
def update_vehicle(vehicle_id: int, vehicle: VehicleUpdate):
    """
    Update fields of an vehicle
    """
    result = vehicle_manager.update_vehicle(vehicle_id, vehicle.updates)
    if not result.get("Success"):
        raise HTTPException(status_code=400, detail=result.get("Message"))
    return result

@app.delete("/vehicles/{vehicle_id}")
def delete_vehicle(vehicle_id: int):
    """
    Delete an vehicle
    """
    result = vehicle_manager.delete_vehicle(vehicle_id)
    if not result.get("Success"):
        raise HTTPException(status_code=400, detail=result.get("Message"))
    return result


# --- Run ---
if __name__ == "__main__":
    import uvicorn
    import os
    PORT = int(os.environ.get("PORT", 8000))  # <-- This gets Render's dynamic port
    uvicorn.run(app, host="0.0.0.0", port=PORT)  # <-- pass 'app' directly