from fastapi import FastAPI
from app.rutas.productos import router

app = FastAPI(title="Sistema de venta")
app.include_router(router)
