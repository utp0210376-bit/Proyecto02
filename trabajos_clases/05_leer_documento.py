from firebase_config import db

doc_ref = db.collection("estudiantes").document("est001")
doc = doc_ref.get()
if doc.exists:
    print("ID:", doc.id)
    print("Datos:", doc.to_dict())
else:
    print("No se encontró el documento")