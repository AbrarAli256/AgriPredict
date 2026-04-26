import os
import sys

sys.path.append(os.getcwd())

from backend.config import Config
from backend.ml_models.crop_yield_model import CropYieldModel
from backend.ml_models.crop_price_model import CropPriceModel
from backend.ml_models.pest_disease_model import PestDiseaseModel

def train_all():
    print("Initializing and training models with real data...")
    

    os.makedirs(Config.MODEL_PATH, exist_ok=True)
  
    print("\n--- Training Crop Yield Model ---")
    yield_model = CropYieldModel()

    yield_model.train(data_path='backend/data/yield_data.csv')
    yield_model.save(os.path.join(Config.MODEL_PATH, 'yield_model.pkl'))
    print("Crop Yield Model saved.")
    

    print("\n--- Initializing Crop Price Model ---")
    price_model = CropPriceModel()

    price_model.save(os.path.join(Config.MODEL_PATH, 'price_model.pkl'))
    print("Crop Price Model saved.")
    
    print("\n--- Initializing Pest Disease Model ---")
    pest_model = PestDiseaseModel()

    pest_model.save(os.path.join(Config.MODEL_PATH, 'pest_model.h5'))
    print("Pest Disease Model saved (placeholder).")
    
    print("\nAll models updated successfully!")

if __name__ == "__main__":
    train_all()
