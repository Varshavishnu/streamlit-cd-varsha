import streamlit as st

st.set_page_config(page_title="Temperature Predictor", layout="centered")

st.title("🌡️ Temperature Prediction App")
st.write("Enter temperature in Celsius to convert it to Fahrenheit.")

# User Input
celsius = st.number_input("Enter Temperature (°C):", value=0.0)

# Convert
fahrenheit = (celsius * 9/5) + 32

st.subheader("Result")
st.success(f"The Predicted Temperature in Fahrenheit is: {fahrenheit:.2f} °F")

st.write("---")
st.write("Developed using Jenkins CI/CD Pipeline 🚀")
