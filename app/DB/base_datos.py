import sqlite3
def obtener_conexion():
    return sqlite3.connect("app/DB/database.db")

def crear_tablas():
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    cursor.execute("""CREATE TABLE IF NOT EXISTS producto(
    IdProducto text primary key,
    nombre text,
    categoria text,
    precio real,
    stock integer,
    limite integer,
    fecha_vencimiento text,
    estado text default 'activo')""")
    conexion.commit()
    conexion.close()

def crear_producto(IdProducto, nombre, categoria, precio, stock, limite, fecha_vencimiento, estado="activo"):
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    cursor.execute("""
        INSERT INTO producto (IdProducto, nombre, categoria, precio, stock, limite, fecha_vencimiento, estado )
        Values (?, ?, ?, ?, ?, ?, ?, ?)
        """, (IdProducto, nombre, categoria, precio, stock, limite, fecha_vencimiento, estado))
    conexion.commit()
    conexion.close()

def obtener_productos():
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    cursor.execute(""" 
        Select * from producto""")
    productos = cursor.fetchall()
    conexion.close()
    return productos

def obtener_por_Id(IdProducto):
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    cursor.execute("""select * from producto where IdProducto = ?""", (IdProducto,))
    producto = cursor.fetchone()
    conexion.close()
    return producto

def actualizar_producto(IdProducto, nombre, categoria, precio, stock, limite, fecha_vencimiento, estado):
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    cursor.execute("""
        Update producto set nombre = ?, categoria = ?, precio = ?, stock = ?, limite = ?, fecha_vencimiento = ?, estado = ? 
        where IdProducto = ? """, 
    (nombre, categoria, precio, stock, limite, fecha_vencimiento, estado, IdProducto))
    conexion.commit()
    conexion.close()

def desactivar_producto(IdProducto):
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    cursor.execute("""Update producto set estado = 'inactivo' where IdProducto = ? """, (IdProducto,))
    conexion.commit()
    conexion.close()

def buscar_productos_db(termino: str):
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    like_termino = f"%{termino}%"
    cursor.execute(
        """
        SELECT IdProducto, nombre, categoria, precio, stock, limite, fecha_vencimiento, estado
        FROM producto
        WHERE CAST(IdProducto AS TEXT) LIKE ? OR nombre LIKE ?
        """,
        (like_termino, like_termino),
    )
    filas = cursor.fetchall()
    conexion.close()
    return filas