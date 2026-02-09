# VENV

python3 -m venv .venv

. .venv/bin/activate

# CRUD Flask - Personajes

API REST simple en Flask para gestionar personajes.

## Instalación

```bash
pip install -r requirements.txt
```

## Ejecutar

```bash
python app.py
```

El servidor se ejecutará en `http://127.0.0.1:5000`

## Endpoints

### 1. Crear un personaje (CREATE)
```bash
curl -X POST http://127.0.0.1:5000/personajes \
  -H "Content-Type: application/json" \
  -d '{
    "nombre": "Vegeta",
    "poder": 9000,
    "descripcion": "Príncipe de los Saiyajin"
  }'
```

### 2. Obtener todos los personajes (READ ALL)
```bash
curl http://127.0.0.1:5000/personajes
```

### 3. Obtener un personaje por ID (READ ONE)
```bash
curl http://127.0.0.1:5000/personajes/1
```

### 4. Actualizar un personaje (UPDATE)
```bash
curl -X PUT http://127.0.0.1:5000/personajes/1 \
  -H "Content-Type: application/json" \
  -d '{
    "nombre": "Son Goku",
    "poder": 15000,
    "descripcion": "Saiyajin criado en la Tierra - Super Saiyan"
  }'
```

### 5. Eliminar un personaje (DELETE)
```bash
curl -X DELETE http://127.0.0.1:5000/personajes/1
```

## Estructura del JSON

Cada personaje tiene la siguiente estructura:

```json
{
  "id": 1,
  "nombre": "Son Goku",
  "poder": 9500,
  "descripcion": "Saiyajin criado en la Tierra",
  "fecha_creacion": "2026-02-09T10:30:00.123456",
  "fecha_actualizacion": "2026-02-09T10:30:00.123456"
}
```

- `id`: Se genera automáticamente
- `fecha_creacion`: Se genera automáticamente
- `fecha_actualizacion`: Se actualiza automáticamente
