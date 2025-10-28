
import os
import json
import firebase_admin
from firebase_admin import credentials, firestore

# Initialize Firebase using a service account JSON file path stored in env variable.
_sa_path = os.getenv('FIREBASE_SERVICE_ACCOUNT_JSON')

if _sa_path and os.path.exists(_sa_path):
    cred = credentials.Certificate(_sa_path)
    default_app = firebase_admin.initialize_app(cred)
    db = firestore.client()
else:
    db = None

def save_report_sample(data: dict):
    """Save a small report/document to Firestore under 'neuroease_reports' collection."""
    if db is None:
        # running without firebase configured — skip silently
        return
    col = db.collection('neuroease_reports')
    col.add(data)
