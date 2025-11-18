import sqlite3

DB_NAME = "myDB.db"

# ======================================================
# FUNCIÓN GET → Obtener todos los usuarios
# ======================================================
def get():
    con = sqlite3.connect(DB_NAME)
    con.row_factory = sqlite3.Row  # Permite devolver diccionarios
    cur = con.cursor()

    cur.execute("SELECT * FROM users")
    rows = cur.fetchall()

    con.close()

    # Convertimos cada fila a diccionario
    return [dict(row) for row in rows]


# ======================================================
# FUNCIÓN POST → Crear usuario
# data = {"nombre": "...", "email": "..."}
# ======================================================
def post(data):
    con = sqlite3.connect(DB_NAME)
    cur = con.cursor()

    cur.execute(
        "INSERT INTO users (nombre, email) VALUES (?, ?)",
        (data["nombre"], data["email"])
    )

    con.commit()
    con.close()

    return {"mensaje": "Usuario creado correctamente"}


# ======================================================
# FUNCIÓN PUT → Actualizar usuario
# ======================================================
def put(id, data):
    con = sqlite3.connect(DB_NAME)
    cur = con.cursor()

    cur.execute(
        "UPDATE users SET nombre = ?, email = ? WHERE id = ?",
        (data["nombre"], data["email"], id)
    )

    con.commit()
    con.close()

    return {"mensaje": "Usuario actualizado correctamente"}


# ======================================================
# FUNCIÓN DELETE → Eliminar usuario por ID
# ======================================================
def delete(id):
    con = sqlite3.connect(DB_NAME)
    cur = con.cursor()

    cur.execute("DELETE FROM users WHERE id = ?", (id,))

    con.commit()
    con.close()

    return {"mensaje": "Usuario eliminado correctamente"}
