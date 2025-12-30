from train_behavioral_model import train_behavioral
from train_geo_model import train_geo
from train_device_model import train_device

if __name__ == "__main__":
    print("🚀 Starting ML training using CSV data\n")

    train_behavioral()
    train_geo()
    train_device()

    print("\n🎯 All models trained and saved successfully")
