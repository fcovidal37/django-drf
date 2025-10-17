# Pruebas de la API - Comandos curl


###     I N D I C E

## 1. Listar tareas (GET)
## 2. Crear nueva tarea (POST) 
## 3. Obtener detalle de tarea (GET)
## 4. Actualizar tarea como completada (PATCH)
## 5. Eliminar tarea (DELETE)
## 6. Error 404 - Tarea no encontrada
## 7. Error 400 - Validación fallida


## 1. Listar tareas (GET)
curl -X GET http://localhost:8000/api/v1/tareas/


## 2. Crear nueva tarea (POST) 

curl -X POST http://localhost:8000/api/v1/tareas/ \
  -H "Content-Type: application/json" \
  -d '{"titulo": "Mi primera tarea"}'


## 3. Obtener detalle de tarea (GET)

curl -X GET http://localhost:8000/api/v1/tareas/1/

### Buscar según ID
curl -X GET "http://localhost:8000/api/v1/tareas/?id=1"

### Buscar Tareas que contengan "trabajar"
curl -X GET "http://localhost:8000/api/v1/tareas/?titulo=trabajar"

### Buscar Tareas que contengan "estudio"
curl -X GET "http://localhost:8000/api/v1/tareas/?titulo=estudio"

### Buscar según estado booleano
# Tareas completadas (hecho=true)
curl -X GET "http://localhost:8000/api/v1/tareas/?hecho=true"

# Tareas pendientes (hecho=false)
curl -X GET "http://localhost:8000/api/v1/tareas/?hecho=false"

# 1/0  (yes/no ; respectivamente)
curl -X GET "http://localhost:8000/api/v1/tareas/?hecho=1"
curl -X GET "http://localhost:8000/api/v1/tareas/?hecho=0"

# Combinar múltiples filtros
# Tareas completadas que contengan "trabajar"
curl -X GET "http://localhost:8000/api/v1/tareas/?titulo=trabajar&hecho=true"



## 4. Actualizar tarea como completada (PATCH)

curl -X PATCH http://localhost:8000/api/v1/tareas/1/ \
  -Headers > "Content-Type: > application/json" \
  -d '{"hecho": true}'


## 5. Eliminar tarea (DELETE)

curl -X DELETE http://localhost:8000/api/v1/tareas/1/


## 6. Error 404 - Tarea no encontrada

curl -X GET http://localhost:8000/api/v1/tareas/999/


## 7. Error 400 - Validación fallida

curl -X POST http://localhost:8000/api/v1/tareas/ \
  -H "Content-Type: application/json" \
  -d '{}'


## Instrucciones para ejecutar:

1. **Crear la estructura de carpetas** como se muestra arriba
2. **Crear y activar el entorno virtual**:
   ```bash
   python -m venv .venv
   .\.venv\Scripts\activate  # Windows


