# Tablas de DB

## Tabla producto
- IdProducto (PK)
- Nombre.
- Categoria.
- Precio.
- Stock (Cantidad disponible).
- Limite (stock minimo permitido).
- fecha_vencimiento (para calcular productos vencidos).
- estado (activo o inactivo para ver si sigue vigente).
## Tabla movimiento
- IdMovimiento (PK).
- IdProducto (clave foranea).
- Cantidad (dice cuanto producto salio o entro).
- Tipo (salida o entrada).
- Fecha (info sobre a hora entro o salio el producto).
