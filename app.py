"""
TaxiFare API
"""

import datetime
import requests
import streamlit as st

#API_URL ="http://127.0.0.1:8001/predict"
API_URL =  "https://taxifare-api-429570139410.europe-west1.run.app/predict"

st.title("TaxiFare")

"""User input"""
# 1. User inputs
pickup_date = st.date_input("Pickup date", value=datetime.date(2013, 7, 6))
pickup_time = st.time_input("Pickup time", value=datetime.time(17, 18))
pickup_longitude = st.number_input("Pickup longitude", value=-73.950655, format="%.6f")
pickup_latitude = st.number_input("Pickup latitude", value=40.783282, format="%.6f")
dropoff_longitude = st.number_input("Dropoff longitude", value=-73.984365, format="%.6f")
dropoff_latitude = st.number_input("Dropoff latitude", value=40.769802, format="%.6f")
passenger_count = st.number_input("Passenger count", min_value=1, max_value=8, value=1, step=1)



# 2. Call the API when the button is clicked
if st.button("Predict fare"):
    params = {
        "pickup_datetime": f"{pickup_date} {pickup_time} UTC",
        "pickup_longitude": pickup_longitude,
        "pickup_latitude": pickup_latitude,
        "dropoff_longitude": dropoff_longitude,
        "dropoff_latitude": dropoff_latitude,
        "passenger_count": passenger_count,
    }
    response = requests.get(API_URL, params=params)

 # 3. Prediction
    if response.status_code == 200:
        fare = response.json()["fare"]
        st.success(f"Predicted fare: {fare:.2f} USD")
    else:
        st.error(f"API error {response.status_code}: {response.text}")
