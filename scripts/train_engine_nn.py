# scripts/train_engine_nn.py
"""
Phase 3: Jet Engine Deep Neural Network (MLP) Training
এটি NASA ডেটা ব্যবহার করে একটি নিউরাল নেটওয়ার্ক ট্রেইন করবে।
"""
import pandas as pd
import numpy as np
import joblib
from pathlib import Path
from sklearn.neural_network import MLPRegressor
from sklearn.metrics import mean_squared_error, r2_score

BASE_DIR = Path(__file__).parent.parent
DATA_DIR = BASE_DIR / "data" / "processed" / "processed_engine"
MODEL_DIR = BASE_DIR / "models" / "engine"
MODEL_DIR.mkdir(parents=True, exist_ok=True)

def train_model():
    print("🧠 Loading processed NASA data...")
    X_train = pd.read_csv(DATA_DIR / "X_train_scaled.csv")
    y_train = pd.read_csv(DATA_DIR / "y_train.csv").values.ravel()
    
    X_val = pd.read_csv(DATA_DIR / "X_val_scaled.csv")
    y_val = pd.read_csv(DATA_DIR / "y_val.csv").values.ravel()

    print("🏗️ Building Deep Neural Network (MLP)...")
    # ১০০ এবং ৫০ নিউরনের দুটি লুকানো লেয়ার
    model = MLPRegressor(
        hidden_layer_sizes=(100, 50), 
        activation='relu', 
        solver='adam', 
        max_iter=1000, 
        random_state=42,
        early_stopping=True,
        validation_fraction=0.1
    )

    print("⚙️ Training Model (This may take a minute)...")
    model.fit(X_train, y_train)

    # পারফরম্যান্স চেক
    train_pred = model.predict(X_train)
    val_pred = model.predict(X_val)
    
    print(f"📊 Train R2 Score: {r2_score(y_train, train_pred):.4f}")
    print(f"📊 Val R2 Score: {r2_score(y_val, val_pred):.4f}")

    # মডেল সেভ করা
    model_path = MODEL_DIR / "engine_nn_model.joblib"
    joblib.dump(model, model_path)
    print(f"✅ Model saved to {model_path}")

if __name__ == "__main__":
    train_model()