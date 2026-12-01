from google.cloud.firestore import Query
from google.cloud.firestore_v1.base_query import FieldFilter
from firebase_config import db

consulta = (
    db.collection("estudiantes")
    .where(filter=FieldFilter("carrera", "==", "Ingeniería en Software"))
    .order_by("edad", direction=Query.ASCENDING)
)
try:
    resultados = list(consulta.stream())
    if not resultados:
        print("No se encontraron estudiantes")
    for doc in resultados:
        print(doc.id, "=>", doc.to_dict())
except Exception as error:
    print("Error al consultar:", error)