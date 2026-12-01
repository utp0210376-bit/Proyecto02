from datetime import datetime, timezone
from firebase_config import db

doc_ref = db.collection("estudiantes").document("est001")
doc_ref.update({
    "edad": 23,
    "perfil.email": "ana.lopez@example.com",
    "ultimoAcceso": datetime.now(timezone.utc),
})
print("Documento est001 actualizado")