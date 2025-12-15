import streamlit as st
import requests

# ------------------- CONFIG -------------------
API_URL = "http://localhost:8000"  # URL where FastAPI is running



st.set_page_config(page_title="Vehicle Management System", layout="wide")

st.title("🚗 Vehicle Management System")
st.markdown("A simple app to manage vehicles with **FastAPI + Supabase + Streamlit**")

# ------------------- SIDEBAR NAV -------------------
st.sidebar.title("Navigation")
page = st.sidebar.radio("Go to:", ["View Vehicles", "Add Vehicle", "Update Vehicle", "Delete Vehicle"])

# ------------------- VIEW VEHICLES -------------------
if page == "View Vehicles":
    st.subheader("📋 All Vehicles")

    try:
        response = requests.get(f"{API_URL}/vehicles")
        if response.status_code == 200:
            vehicles = response.json()
            if vehicles:
                for v in vehicles:
                    with st.expander(f"{v['vehicle_number']} ({v['vehicle_type']})"):
                        st.write(f"**Manufacturer:** {v['manufacturer']}")
                        st.write(f"**Year of Manufacture:** {v['year_of_manufacture']}")
                        st.write(f"**Date of Registration:** {v['date_of_registration']}")
                        st.write(f"**Vehicle ID:** {v['vehicle_id']}")
            else:
                st.info("No vehicles found.")
        else:
            st.error("Failed to fetch vehicles.")
    except Exception as e:
        st.error(f"Error fetching data: {e}")

# ------------------- ADD VEHICLE -------------------
elif page == "Add Vehicle":
    st.subheader("➕ Add a New Vehicle")

    with st.form("add_vehicle_form"):
        vehicle_number = st.text_input("Vehicle Number")
        vehicle_type = st.text_input("Vehicle Type")
        manufacturer = st.text_input("Manufacturer")
        year_of_manufacture = st.number_input("Year of Manufacture", min_value=1900, max_value=2100, step=1)
        date_of_registration = st.date_input("Date of Registration")

        submitted = st.form_submit_button("Add Vehicle")

        if submitted:
            data = {
                "vehicle_number": vehicle_number,
                "vehicle_type": vehicle_type,
                "manufacturer": manufacturer,
                "year_of_manufacture": year_of_manufacture,
                "date_of_registration": str(date_of_registration)
            }

            response = requests.post(f"{API_URL}/vehicles", json=data)
            if response.status_code == 200:
                st.success("✅ Vehicle added successfully!")
            else:
                st.error(f"❌ Failed to add vehicle: {response.text}")

# ------------------- UPDATE VEHICLE -------------------
elif page == "Update Vehicle":
    st.subheader("🛠️ Update Vehicle Details")

    vehicle_id = st.number_input("Enter Vehicle ID to Update", min_value=1, step=1)

    with st.form("update_form"):
        new_vehicle_number = st.text_input("New Vehicle Number (leave blank to skip)")
        new_vehicle_type = st.text_input("New Vehicle Type (leave blank to skip)")
        new_manufacturer = st.text_input("New Manufacturer (leave blank to skip)")
        new_year = st.number_input("New Year of Manufacture (0 to skip)", min_value=0, max_value=2100, step=1)
        new_date = st.date_input("New Date of Registration (optional)")

        update_btn = st.form_submit_button("Update Vehicle")

        if update_btn:
            updates = {}
            if new_vehicle_number:
                updates["vehicle_number"] = new_vehicle_number
            if new_vehicle_type:
                updates["vehicle_type"] = new_vehicle_type
            if new_manufacturer:
                updates["manufacturer"] = new_manufacturer
            if new_year != 0:
                updates["year_of_manufacture"] = new_year
            if new_date:
                updates["date_of_registration"] = str(new_date)

            if not updates:
                st.warning("No fields to update.")
            else:
                response = requests.put(f"{API_URL}/vehicles/{vehicle_id}", json={"updates": updates})
                if response.status_code == 200:
                    st.success("✅ Vehicle updated successfully!")
                else:
                    st.error(f"❌ Failed to update vehicle: {response.text}")

# ------------------- DELETE VEHICLE -------------------
elif page == "Delete Vehicle":
    st.subheader("🗑️ Delete a Vehicle")

    vehicle_id = st.number_input("Enter Vehicle ID to Delete", min_value=1, step=1)
    if st.button("Delete Vehicle"):
        response = requests.delete(f"{API_URL}/vehicles/{vehicle_id}")
        if response.status_code == 200:
            st.success("✅ Vehicle deleted successfully!")
        else:
            st.error(f"❌ Failed to delete vehicle: {response.text}")
