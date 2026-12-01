import firebase_admin
from firebase_admin import credentials, firestore

# Cargar credenciales desde el archivo JSON
cred = credentials.Certificate("serviceAccountKey.json")
firebase_admin.initialize_app(cred)

db = firestore.client()

# Escribir un documento
doc_ref = db.collection("usuarios").document("test_user")
doc_ref.set({
    "nombre": "Ana",
    "rol": "Desarrolladora",
    "ciudad": "Puebla"
})
print("Documento guardado con éxito")

# Leer el documento
doc = doc_ref.get()
if doc.exists:
    print(f" Datos del usuario: {doc.to_dict()}")
else:
    print(" El documento no existe.")