import sqlite3
import os

print("=== EJECUTANDO create_db.py ===")

# Mostrar carpeta actual
print("Carpeta actual:", os.getcwd())

# Verificar si existe structureDB.sql
if not os.path.exists("structureDB.sql"):
    print("ERROR: No se encontró structureDB.sql")
    exit()

# Crear/conectar base de datos
try:
    con = sqlite3.connect("myDB.db")
    print("Conexión creada (o base creada) myDB.db")
except Exception as e:
    print("ERROR al crear la base de datos:", e)
    exit()

# Leer script SQL
try:
    with open("structureDB.sql", "r", encoding="utf-8") as file:
        sql_script = file.read()
        print("Script SQL leído correctamente")
except Exception as e:
    print("ERROR al leer structureDB.sql:", e)
    exit()

# Ejecutar script
try:
    con.executescript(sql_script)
    con.commit()
    print("Script SQL ejecutado correctamente")
except Exception as e:
    print("ERROR al ejecutar script SQL:", e)
    exit()

con.close()
print("Base de datos creada exitosamente 🎉")
