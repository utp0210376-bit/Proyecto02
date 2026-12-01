from firebase_config import db

docs = list(db.collection("estudiantes").stream())
if not docs:
    print("La colección no contiene documentos")
else:
    print("Cantidad de documentos:", len(docs))
    for doc in docs:
        print("ID:", doc.id)
        print("Datos:", doc.to_dict())