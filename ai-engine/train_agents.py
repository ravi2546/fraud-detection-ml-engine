import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from joblib import dump

# Load dataset
df = pd.read_csv("data/transaction_data.csv")

# Encode categorical features
df = pd.get_dummies(df, columns=["location", "deviceId", "merchant"])

# Features & target
X = df.drop(columns=["customerId", "fraud_label"])
y = df["fraud_label"]

# Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Behavioral Agent Model (focus on amount)
behavioral_features = ["amount"]
behavioral_model = RandomForestClassifier()
behavioral_model.fit(X_train[behavioral_features], y_train)
dump(behavioral_model, "models/behavioral_model.joblib")

# Geo Agent Model (focus on location)
geo_features = [col for col in X.columns if col.startswith("location_")]
geo_model = RandomForestClassifier()
geo_model.fit(X_train[geo_features], y_train)
dump(geo_model, "models/geo_model.joblib")

# Device Agent Model (focus on device)
device_features = [col for col in X.columns if col.startswith("deviceId_")]
device_model = RandomForestClassifier()
device_model.fit(X_train[device_features], y_train)
dump(device_model, "models/device_model.joblib")

print("Models trained and saved!")
