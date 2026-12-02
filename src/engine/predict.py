# src/engine/predict.py
"""
Phase 3: Real Jet Engine Predictor
এটি ট্রেইন করা Neural Network মডেল লোড করে RUL প্রেডিক্ট করে।
"""
import joblib
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).parent.parent.parent
MODEL_PATH = BASE_DIR / "models" / "engine" / "engine_nn_model.joblib"

# মডেল লোড করা (একবারই লোড হবে)
try:
    model = joblib.load(MODEL_PATH)
    print("✅ Jet Engine Neural Network loaded successfully!")
except Exception as e:
    print(f"❌ Error loading model: {e}")
    model = None

def get_prediction(features: dict) -> dict:
    if model is None:
        return {"machine": "Jet Engine 1", "status": "Critical", "details": {"error": "Model not found"}}

    # ডিকশনারিকে DataFrame এ রূপান্তর করা (মডেলের জন্য)
    # লক্ষ্য করুন: আমাদের মডেল যে কলামগুলোতে ট্রেইন হয়েছে, সেগুলোই থাকতে হবে
    # যদি কলাম মিসম্যাচ হয়, তাহলে স্কেলার বা ফিচার লিস্ট চেক করতে হবে
    df_input = pd.DataFrame([features])
    
    # কিছু ফিচার মডেলে নাও থাকতে পারে যদি ডেটা প্রসেসিং এ বাদ পড়ে থাকে
    # তাই শুধু প্রয়োজনীয় ফিচারগুলো নেওয়া হচ্ছে (Safe approach)
    # (সাধারণত সব ফিচারই থাকে কারণ আমরা স্কেলার ব্যবহার করেছি)
    
    try:
        # প্রেডিকশন নেওয়া
        rul_prediction = model.predict(df_input)[0]
        
        # RUL কখনো নেগেটিভ হতে পারে না, তাই 0 তে সেট করা
        rul_prediction = max(0, rul_prediction)
        
        # স্ট্যাটাস নির্ধারণ
        if rul_prediction <= 30: # একটু থ্রেশহোল্ড বাড়ানো হয়েছে নিরাপত্তার জন্য
            status = "Critical"
        elif rul_prediction <= 60:
            status = "Warning"
        else:
            status = "OK"

        return {
            "machine": "Jet Engine 1",
            "machine_type": "engine",
            "status": status,
            "details": {
                "rul_cycles": int(rul_prediction),
                "health_score": round(min(1.0, rul_prediction / 125), 2)
            }
        }
    except Exception as e:
        return {"machine": "Jet Engine 1", "status": "Critical", "details": {"error": str(e)}}