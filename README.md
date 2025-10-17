

# API REST de Tareas - Django + DRF

Una API RESTful simple para gestionar tareas construida con Django y Django REST Framework.

## Recursos y URIs

- `GET /api/v1/tareas/` - Lista paginada de todas las tareas
- `POST /api/v1/tareas/` - Crear una nueva tarea
- `GET /api/v1/tareas/{id}/` - Obtener detalles de una tarea específica
- `PATCH /api/v1/tareas/{id}/` - Actualizar parcialmente una tarea (titulo o hecho)
- `DELETE /api/v1/tareas/{id}/` - Eliminar una tarea

## Verbos y Códigos HTTP

### GET /api/v1/tareas/
- **Verbo**: GET
- **Códigos**: 200 OK
- **Descripción**: Retorna lista paginada de tareas

### POST /api/v1/tareas/
- **Verbo**: POST
- **Códigos**: 201 Created (éxito), 400 Bad Request (validación fallida)
- **Descripción**: Crea una nueva tarea

### GET /api/v1/tareas/{id}/
- **Verbo**: GET
- **Códigos**: 200 OK (éxito), 404 Not Found (id no existe)
- **Descripción**: Obtiene una tarea específica

### PATCH /api/v1/tareas/{id}/
- **Verbo**: PATCH
- **Códigos**: 200 OK (éxito), 400 Bad Request, 404 Not Found
- **Descripción**: Actualiza parcialmente una tarea

### DELETE /api/v1/tareas/{id}/
- **Verbo**: DELETE
- **Códigos**: 204 No Content (éxito), 404 Not Found
- **Descripción**: Elimina una tarea

## Principios REST Implementados

### Stateless
El servidor no almacena estado de sesión entre peticiones. Cada request contiene toda la información necesaria para ser procesada.

### JSON
Todas las respuestas son en formato JSON con `Content-Type: application/json`.

### Versionado en la Ruta
La API está versionada usando `/api/v1/` en la URL para permitir futuras actualizaciones sin romper clientes existentes.

### Idempotencia
- **GET**: Múltiples llamadas no cambian el estado del recurso
- **PATCH**: Llamadas repetidas con los mismos datos dejan el recurso en el mismo estado

## Diagrama de Arquitectura

[Cliente (curl/SPA/Postman)]
|
HTTP/JSON (Requests/Responses)
|
[API Layer - DRF ViewSets/URLs] ← Capa de endpoints y routing
|
[Business Layer - Serializers] ← Capa de validación y transformación de datos
|
[Data Layer - Django Models] ← Capa de modelo y ORM para abstracción de BD
|
[Persistence Layer - SQLite] ← Capa de almacenamiento en base de datos local



## Instalación y Ejecución

1. Crear entorno virtual: `python -m venv .venv`
2. Activar entorno: `.\venv\Scripts\activate` (Windows)
3. Instalar dependencias: `pip install django djangorestframework`
4. Migrar BD: `python manage.py migrate`
5. Ejecutar servidor: `python manage.py runserver`

La API estará disponible en: `http://localhost:8000/api/v1/tareas/`


