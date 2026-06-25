import os
import requests

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
NOTIFICATION_SERVICE_URL = os.getenv("NOTIFICATION_SERVICE_URL")

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

class Pedido(BaseModel):
    producto: str
    cantidad: int
    precio: float
    email_cliente: str

@app.get("/")
def inicio():
    return {
        "mensaje": "Microservicio de pedidos funcionando correctamente"
    }

@app.post("/orders")
def crear_pedido(pedido: Pedido):
    try:
        datos_pedido = {
            "producto": pedido.producto,
            "cantidad": pedido.cantidad,
            "precio": pedido.precio,
            "email_cliente": pedido.email_cliente
        }

        response = supabase.table("pedidos").insert(datos_pedido).execute()

        payload_notificacion = {
            "email": pedido.email_cliente,
            "producto": pedido.producto
        }

        requests.post(NOTIFICATION_SERVICE_URL, json=payload_notificacion)

        return {
            "status": "Pedido procesado y notificado",
            "data": response.data
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))