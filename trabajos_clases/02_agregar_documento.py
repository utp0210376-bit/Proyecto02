from datetime import datetime, timezone
from firebase_config import db

nuevo_estudiante = {
    "nombre": "Carlos Méndez", "edad": 24, "carrera": "Ingeniería en Software",
    "activo": False, "materias": ["Programación", "Bases de datos"],
    "fechaRegistro": datetime.now(timezone.utc),
}
_, doc_ref = db.collection("estudiantes").add(nuevo_estudiante)
print("Documento creado con ID automático:", doc_ref.id)