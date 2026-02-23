# ui.py
import streamlit as st
import pandas as pd
import numpy as np
import joblib

# Load trained model and scaler
model = joblib.load("model/failure_model.pkl")
scaler = joblib.load("model/scaler.pkl")

# Page setup
st.set_page_config(page_title="Aircraft Failure Prediction", layout="wide")
st.title("✈️ Aircraft Failure Prediction Dashboard")
st.markdown("""
Upload a CSV file containing aircraft sensor data to predict component remaining life.
The CSV should include numeric sensor readings and a `component_id` column.
""")

# Upload CSV
uploaded_file = st.file_uploader("Upload CSV", type=["csv"])
if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.subheader("Dataset Preview")
    st.dataframe(df.head())

    # Identify sensor columns (all numeric except component_id)
    sensor_cols = [c for c in df.columns if c != "component_id"]
    if len(sensor_cols) == 0:
        st.error("No sensor columns detected. Make sure your CSV has numeric columns besides 'component_id'.")
    else:
        # Scale and predict
        X = df[sensor_cols].values
        X_scaled = scaler.transform(X)
        predictions = model.predict(X_scaled)
        df['Predicted Remaining Life'] = predictions

        # Show predictions table
        st.subheader("Predictions")
        st.dataframe(df[['component_id', 'Predicted Remaining Life']].head(10))

        # Download button
        csv = df.to_csv(index=False).encode('utf-8')
        st.download_button(
            label="Download Predictions CSV",
            data=csv,
            file_name="aircraft_predictions.csv",
            mime="text/csv"
        )

        # Failure distribution chart
        st.subheader("Predicted Remaining Life Distribution")
        st.bar_chart(df['Predicted Remaining Life'].value_counts().sort_index())