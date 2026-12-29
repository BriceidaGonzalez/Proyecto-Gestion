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