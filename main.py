from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def inicio():
    return {
        "mensaje": "Microservicio de pedidos funcionando correctamente"
    }