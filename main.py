import firebase_admin
from firebase_admin import credentials, firestore
from datetime import datetime

# 1. Inicializar el SDK con el archivo de credenciales
cred = credentials.Certificate("serviceAccountKey.json")
firebase_admin.initialize_app(cred)
db = firestore.client()


def preparar_base_de_datos():
    """Crea el documento del tutor (Regla 3: la referencia debe existir)."""
    print("Creando documento de tutor previo para cumplir la Regla 3...")
    tutor_ref = db.collection("tutores").document("tutor_juan_01")
    tutor_ref.set({
        "nombre": "Juan Pérez",
        "telefono": "555-0192"
    })
    print(" Tutor creado.")
    return tutor_ref


def registrar_estudiante(tutor_ref):
    """Registra un estudiante con tipos nativos y ID automático (Reglas 1 y 2)."""
    try:
        coleccion_estudiantes = db.collection("estudiantes")

        nuevo_estudiante = {
            "nombre": "Carlos Mendoza",
            "edad": 21,
            "activo": True,
            "fecha_registro": datetime.utcnow(),
            "materias": ["Programación", "Bases de Datos", "Álgebra"],
            "direccion": {
                "calle": "Av. Universidad 123",
                "ciudad": "Puebla",
                "codigo_postal": 72000
            },
            "tutor_ref": tutor_ref
        }

        update_time, doc_ref = coleccion_estudiantes.add(nuevo_estudiante)
        print(" Estudiante registrado con éxito.")
        print(f"ID del documento generado automáticamente: {doc_ref.id}")
    except Exception as e:
        print(f"Error al registrar: {e}")


def consultar_estudiantes_complejo():
    """Fuerza el error de índice compuesto (Regla 4)."""
    print("\nEjecutando consulta compleja para validar la Regla 4...")
    try:
        query = db.collection("estudiantes") \
            .where("activo", "==", True) \
            .where("edad", ">", 18) \
            .order_by("edad", direction=firestore.Query.DESCENDING)

        resultados = query.stream()
        for doc in resultados:
            print(f"ID: {doc.id} => Datos: {doc.to_dict()}")
    except Exception as e:
        print("\n CONSULTA RECHAZADA POR FALTA DE ÍNDICE.")
        print("Instrucciones:")
        print("Busca en el texto de abajo una URL que comience con 'https://'")
        print("Copia ese enlace en tu navegador para generar el Índice Compuesto.\n")
        print(f"TEXTO DEL ERROR ORIGINAL:\n {e}")


# Ejecución
tutor_doc_ref = preparar_base_de_datos()
registrar_estudiante(tutor_doc_ref)
consultar_estudiantes_complejo()