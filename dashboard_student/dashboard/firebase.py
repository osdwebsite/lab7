import firebase_admin
from firebase_admin import credentials, firestore

# Make sure your JSON file is in the main 'dashboard_student' folder
cred = credentials.Certificate("firebase_key.json")
if not firebase_admin._apps:
    firebase_admin.initialize_app(cred)

db = firestore.client()