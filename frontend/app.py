import streamlit as st
import requests
import pandas as pd
import tempfile
import folium
from streamlit_folium import st_folium

API_BASE_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="Circular Waste Management", layout="wide")

def citizen_view():
    st.title("Citizen Waste Reporting")
    st.markdown("Upload a photo of your waste to get it classified and earn points!")

    with st.form("waste_form"):
        image_file = st.file_uploader("Upload Image", type=["jpg", "png", "jpeg"])
        quantity = st.number_input("Estimated Quantity (kg)", min_value=0.1, value=1.0)
        col1, col2 = st.columns(2)
        with col1:
            lat = st.number_input("Latitude", value=19.0760)
        with col2:
            lon = st.number_input("Longitude", value=72.8777)
        
        submitted = st.form_submit_button("Submit Report")

        if submitted and image_file:
            with st.spinner("Classifying and submitting..."):
                with tempfile.NamedTemporaryFile(delete=False, suffix=".jpg") as tmp:
                    tmp.write(image_file.getvalue())
                    tmp_path = tmp.name

                files = {"image": (image_file.name, open(tmp_path, "rb"), "image/jpeg")}
                data = {
                    "user_id": 1,
                    "quantity": quantity,
                    "location_lat": lat,
                    "location_lon": lon
                }
                
                try:
                    response = requests.post(f"{API_BASE_URL}/report-waste", data=data, files=files)
                    if response.status_code == 200:
                        res_data = response.json()
                        st.success("Waste reported successfully!")
                        st.info(f"Predicted Type: **{res_data['predicted_type']}**")
                        st.info(f"Target Facility: **{res_data['facility']}**")
                        st.success(f"You earned **{res_data['points_earned']}** points!")
                    else:
                        st.error("Failed to report waste.")
                except Exception as e:
                    st.error(f"Could not connect to backend: {e}")

def admin_view():
    st.title("Admin Dashboard")
    
    try:
        response = requests.get(f"{API_BASE_URL}/dashboard-data")
        pred_res = requests.get(f"{API_BASE_URL}/predictions")
        
        if response.status_code == 200:
            data = response.json()
            col1, col2, col3, col4 = st.columns(4)
            col1.metric("Total Reports", data["total_reports"])
            col2.metric("Area Status", data["area_status"])
            
            if pred_res.status_code == 200:
                pred_data = pred_res.json()
                col3.metric("Expected Demand (Tmrw)", f"{pred_data['expected_demand_kg']:.1f} kg")
            
            st.subheader("Waste Breakdown")
            breakdown = data["breakdown"]
            st.bar_chart(pd.DataFrame.from_dict(breakdown, orient='index', columns=['Count']))
            
            st.subheader("Waste Map")
            locations = data["locations"]
            if locations:
                df = pd.DataFrame(locations)
                m = folium.Map(location=[df['lat'].mean(), df['lon'].mean()], zoom_start=11)
                
                colors = {"Wet": "green", "Dry": "blue", "Recyclable": "orange", "Hazardous": "red"}
                for idx, row in df.iterrows():
                    folium.Marker(
                        [row['lat'], row['lon']], 
                        popup=row['type'],
                        icon=folium.Icon(color=colors.get(row['type'], 'gray'))
                    ).add_to(m)
                
                st_folium(m, width=800, height=400)
            else:
                st.info("No reports yet.")
                
    except Exception as e:
        st.error(f"Could not connect to backend: {e}")

def driver_view():
    st.title("Driver Route Optimization")
    st.markdown("Optimal path to collect reported waste.")
    
    if st.button("Generate Routes"):
        try:
            response = requests.get(f"{API_BASE_URL}/routes")
            if response.status_code == 200:
                data = response.json()
                route = data.get("optimized_route", [])
                if route:
                    st.write("### Route Plan")
                    df = pd.DataFrame(route)
                    st.dataframe(df)
                    
                    st.write("### Map")
                    m = folium.Map(location=[df['lat'].mean(), df['lon'].mean()], zoom_start=12)
                    coords = []
                    for idx, row in df.iterrows():
                        coords.append([row['lat'], row['lon']])
                        folium.Marker(
                            [row['lat'], row['lon']], 
                            popup=f"Stop {idx+1}: {row['type']}",
                            icon=folium.Icon(color="red", icon="info-sign")
                        ).add_to(m)
                    
                    folium.PolyLine(coords, color="blue", weight=2.5, opacity=1).add_to(m)
                    st_folium(m, width=800, height=400)
                    
                else:
                    st.info("No tasks available.")
        except Exception as e:
            st.error(f"Could not connect to backend: {e}")

st.sidebar.title("Navigation")
view = st.sidebar.radio("Go to", ["Citizen View", "Admin Dashboard", "Driver View"])

if view == "Citizen View":
    citizen_view()
elif view == "Admin Dashboard":
    admin_view()
elif view == "Driver View":
    driver_view()
