from datetime import datetime, timezone
from firebase_config import db

doc_ref = db.collection("estudiantes").document("est001")
datos = {
    "nombre": "Ana López", "edad": 22, "carrera": "Ingeniería en Sistemas",
    "activo": True, "materias": ["Bases de datos", "Programación web"],
    "fechaRegistro": datetime.now(timezone.utc),
}
doc_ref.set(datos)
print("Documento escrito con ID:", doc_ref.id)