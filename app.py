import streamlit as st
import numpy as np
import pickle

# Load the saved model
model = pickle.load(open("Calories_Burnt_Prediction.sav", "rb"))

st.title("Calories Burnt Prediction")

st.write("Enter the details below:")

gender = st.selectbox("Gender", ["Male", "Female"])
age = st.number_input("Age", min_value=1, max_value=100, value=25)
height = st.number_input("Height (cm)", min_value=50.0, max_value=250.0, value=170.0)
weight = st.number_input("Weight (kg)", min_value=10.0, max_value=300.0, value=70.0)
duration = st.number_input("Duration (minutes)", min_value=1.0, value=30.0)
heart_rate = st.number_input("Heart Rate", min_value=40.0, value=100.0)
body_temp = st.number_input("Body Temperature (°C)", min_value=30.0, max_value=45.0, value=37.0)

# Encode Gender (Male=0, Female=1)
gender = 0 if gender == "Male" else 1

if st.button("Predict Calories Burnt"):
    input_data = np.array([[gender, age, height, weight, duration, heart_rate, body_temp]])

    prediction = model.predict(input_data)

    st.success(f"Estimated Calories Burnt: {prediction[0]:.2f}")