"""
Script completo para crear y poblar la base de datos sin SQLAlchemy
"""
import sqlite3
import os
from datetime import datetime, timedelta
import random

db_path = os.path.join(os.path.dirname(__file__), 'crm.db')

# Eliminar BD si existe
if os.path.exists(db_path):
    os.remove(db_path)
    print("🗑️  Base de datos anterior eliminada")

# Crear conexión
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# Crear tabla clientes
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

print("✅ Tablas creadas correctamente\n")

# Poblar empresas afiliadas
print("🚚 Creando empresas afiliadas...")
empresas = [
    ("Transportes Express SAS", "contacto@expressbucaramanga.com", "+57 300 123 4567", "Bucaramanga"),
    ("Taxi Metropolitano LTDA", "info@taximetro.com", "+57 301 234 5678", "Bucaramanga"),
    ("Carga y Logística del Oriente", "ventas@cargaoriente.com", "+57 302 345 6789", "Floridablanca"),
    ("Servientrega Regional", "operaciones@servientrega-regional.com", "+57 303 456 7890", "Girón"),
    ("Mudanzas y Transporte Total", "cotizaciones@mudanzastotal.com", "+57 304 567 8901", "Piedecuesta"),
    ("Flota Empresarial del Norte", "gerencia@flotanorte.com", "+57 305 678 9012", "Bucaramanga"),
    ("Taxi Libre Santander", "info@taxilibre-santander.com", "+57 306 789 0123", "Bucaramanga"),
]

for nombre, email, telefono, ciudad in empresas:
    dias_atras = random.randint(10, 365)
    fecha = (datetime.now() - timedelta(days=dias_atras)).strftime('%Y-%m-%d %H:%M:%S')
    direccion = f"Calle {random.randint(10, 100)} #{random.randint(10, 50)}-{random.randint(10, 99)}"
    vehiculos = random.randint(5, 50)
    
    cursor.execute('''
        INSERT INTO clientes (nombre, email, telefono, empresa, direccion, ciudad, pais, tipo, fecha_registro, notas)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (nombre, email, telefono, nombre, direccion, ciudad, "Colombia", "empresa_afiliada", fecha, 
          f"Empresa de transporte con {vehiculos} vehículos disponibles"))

print(f"✅ {len(empresas)} empresas afiliadas creadas\n")

# Poblar clientes
print("👤 Creando clientes...")
clientes = [
    ("María García", "maria.garcia@email.com", "+57 310 111 2222", "Bucaramanga", "Mudanza"),
    ("Carlos Rodríguez", "carlos.r@empresa.com", "+57 311 222 3333", "Bucaramanga", "Carga pesada"),
    ("Almacenes La Economía", "compras@laeconomia.com", "+57 312 333 4444", "Floridablanca", "Transporte de mercancía"),
    ("Laura Martínez", "laura.m@hotmail.com", "+57 313 444 5555", "Girón", "Servicio ejecutivo"),
    ("Distribuidora del Sur", "ventas@distrisur.com", "+57 314 555 6666", "Bucaramanga", "Logística empresarial"),
]

for nombre, email, telefono, ciudad, servicio in clientes:
    dias_atras = random.randint(1, 90)
    fecha = (datetime.now() - timedelta(days=dias_atras)).strftime('%Y-%m-%d %H:%M:%S')
    
    cursor.execute('''
        INSERT INTO clientes (nombre, email, telefono, ciudad, pais, tipo, fecha_registro, notas)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    ''', (nombre, email, telefono, ciudad, "Colombia", "cliente", fecha,
          f"Cliente que necesita servicio de transporte. Solicitud: {servicio}"))

print(f"✅ {len(clientes)} clientes creados\n")

conn.commit()
conn.close()

print("=" * 60)
print("✅ BASE DE DATOS CREADA Y POBLADA EXITOSAMENTE")
print(f"📊 Total: {len(empresas)} empresas afiliadas + {len(clientes)} clientes")
print("=" * 60)
