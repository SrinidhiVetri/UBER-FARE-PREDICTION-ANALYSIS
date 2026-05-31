import streamlit as st
from streamlit_option_menu import option_menu
import pandas as pd
import numpy as np
import pickle

# -----------------------------
# Load trained model
# -----------------------------
model = pickle.load(open("uber_fare_model.pkl", "rb"))

# If you saved feature columns (HIGHLY recommended)
# feature_columns = pickle.load(open("features.pkl", "rb"))

st.set_page_config(page_title="Uber Fare Predictor", layout="centered")

st.title("🚕 Uber Fare Prediction App")

with st.sidebar:
    
    select=option_menu("Main Menu",["HOME","PREDICTION","ABOUT"])

if select =="HOME":
    st.subheader("Welcome to the Uber Fare Prediction App!")
    st.write("""
        This app allows you to estimate the fare for an Uber ride based on various features such as distance, number of passengers, time of day, and more.
        
        To get started, simply navigate to the "PREDICTION" tab and input the required details about your trip. Once you click the "Predict Fare" button, you'll receive an estimated fare based on our trained machine learning model.
        
        Feel free to explore different combinations of features to see how they affect the predicted fare. If you have any questions or feedback, please don't hesitate to reach out!
    """)
elif select =="PREDICTION":
    st.write("Enter trip details below to estimate fare")

    # -----------------------------
    # INPUT SECTION
    # -----------------------------

    distance = st.number_input("Distance (km)", min_value=0.0, step=0.1)
    passengers = st.number_input("Passengers", min_value=1, step=1)

    hour = st.number_input("Hour of Day (0-23)", min_value=0, max_value=23, step=1)
    day = st.number_input("Day of Month", min_value=1, max_value=31, step=1)
    month = st.number_input("Month", min_value=1, max_value=12, step=1)
    year = st.number_input("Year", value=2023)

    # Example extra engineered features (adjust based on your model)
    is_weekend = st.selectbox("Is Weekend?", [0, 1])
    is_night = st.selectbox("Is Night Ride?", [0, 1])
    traffic_level = st.selectbox("Traffic Level (0=Low,1=Med,2=High)", [0, 1, 2])
    weather = st.selectbox("Weather (0=Clear,1=Rain,2=Fog)", [0, 1, 2])
    surge = st.number_input("Surge Multiplier", value=1.0, step=0.1)

    # -----------------------------
    # PREDICTION BUTTON
    # -----------------------------
    if st.button("Predict Fare"):

        # IMPORTANT: order must match training features (16 columns in your case)
        input_data = np.array([[
            distance,
            passengers,
            hour,
            day,
            month,
            year,
            is_weekend,
            is_night,
            traffic_level,
            weather,
            surge,
            0, 0, 0, 0, 0   # placeholder extra features (REMOVE if not needed)
        ]])

        prediction = model.predict(input_data)

        st.success(f"💰 Estimated Fare: ${prediction[0]:.2f}")

elif select =="ABOUT":
    st.subheader("About This App")
    st.write("""
        This Uber Fare Prediction App was developed using Streamlit and a machine learning model trained on historical Uber trip data. The model takes into account various features of the trip to provide an estimated fare.
        
        The app is designed to be user-friendly and accessible, allowing anyone to quickly estimate their Uber fare based on their trip details. Whether you're a rider looking to budget for your next trip or a developer interested in how machine learning can be applied to real-world problems, this app has something for you!
        
        If you're interested in the technical details or want to contribute, feel free to check out the GitHub repository linked below.
    """)