import firebase_admin
from firebase_admin import firestore

# Usa las credenciales definidas en GOOGLE_APPLICATION_CREDENTIALS
app = firebase_admin.initialize_app()
db = firestore.client()