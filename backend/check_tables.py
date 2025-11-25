import sqlite3

conn = sqlite3.connect('crm.db')
cursor = conn.cursor()

# Listar tablas
cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
tables = cursor.fetchall()
print("Tablas en la base de datos:")
for table in tables:
    print(f"  - {table[0]}")
    
# Verificar estructura de oportunidades
print("\nEstructura de la tabla oportunidades:")
try:
    cursor.execute("PRAGMA table_info(oportunidades)")
    columns = cursor.fetchall()
    for col in columns:
        print(f"  {col[1]} ({col[2]})")
except Exception as e:
    print(f"  Error: {e}")

# Contar registros
print("\nCantidad de registros:")
try:
    cursor.execute("SELECT COUNT(*) FROM clientes")
    print(f"  Clientes: {cursor.fetchone()[0]}")
except Exception as e:
    print(f"  Clientes: Error - {e}")

try:
    cursor.execute("SELECT COUNT(*) FROM oportunidades")
    print(f"  Oportunidades: {cursor.fetchone()[0]}")
except Exception as e:
    print(f"  Oportunidades: Error - {e}")

conn.close()
