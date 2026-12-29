# Arquitectura Sistema

Se usara una carpeta llamada app donde estaras 3 carpetas: DB, logica y ruta.

- ruta: encargado de mandar las señales para que la logica sepa que hacer si registrar, actualizar o un reporte.
- logica: encargado de todo lo que hace el programa como calcular, validar, etc.
- DB: encargado de guardar los datos de los productos o los movimientos.


en el diagrama si me ayudo la IA no sabia como agg un grafico 
# Diagrama de flujo
```mermaid
flowchart LR
    Usuario[Usuario / Interfaz] <--> Rutas[app/rutas]
    Rutas <--> Logica[app/logica]
    Logica <--> DB[app/DB]
    DB <--> SQL[(Base de Datos SQL)]


