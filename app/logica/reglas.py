from app.DB.base_datos import (
    crear_producto,
    obtener_productos,
    obtener_por_Id,
    actualizar_producto,
    desactivar_producto,
)

def registrar_producto(IdProducto, nombre, categoria, precio, stock, limite, fecha_vencimiento):
    if precio < 0 or stock < 0:
        raise ValueError ("El precio y el stock no pueden ser negativos")
    if obtener_por_Id(IdProducto) is not None:
        raise ValueError("Ya existe producto")
    if stock == 0:
        estado = 'inactivo'
    else:
        estado = 'activo'
    crear_producto(IdProducto, nombre, categoria, precio, stock, limite, fecha_vencimiento, estado)

def modificar_producto(IdProducto, nombre, categoria, precio, stock, limite, fecha_vencimiento):
    if obtener_por_Id(IdProducto) is None:
        raise ValueError ("El producto no existe")
    if precio < 0 or stock < 0:
        raise ValueError("El precio y el stock no pueden ser negativos")
    if stock == 0:
        estado = 'inactivo'
    else:
        estado = 'activo'
    actualizar_producto(IdProducto, nombre, categoria, precio, stock, limite, fecha_vencimiento, estado)

def eliminar_producto(IdProducto):
    if obtener_por_Id(IdProducto) is None:
        raise ValueError("El producto no existe")
    desactivar_producto(IdProducto)

def listar_productos():
    return obtener_productos()

def buscar_producto(IdProducto):
    producto = obtener_por_Id(IdProducto)
    if producto is None:
        raise ValueError("El producto no existe")
    return producto