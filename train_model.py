import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
import joblib

print("Loading dataset...")

data = pd.read_csv("data/train_FD001.txt", sep=" ", header=None)

data = data.dropna(axis=1)

columns = ["engine_id","cycle"] + [f"sensor_{i}" for i in range(1,25)]
data.columns = columns

print("Dataset loaded successfully")

data["RUL"] = data.groupby("engine_id")["cycle"].transform("max") - data["cycle"]

X = data.drop(["engine_id","cycle","RUL"], axis=1)
y = data["RUL"]

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

X_train,X_test,y_train,y_test = train_test_split(X_scaled,y,test_size=0.2)

print("Training model...")

model = RandomForestRegressor(n_estimators=100)
model.fit(X_train,y_train)

print("Model training completed!")

joblib.dump(model,"model/failure_model.pkl")
joblib.dump(scaler,"model/scaler.pkl")

print("Model saved successfully!")