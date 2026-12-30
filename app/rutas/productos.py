from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.logica.reglas import (
    registrar_producto,
    modificar_producto,
    eliminar_producto,
    listar_productos,
    buscar_producto,
)

router = APIRouter(prefix="/productos", tags=["Productos"])

class ProductoEntrada(BaseModel):
    IdProducto: int
    nombre: str
    categoria: str
    precio: float
    stock: int
    limite: int
    fecha_vencimiento: str

@router.post("/")
def crear(producto: ProductoEntrada):
    try:
        registrar_producto(
            producto.IdProducto,
            producto.nombre,
            producto.categoria,
            producto.precio,
            producto.stock,
            producto.limite,
            producto.fecha_vencimiento,
        )
        return {"mensaje": "Producto registrado correctamente"}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/")
def listar():
    return listar_productos()

@router.get("/{IdProducto}")
def buscar(IdProducto: int):
    try:
        return buscar_producto(IdProducto)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.put("/{IdProducto}")
def modificar(IdProducto: int, producto: ProductoEntrada):
    try:
        modificar_producto(
            IdProducto,
            producto.nombre,
            producto.categoria,
            producto.precio,
            producto.stock,
            producto.limite,
            producto.fecha_vencimiento,
        )
        return {"mensaje": "Producto modificado correctamente"}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.delete("/{IdProducto}")
def eliminar(IdProducto: int):
    try:
        eliminar_producto(IdProducto)
        return {"mensaje": "Producto desactivado correctamente"}
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    