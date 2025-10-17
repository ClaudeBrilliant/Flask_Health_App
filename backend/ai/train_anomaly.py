import pandas as pd
from sklearn.ensemble import IsolationForest
import joblib, os

DATA_PATH = "data/real_health_data.csv"
MODEL_PATH = "backend/ai/anomaly_model.pkl"

df = pd.read_csv(DATA_PATH)
X = df[["heart_rate", "blood_oxygen"]]
model = IsolationForest(contamination=0.05, random_state=42)
model.fit(X)
os.makedirs("backend/ai", exist_ok=True)
joblib.dump(model, MODEL_PATH)
print("✅ AI model trained successfully.")
# Standardize column names (fixes KeyError)
df.columns = df.columns.str.lower()

# Rename columns if they exist under other names
if 'thalach' in df.columns:
    df.rename(columns={'thalach': 'heart_rate'}, inplace=True)
if 'trestbps' in df.columns:
    df.rename(columns={'trestbps': 'blood_pressure'}, inplace=True)

# Create synthetic oxygen data if missing
if 'blood_oxygen' not in df.columns:
    df['blood_oxygen'] = 95 + (df['heart_rate'] % 5)

X = df[['heart_rate', 'blood_oxygen']]
