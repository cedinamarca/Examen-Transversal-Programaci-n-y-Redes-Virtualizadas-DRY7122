import sqlite3
import hashlib
from flask import Flask, request, jsonify

# --- Configuración de la base de datos ---
conn = sqlite3.connect("usuarios.db", check_same_thread=False)
cursor = conn.cursor()

# Crear tabla si no existe
cursor.execute("""
CREATE TABLE IF NOT EXISTS usuarios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    password_hash TEXT NOT NULL
)
""")
conn.commit()

# --- Funciones auxiliares ---
def hash_password(password):
    """Genera el hash SHA-256 de la contraseña."""
    return hashlib.sha256(password.encode()).hexdigest()

def registrar_usuario(nombre, password):
    """Registra un nuevo usuario con su contraseña en hash."""
    cursor.execute("INSERT INTO usuarios (nombre, password_hash) VALUES (?, ?)",
                   (nombre, hash_password(password)))
    conn.commit()

def validar_usuario(nombre, password):
    """Valida si el usuario y contraseña son correctos."""
    cursor.execute("SELECT password_hash FROM usuarios WHERE nombre = ?", (nombre,))
    row = cursor.fetchone()
    if row and row[0] == hash_password(password):
        return True
    return False

# --- Precargar integrantes del examen ---
integrantes = [
    ("Cesar Dinamarca", "clave123"),
    ("Integrante2", "pass456"),
    ("Integrante3", "contraseña789")
]

for nombre, password in integrantes:
    cursor.execute("SELECT * FROM usuarios WHERE nombre = ?", (nombre,))
    if not cursor.fetchone():  # Evita duplicados
        registrar_usuario(nombre, password)

# --- Aplicación Flask ---
app = Flask(__name__)

@app.route("/")
def inicio():
    return "Servidor Flask activo en puerto 7500"

@app.route("/registrar", methods=["POST"])
def registrar():
    data = request.json
    registrar_usuario(data["nombre"], data["password"])
    return jsonify({"mensaje": "Usuario registrado correctamente"})

@app.route("/login", methods=["POST"])
def login():
    data = request.json
    if validar_usuario(data["nombre"], data["password"]):
        return jsonify({"mensaje": "Acceso concedido"})
    else:
        return jsonify({"mensaje": "Acceso denegado"})

if __name__ == "__main__":
    app.run(port=7500)

