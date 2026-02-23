✈️ Aircraft Engine Failure Prediction (RUL)
An end-to-end predictive maintenance system that leverages Deep Learning (LSTM) to calculate the Remaining Useful Life (RUL) of aircraft engines using NASA's turbofan engine dataset.

🌟 Overview
Predicting the failure of aircraft components is critical for safety and cost-efficiency. This project provides a full-stack solution:

Deep Learning: An LSTM-based model trained on time-series sensor data.

Scalable API: A FastAPI backend that serves predictions in real-time.

Interactive UI: Two frontend options—a professional Streamlit dashboard and a lightweight HTML/JavaScript interface with Chart.js visualizations.

🛠️ Tech Stack
Core: Python 3.9+

Machine Learning: PyTorch (LSTM), Scikit-learn, Pandas, NumPy

Backend: FastAPI, Uvicorn

Frontend: Streamlit OR HTML5/CSS3/JavaScript (Chart.js)

Deployment: Joblib for model serialization

📂 Project Structure
Plaintext
├── model/               # Trained models (.pkl) and scalers
├── data/                # Sample CSVs and NASA datasets
├── app.py               # FastAPI backend
├── ui.py                # Streamlit dashboard
├── index.html           # HTML/JS frontend
├── script.js            # Frontend logic
├── style.css            # Custom styling
├── train_model.py       # Training & Preprocessing script
└── requirements.txt     # Dependency list
🚀 Getting Started
1. Installation
Bash
# Clone the repo
git clone https://github.com/yourusername/aircraft-failure-prediction.git
cd aircraft-failure-prediction

# Install requirements
pip install -r requirements.txt
2. Run the Backend (FastAPI)
Bash
uvicorn app:app --reload
The API handles batch CSV processing at http://127.0.0.1:8000/predict_csv.

3. Launch the UI (Pick One)
Option A (Streamlit): Run streamlit run ui.py

Option B (Web): Open index.html in your browser.

🧠 Model Architecture
The project uses a Long Short-Term Memory (LSTM) network, which is ideal for this data because it "remembers" the degradation patterns over time across 24 different sensor inputs and operational settings.

📊 Sample Data Format
To test the model, upload a CSV with the following columns:
component_id, setting1, setting2, setting3, s1, s2 ... s21 (Total 24 features).

📈 Performance
Target: Remaining Useful Life (RUL) in cycles.

Metric: Root Mean Squared Error (RMSE) / Mean Absolute Error (MAE).