from google.cloud.firestore_v1.base_query import FieldFilter
from firebase_config import db

consulta = db.collection("estudiantes").where(filter=FieldFilter("materias", "array_contains", "Bases de datos"))
resultados = list(consulta.stream())
for doc in resultados:
    print(doc.id, "=>", doc.to_dict())