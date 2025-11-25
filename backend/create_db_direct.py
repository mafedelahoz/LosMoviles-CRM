"""
Script para crear la base de datos directamente con SQL
"""
import sqlite3
import os

db_path = os.path.join(os.path.dirname(__file__), 'crm.db')

# Eliminar BD si existe
if os.path.exists(db_path):
    os.remove(db_path)
    print("🗑️  Base de datos anterior eliminada")

# Crear conexión
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# Crear tabla clientes con el campo tipo
cursor.execute('''
    CREATE TABLE clientes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre VARCHAR(100) NOT NULL,
        email VARCHAR(120) UNIQUE NOT NULL,
        telefono VARCHAR(20),
        empresa VARCHAR(100),
        direccion VARCHAR(200),
        ciudad VARCHAR(50),
        pais VARCHAR(50),
        tipo VARCHAR(20) DEFAULT 'cliente',
        fecha_registro DATETIME DEFAULT CURRENT_TIMESTAMP,
        notas TEXT
    )
''')

# Crear tabla oportunidades
cursor.execute('''
    CREATE TABLE oportunidades (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        titulo VARCHAR(200) NOT NULL,
        descripcion TEXT,
        valor FLOAT NOT NULL,
        estado VARCHAR(50) DEFAULT 'nuevo',
        probabilidad INTEGER DEFAULT 0,
        fecha_creacion DATETIME DEFAULT CURRENT_TIMESTAMP,
        fecha_cierre_estimada DATETIME,
        fecha_cierre_real DATETIME,
        cliente_id INTEGER NOT NULL,
        FOREIGN KEY (cliente_id) REFERENCES clientes (id)
    )
''')

conn.commit()
conn.close()

print("✅ Base de datos creada exitosamente con SQL directo")
print("✅ Tabla 'clientes' con campo 'tipo' creada")
print("✅ Tabla 'oportunidades' creada")
