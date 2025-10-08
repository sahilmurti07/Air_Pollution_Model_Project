import streamlit as st
import joblib
import numpy as np

# --- App Setup ---
st.set_page_config(page_title="Air Pollution Forecast", layout="centered")
st.title("🌫️ Air Pollution Forecast App")
st.write("Enter all 9 pollution parameters below to predict the AQI.")

# --- Load model ---
model = joblib.load("model/air_pollution_model.pkl")

# --- Input fields ---
st.sidebar.header("🧾 Input Features")

# Replace these 9 feature names with the *exact columns* used in training
pm25 = st.sidebar.number_input("PM2.5", min_value=0.0, max_value=1000.0, value=40.0)
pm10 = st.sidebar.number_input("PM10", min_value=0.0, max_value=1000.0, value=60.0)
no = st.sidebar.number_input("NO", min_value=0.0, max_value=500.0, value=20.0)
no2 = st.sidebar.number_input("NO2", min_value=0.0, max_value=500.0, value=30.0)
nox = st.sidebar.number_input("NOx", min_value=0.0, max_value=500.0, value=25.0)
nh3 = st.sidebar.number_input("NH3", min_value=0.0, max_value=100.0, value=5.0)
co = st.sidebar.number_input("CO", min_value=0.0, max_value=50.0, value=1.0)
so2 = st.sidebar.number_input("SO2", min_value=0.0, max_value=500.0, value=15.0)
o3 = st.sidebar.number_input("O3", min_value=0.0, max_value=500.0, value=40.0)


# --- Predict Button ---
if st.button("🔍 Predict AQI"):
    try:
        # Combine all 9 features
        features = np.array([pm25, pm10, no, no2, nox,nh3, co, so2, o3]).reshape(1, -1)

        # Make prediction
        prediction = model.predict(features)[0]

        # Show result
        st.success(f"✅ Predicted AQI: {prediction:.2f}")

        # AQI guide
        st.markdown("""
        ---
        #### AQI Categories:
        - 0–50: Good 🟢  
        - 51–100: Moderate 🟡  
        - 101–200: Unhealthy for Sensitive Groups 🟠  
        - 201–300: Unhealthy 🔴  
        - 301–400: Very Unhealthy 🟣  
        - 401–500: Hazardous ⚫  
        """)

    except Exception as e:
        st.error(f"❌ Error: {e}")
