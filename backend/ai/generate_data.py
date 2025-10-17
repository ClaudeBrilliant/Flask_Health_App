import pandas as pd
import numpy as np
import os

# Ensure data directory exists
os.makedirs("data", exist_ok=True)

# Generate synthetic health data
np.random.seed(42)
n = 500

df = pd.DataFrame({
    "heart_rate": np.random.randint(60, 110, n),
    "blood_oxygen": np.random.uniform(90, 100, n),
    "body_temp": np.random.normal(36.8, 0.4, n),
    "activity_level": np.random.choice(["Resting", "Walking", "Running"], n)
})

# Save dataset
df.to_csv("data/real_health_data.csv", index=False)
print("✅ Synthetic dataset generated at data/real_health_data.csv")
print(df.head())
