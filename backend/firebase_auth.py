import firebase_admin
from firebase_admin import credentials, auth

# Replace with your downloaded service account key (JSON)
cred = credentials.Certificate("./acceesskey.json")
firebase_admin.initialize_app(cred)
