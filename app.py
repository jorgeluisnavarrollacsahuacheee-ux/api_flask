from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

# -------------------------
# FUNCIÓN CONEXIÓN A LA DB
# -------------------------
def get_db():
    conn = sqlite3.connect("myDB.db")
    return conn


# -------------------------
# RUTA INICIAL
# -------------------------
@app.route('/')
def home():
    return jsonify({"mensaje": "API REST con Flask funcionando"})


# -------------------------
# GET - LISTAR TODOS
# -------------------------
@app.route('/users', methods=['GET'])
def get_users():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users")
    rows = cursor.fetchall()

    users = []
    for r in rows:
        users.append({"id": r[0], "nombre": r[1], "email": r[2]})

    return jsonify(users)


# -------------------------
# GET - OBTENER POR ID
# -------------------------
@app.route('/users/<int:id>', methods=['GET'])
def get_user(id):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE id = ?", (id,))
    row = cursor.fetchone()

    if row is None:
        return jsonify({"error": "Usuario no encontrado"}), 404

    return jsonify({
        "id": row[0],
        "nombre": row[1],
        "email": row[2]
    })


# -------------------------
# POST - CREAR USUARIO
# -------------------------
@app.route('/users', methods=['POST'])
def create_user():
    data = request.get_json()

    nombre = data.get("nombre")
    email = data.get("email")

    if not nombre or not email:
        return jsonify({"error": "Faltan datos"}), 400

    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO users(nombre, email) VALUES (?, ?)", (nombre, email))
    conn.commit()

    return jsonify({"mensaje": "Usuario creado correctamente"}), 201


# -------------------------
# PUT - ACTUALIZAR USUARIO
# -------------------------
@app.route('/users/<int:id>', methods=['PUT'])
def update_user(id):
    data = request.get_json()
    nombre = data.get("nombre")
    email = data.get("email")

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users WHERE id = ?", (id,))
    if cursor.fetchone() is None:
        return jsonify({"error": "Usuario no encontrado"}), 404

    cursor.execute("UPDATE users SET nombre = ?, email = ? WHERE id = ?", (nombre, email, id))
    conn.commit()

    return jsonify({"mensaje": "Usuario actualizado correctamente"})


# -------------------------
# DELETE - ELIMINAR USUARIO
# -------------------------
@app.route('/users/<int:id>', methods=['DELETE'])
def delete_user(id):
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users WHERE id = ?", (id,))
    if cursor.fetchone() is None:
        return jsonify({"error": "Usuario no encontrado"}), 404

    cursor.execute("DELETE FROM users WHERE id = ?", (id,))
    conn.commit()

    return jsonify({"mensaje": "Usuario eliminado correctamente"})


# -------------------------
# EJECUTAR SERVIDOR
# -------------------------
if __name__ == '__main__':
    app.run(debug=True)
