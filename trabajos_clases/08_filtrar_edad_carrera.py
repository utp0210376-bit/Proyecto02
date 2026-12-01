from google.cloud.firestore_v1.base_query import FieldFilter
from firebase_config import db

consulta = (
    db.collection("estudiantes")
    .where(filter=FieldFilter("edad", ">=", 23))
    .where(filter=FieldFilter("carrera", "==", "Ingeniería en Software"))
)
resultados = list(consulta.stream())
if not resultados:
    print("No hay documentos que cumplan ambas condiciones")
else:
    for doc in resultados:
        print(doc.id, "=>", doc.to_dict())