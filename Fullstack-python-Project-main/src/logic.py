#src/logic.py
from src.db import DatabaseManager

class VehicleManager:
    """
    Acts as a bridge between frontend (Streamlit / FastAPI) and the database.
    Handles all business logic before calling database operations for vehicles.
    """

    def __init__(self):
        # Create a database manager instance
        self.db = DatabaseManager()

    # --- CREATE ---
    def add_vehicle(self, vehicle_number, vehicle_type, manufacturer, year_of_manufacture, date_of_registration):
        """
        Add a new vehicle to the database.
        Return the success message if the vehicle is added.
        """
        if not vehicle_number or not vehicle_type:
            return {"Success": False, "Message": "vehicle Name and vehicle_type are required"}

        result = self.db.create_vehicle(vehicle_number, vehicle_type, manufacturer, year_of_manufacture, date_of_registration)

        if result.get("Success", True):
            return {"Success": True, "Message": "vehicle added successfully!"}
        else:
            return {"Success": False, "Message": f"Error: {result.get('Message', 'Unknown error')}"}

    # --- READ ---
    def get_vehicles(self):
        """
        Get all the vehicles from the database.
        """
        return self.db.get_all_vehicles()

    def get_vehicle(self, vehicle_id):
        """
        Get a single vehicle by ID.
        """
        if not vehicle_id:
            return {"Success": False, "Message": "vehicle ID is required"}

        result = self.db.get_vehicle_by_id(vehicle_id)
        if result:
            return {"Success": True, "Data": result}
        else:
            return {"Success": False, "Message": "vehicle not found"}

    # --- UPDATE ---
    def update_vehicle(self, vehicle_id, updates: dict):
        """
        Update fields of an vehicle by ID.
        """
        if not vehicle_id or not updates:
            return {"Success": False, "Message": "vehicle ID and updates are required"}

        result = self.db.update_vehicle(vehicle_id, updates)
        if result.get("Success", True):
            return {"Success": True, "Message": "vehicle updated successfully!"}
        else:
            return {"Success": False, "Message": f"Error: {result.get('Message', 'Unknown error')}"}

    # --- DELETE ---
    def delete_vehicle(self, vehicle_id):
        """
        Delete the vehicle from the database.
        """
        result = self.db.delete_vehicle(vehicle_id)
        if result.get("Success", True):
            return {"Success": True, "Message": "vehicle deleted successfully"}
        else:
            return {"Success": False, "Message": f"Error: {result.get('Message', 'Unknown error')}"}