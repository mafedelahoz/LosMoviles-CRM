import sqlite3
import os

# Ruta a la base de datos
db_path = os.path.join(os.path.dirname(__file__), 'instance', 'crm.db')

# Conectar a la base de datos
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# Obtener todos los clientes ordenados por ID (más recientes primero)
cursor.execute("""
    SELECT id, nombre, email, telefono, tipo
    FROM clientes 
    ORDER BY id DESC 
    LIMIT 10
""")

clientes = cursor.fetchall()

print("\n" + "="*80)
print("ÚLTIMOS 10 CLIENTES EN LA BASE DE DATOS")
print("="*80)

if clientes:
    for cliente in clientes:
        print(f"\nID: {cliente[0]}")
        print(f"Nombre: {cliente[1]}")
        print(f"Email: {cliente[2]}")
        print(f"Teléfono: {cliente[3]}")
        print(f"Tipo: {cliente[4]}")
        print(f"Fecha: {cliente[5]}")
        print("-" * 80)
else:
    print("\nNo hay clientes en la base de datos")

# Contar total de clientes
cursor.execute("SELECT COUNT(*) FROM clientes")
total = cursor.fetchone()[0]
print(f"\nTOTAL DE CLIENTES: {total}")

conn.close()
