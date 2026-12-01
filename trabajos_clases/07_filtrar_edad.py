from google.cloud.firestore_v1.base_query import FieldFilter
from firebase_config import db

consulta = db.collection("estudiantes").where(filter=FieldFilter("edad", ">=", 23))
resultados = list(consulta.stream())
if not resultados:
    print("No hay estudiantes con edad igual o mayor que 23")
else:
    for doc in resultados:
        print(doc.id, "=>", doc.to_dict())