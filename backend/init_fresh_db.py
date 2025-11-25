"""
Script para inicializar una base de datos completamente nueva
SIN USAR SQLAlchemy, solo SQL puro
"""
import sqlite3
import os

# Eliminar base de datos existente
db_path = 'crm.db'
if os.path.exists(db_path):
    os.remove(db_path)
    print(f"✅ Base de datos {db_path} eliminada")

# Crear conexión
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# Crear tabla clientes con la columna 'tipo'
cursor.execute('''
CREATE TABLE IF NOT EXISTS clientes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre VARCHAR(100) NOT NULL,
    email VARCHAR(120) NOT NULL UNIQUE,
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
CREATE TABLE IF NOT EXISTS oportunidades (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    titulo VARCHAR(200) NOT NULL,
    descripcion TEXT,
    valor REAL NOT NULL,
    estado VARCHAR(50) DEFAULT 'nuevo',
    probabilidad INTEGER DEFAULT 0,
    fecha_creacion DATETIME DEFAULT CURRENT_TIMESTAMP,
    fecha_cierre_estimada DATETIME,
    fecha_cierre_real DATETIME,
    cliente_id INTEGER NOT NULL,
    FOREIGN KEY (cliente_id) REFERENCES clientes (id)
)
''')

print("✅ Tablas creadas correctamente")

# Insertar empresas afiliadas
empresas_afiliadas = [
    ('TransCarga SA', 'contacto@transcarga.com', '+57-300-1234567', 'TransCarga SA', 'Calle 50 #25-30', 'Bogotá', 'Colombia', 'empresa_afiliada', 'Flota de 50 vehículos de carga pesada'),
    ('Rapidito Express', 'info@rapidito.com', '+57-310-2345678', 'Rapidito Express', 'Av. Jiménez #15-45', 'Medellín', 'Colombia', 'empresa_afiliada', 'Especialistas en entregas rápidas urbanas'),
    ('Logística Nacional', 'ventas@loginacional.com', '+57-320-3456789', 'Logística Nacional', 'Carrera 7 #80-20', 'Cali', 'Colombia', 'empresa_afiliada', 'Transporte nacional e internacional'),
    ('Mudanzas Seguras', 'contacto@mudanzasseguras.com', '+57-315-4567890', 'Mudanzas Seguras', 'Calle 100 #15-25', 'Barranquilla', 'Colombia', 'empresa_afiliada', 'Especialistas en mudanzas residenciales y corporativas'),
    ('Carga Express', 'info@cargaexpress.com', '+57-305-5678901', 'Carga Express', 'Av. Caracas #45-67', 'Bogotá', 'Colombia', 'empresa_afiliada', 'Transporte de mercancía pesada y valores'),
    ('TransAndina', 'ventas@transandina.com', '+57-312-6789012', 'TransAndina', 'Calle 80 #30-40', 'Pereira', 'Colombia', 'empresa_afiliada', 'Transporte de carga por carretera'),
    ('Distribuciones Rápidas', 'contacto@distrapidas.com', '+57-318-7890123', 'Distribuciones Rápidas', 'Carrera 15 #90-30', 'Bucaramanga', 'Colombia', 'empresa_afiliada', 'Distribución urbana y regional')
]

for empresa in empresas_afiliadas:
    cursor.execute('''
        INSERT INTO clientes (nombre, email, telefono, empresa, direccion, ciudad, pais, tipo, notas)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', empresa)

print(f"✅ {len(empresas_afiliadas)} empresas afiliadas creadas")

# Insertar clientes (personas que necesitan servicio)
clientes = [
    ('María González', 'maria.gonzalez@email.com', '+57-301-1111111', 'Comercial del Norte', 'Calle 123 #45-67', 'Bogotá', 'Colombia', 'cliente', 'Necesita transporte semanal de mercancía'),
    ('Carlos Rodríguez', 'carlos.rodriguez@email.com', '+57-302-2222222', 'Importadora XYZ', 'Av. El Dorado #30-50', 'Bogotá', 'Colombia', 'cliente', 'Cliente frecuente, envíos internacionales'),
    ('Ana Martínez', 'ana.martinez@email.com', '+57-303-3333333', 'Textiles Andinos', 'Carrera 50 #20-30', 'Medellín', 'Colombia', 'cliente', 'Requiere transporte de textiles semanalmente'),
    ('Juan Pérez', 'juan.perez@email.com', '+57-304-4444444', 'Alimentos del Valle', 'Calle 60 #25-40', 'Cali', 'Colombia', 'cliente', 'Transporte de productos perecederos'),
    ('Laura Sánchez', 'laura.sanchez@email.com', '+57-305-5555555', 'Ferretería Central', 'Av. Santander #40-80', 'Bucaramanga', 'Colombia', 'cliente', 'Necesita transporte de materiales de construcción')
]

for cliente in clientes:
    cursor.execute('''
        INSERT INTO clientes (nombre, email, telefono, empresa, direccion, ciudad, pais, tipo, notas)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', cliente)

print(f"✅ {len(clientes)} clientes creados")

# Commit y cerrar
conn.commit()
conn.close()

print("\n" + "="*60)
print("✅ BASE DE DATOS CREADA Y POBLADA EXITOSAMENTE")
print(f"📊 Total: {len(empresas_afiliadas)} empresas afiliadas + {len(clientes)} clientes")
print("="*60)
