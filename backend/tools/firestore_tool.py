# Firestore helper (uses application default credentials)
from google.cloud import firestore
import os, json
try:
    db = firestore.Client()
except Exception:
    db = None

def store_user_metrics(user_id, metrics: dict):
    if db is None:
        # Running without credentials - write to local file for demo
        os.makedirs('./backend/local_data', exist_ok=True)
        with open(f'./backend/local_data/{user_id}_metrics.json', 'w') as f:
            json.dump(metrics, f, indent=2)
        return True
    try:
        doc_ref = db.collection('users').document(user_id).collection('stress_logs').document()
        payload = metrics.copy()
        payload['timestamp'] = firestore.SERVER_TIMESTAMP
        doc_ref.set(payload)
        return True
    except Exception as e:
        return False
