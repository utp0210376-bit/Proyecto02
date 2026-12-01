from datetime import datetime, timezone
from firebase_config import db

datos = {
    "nombre": "Luis Hernández", "edad": 23,
    "perfil": {
        "email": "luis.hernandez@example.com", "telefono": "+52 222 000 0000",
        "direccion": {"calle": "Av. Universidad", "numero": 123, "ciudad": "Puebla", "pais": "México"},
    },
    "intereses": ["NoSQL", "Cloud", "Docencia"],
    "fechaRegistro": datetime.now(timezone.utc),
}
db.collection("estudiantes").document("est002").set(datos)
print("Documento anidado escrito: est002")