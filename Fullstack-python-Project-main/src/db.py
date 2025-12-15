#src/db.py 
import os
from supabase import create_client
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")

supabase = create_client(url, key)

class DatabaseManager:
    """
    Handles all database operations with Supabase.
    """

    # CREATE
    def create_vehicle(self, vehicle_number, vehicle_type, manufacturer, year_of_manufacture, date_of_registration):
        try:
            response = supabase.table("vehicles").insert({
                "vehicle_number": vehicle_number,
                "vehicle_type": vehicle_type,
                "manufacturer": manufacturer,
                "year_of_manufacture": year_of_manufacture,
                "date_of_registration": date_of_registration
            }).execute()
            return {"Success": True, "Data": response.data}
        except Exception as e:
            return {"Success": False, "Message": str(e)}

    # READ ALL
    def get_all_vehicles(self):
        try:
            response = supabase.table("vehicles").select("*").order("year_of_manufacture", desc=True).execute()
            return response.data
        except Exception as e:
            return {"Success": False, "Message": str(e)}

    # READ ONE
    def get_vehicle_by_id(self, vehicle_id: int):
        try:
            response = supabase.table("vehicles").select("*").eq("vehicle_id", vehicle_id).execute()
            return response.data
        except Exception as e:
            return {"Success": False, "Message": str(e)}

    # UPDATE
    def update_vehicle(self, vehicle_id: int, updates: dict):
        try:
            response = supabase.table("vehicles").update(updates).eq("vehicle_id", vehicle_id).execute()
            return {"Success": True, "Data": response.data}
        except Exception as e:
            return {"Success": False, "Message": str(e)}

    # DELETE
    def delete_vehicle(self, vehicle_id: int):
        try:
            response = supabase.table("vehicles").delete().eq("vehicle_id", vehicle_id).execute()
            return {"Success": True, "Data": response.data}
        except Exception as e:
            return {"Success": False, "Message": str(e)}