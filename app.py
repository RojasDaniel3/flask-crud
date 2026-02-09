from flask import Flask, request, jsonify
from datetime import datetime
import json
import os

app = Flask(__name__)

# -----------------------------
# Configuración
# -----------------------------
DATA_FILE = 'personajes.json'

# Modelo base del personaje
MODELO_PERSONAJE = {
    "id": None,
    "nombre": "",
    "poder": "",
    "descripcion": "",
    "fecha_creacion": "",
    "fecha_actualizacion": ""
}

# -----------------------------
# Helpers de archivo
# -----------------------------
def cargar_datos():
    if not os.path.exists(DATA_FILE):
        return []

    with open(DATA_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)


def guardar_datos(datos):
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(datos, f, ensure_ascii=False, indent=2)


def obtener_siguiente_id(datos):
    if not datos:
        return 1
    return max(p["id"] for p in datos) + 1


def crear_personaje_desde_modelo(data, nuevo_id):
    ahora = datetime.now().isoformat()

    personaje = MODELO_PERSONAJE.copy()
    personaje["id"] = nuevo_id
    personaje["nombre"] = data.get("nombre", "")
    personaje["poder"] = data.get("poder", "")
    personaje["descripcion"] = data.get("descripcion", "")
    personaje["fecha_creacion"] = ahora
    personaje["fecha_actualizacion"] = ahora

    return personaje

# -----------------------------
# Rutas
# -----------------------------
@app.route("/", methods=["GET"])
def home():
    return jsonify({"mensaje": "API de personajes funcionando"}), 200


# CREATE
@app.route("/personajes", methods=["POST"])
def crear_personaje():
    datos = cargar_datos()
    data = request.get_json()

    if not data or "nombre" not in data:
        return jsonify({"error": "El campo 'nombre' es obligatorio"}), 400

    nuevo_id = obtener_siguiente_id(datos)
    nuevo_personaje = crear_personaje_desde_modelo(data, nuevo_id)

    datos.append(nuevo_personaje)
    guardar_datos(datos)

    return jsonify(nuevo_personaje), 201


# READ ALL
@app.route("/personajes", methods=["GET"])
def obtener_personajes():
    datos = cargar_datos()
    return jsonify(datos), 200


# READ ONE
@app.route("/personajes/<int:id>", methods=["GET"])
def obtener_personaje(id):
    datos = cargar_datos()
    personaje = next((p for p in datos if p["id"] == id), None)

    if not personaje:
        return jsonify({"error": "Personaje no encontrado"}), 404

    return jsonify(personaje), 200


# UPDATE
@app.route("/personajes/<int:id>", methods=["PUT"])
def actualizar_personaje(id):
    datos = cargar_datos()
    data = request.get_json()

    personaje = next((p for p in datos if p["id"] == id), None)
    if not personaje:
        return jsonify({"error": "Personaje no encontrado"}), 404

    personaje["nombre"] = data.get("nombre", personaje["nombre"])
    personaje["poder"] = data.get("poder", personaje["poder"])
    personaje["descripcion"] = data.get("descripcion", personaje["descripcion"])
    personaje["fecha_actualizacion"] = datetime.now().isoformat()

    guardar_datos(datos)
    return jsonify(personaje), 200


# DELETE
@app.route("/personajes/<int:id>", methods=["DELETE"])
def eliminar_personaje(id):
    datos = cargar_datos()
    personaje = next((p for p in datos if p["id"] == id), None)

    if not personaje:
        return jsonify({"error": "Personaje no encontrado"}), 404

    datos = [p for p in datos if p["id"] != id]
    guardar_datos(datos)

    return jsonify({"mensaje": "Personaje eliminado correctamente"}), 200


# -----------------------------
# Main
# -----------------------------
if __name__ == "__main__":
    app.run(debug=True)
