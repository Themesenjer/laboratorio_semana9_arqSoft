from fastapi import FastAPI
import os

app = FastAPI(title="API Básica de Matrículas - Yavirac")

# Factor III: Leer configuración desde variables de entorno externas
DB_HOST = os.getenv("DB_HOST", "localhost-por-defecto")

# Factor VI: Base de datos simulada en memoria (Stateless a nivel de disco local)
BD_MATRICULAS = [
    {"id": 1, "estudiante": "Pablo Reyes", "carrera": "Desarrollo de Software", "nivel": "5to Semestre"},
    {"id": 2, "estudiante": "Ana Gómez", "carrera": "Diseño Gráfico", "nivel": "3er Semestre"}
]

@app.get("/matriculas")
def obtener_matriculas():
    # Factor XI: El log se envía a la salida estándar de forma continua
    print("[LOG INFO] Listando todas las matrículas académicas")
    return {"total": len(BD_MATRICULAS), "datos": BD_MATRICULAS, "servidor_db": DB_HOST}
