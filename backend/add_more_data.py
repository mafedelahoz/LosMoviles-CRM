"""
Script para agregar más datos de prueba a la base de datos existente
"""
import sqlite3
from datetime import datetime, timedelta

db_path = 'crm.db'
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

print("="*60)
print("🚖 AGREGANDO MÁS DATOS AL CRM")
print("="*60)

# Verificar datos existentes
cursor.execute("SELECT COUNT(*) FROM clientes WHERE tipo='empresa_afiliada'")
empresas_existentes = cursor.fetchone()[0]
cursor.execute("SELECT COUNT(*) FROM clientes WHERE tipo='cliente'")
clientes_existentes = cursor.fetchone()[0]

print(f"\n📊 Datos actuales:")
print(f"   • Empresas afiliadas: {empresas_existentes}")
print(f"   • Clientes: {clientes_existentes}")

# AGREGAR MÁS EMPRESAS AFILIADAS
print("\n🚖 Agregando más empresas afiliadas...")

empresas_nuevas = [
    # En Proceso (< 7 días)
    ('TransRápido Bucaramanga', 'gerencia@transrapido.com.co', '+57 320 555 1001', 'TransRápido S.A.S', 'Carrera 27 #45-23', 'Bucaramanga', 'Colombia', 'empresa_afiliada', 
     (datetime.now() - timedelta(days=2)).strftime('%Y-%m-%d %H:%M:%S'),
     'Flota de 25 vehículos interesada en afiliarse. Empresa familiar con 10 años de experiencia.'),
    
    ('Taxis Unidos Santander', 'contacto@taxisunidos.com.co', '+57 315 444 2002', 'Taxis Unidos del Santander', 'Calle 36 #19-45', 'Bucaramanga', 'Colombia', 'empresa_afiliada',
     (datetime.now() - timedelta(days=4)).strftime('%Y-%m-%d %H:%M:%S'),
     'Cooperativa de taxistas con 40 vehículos. Buscan modernizar sus operaciones.'),
    
    ('Expreso Cúcuta', 'admin@expresocucuta.com', '+57 310 888 3003', 'Expreso Cúcuta Ltda.', 'Avenida 0 #12-34', 'Cúcuta', 'Colombia', 'empresa_afiliada',
     (datetime.now() - timedelta(days=6)).strftime('%Y-%m-%d %H:%M:%S'),
     'Transporte intermunicipal con 15 vehículos. Quieren integrar su flota a la plataforma.'),
    
    # En Negociación (7-30 días)
    ('Coopetrans Piedecuesta', 'gerencia@coopetrans.com.co', '+57 321 666 5005', 'Cooperativa Coopetrans', 'Calle 10 #8-22', 'Piedecuesta', 'Colombia', 'empresa_afiliada',
     (datetime.now() - timedelta(days=12)).strftime('%Y-%m-%d %H:%M:%S'),
     '35 vehículos. Evaluando costos de afiliación y comisiones.'),
    
    ('Trans Floridablanca', 'contacto@transflorida.com', '+57 314 555 6006', 'Trans Floridablanca S.A.', 'Carrera 9 #25-50', 'Floridablanca', 'Colombia', 'empresa_afiliada',
     (datetime.now() - timedelta(days=18)).strftime('%Y-%m-%d %H:%M:%S'),
     'Flota de 28 taxis. Negociando términos contractuales.'),
    
    # Afiliados Activos (> 30 días)
    ('Transportes Metropolitanos', 'gerencia@transmetro.com.co', '+57 320 111 9001', 'Transportes Metropolitanos S.A.', 'Avenida Quebradaseca #25-40', 'Bucaramanga', 'Colombia', 'empresa_afiliada',
     (datetime.now() - timedelta(days=365)).strftime('%Y-%m-%d %H:%M:%S'),
     'Socio estratégico con 80 vehículos. Excelente desempeño y cumplimiento.'),
    
    ('Taxis Oro', 'admin@taxisoro.com.co', '+57 315 222 9002', 'Taxis Oro del Oriente', 'Calle 45 #27-08', 'Bucaramanga', 'Colombia', 'empresa_afiliada',
     (datetime.now() - timedelta(days=730)).strftime('%Y-%m-%d %H:%M:%S'),
     '65 taxis afiliados desde hace 2 años. Alta calificación de usuarios.'),
]

count_empresas = 0
for empresa in empresas_nuevas:
    try:
        cursor.execute('''
            INSERT OR IGNORE INTO clientes (nombre, email, telefono, empresa, direccion, ciudad, pais, tipo, fecha_registro, notas)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', empresa)
        if cursor.rowcount > 0:
            count_empresas += 1
    except Exception as e:
        print(f"⚠️  Error con {empresa[0]}: {e}")

print(f"✅ {count_empresas} empresas afiliadas agregadas")

# AGREGAR MÁS CLIENTES
print("\n👥 Agregando más clientes...")

clientes_nuevos = [
    # Nuevos (< 7 días)
    ('María Fernández', 'maria.fernandez@email.com', '+57 320 111 0001', 'Particular', 'Carrera 27 #38-15', 'Bucaramanga', 'Colombia', 'cliente',
     (datetime.now() - timedelta(days=1)).strftime('%Y-%m-%d %H:%M:%S'),
     'Cliente nuevo. Solicitó servicio al aeropuerto. Primera experiencia con la plataforma.'),
    
    ('Carlos Rodríguez', 'carlos.r@email.com', '+57 315 222 0002', 'Tech Solutions SAS', 'Calle 45 #29-40', 'Bucaramanga', 'Colombia', 'cliente',
     (datetime.now() - timedelta(days=3)).strftime('%Y-%m-%d %H:%M:%S'),
     'Gerente de operaciones. Interesado en servicio corporativo mensual para empleados.'),
    
    # Posibles (7-30 días)
    ('Roberto Gómez', 'roberto.gomez@email.com', '+57 318 444 0004', 'Clínica San Rafael', 'Avenida González #20-50', 'Bucaramanga', 'Colombia', 'cliente',
     (datetime.now() - timedelta(days=10)).strftime('%Y-%m-%d %H:%M:%S'),
     'Director administrativo. Evaluando contrato para transporte de pacientes. Pendiente cotización final.'),
    
    ('Laura Pérez', 'laura.perez@email.com', '+57 321 555 0005', 'Eventos & Catering Ltda', 'Calle 8 #12-35', 'Piedecuesta', 'Colombia', 'cliente',
     (datetime.now() - timedelta(days=15)).strftime('%Y-%m-%d %H:%M:%S'),
     'Organizadora de eventos. Necesita transporte para eventos corporativos. Negociando tarifas especiales.'),
    
    # Antiguos (> 30 días)
    ('Andrés Mendoza', 'andres.mendoza@email.com', '+57 319 888 0008', 'Industrias Metalmecánicas SAS', 'Zona Industrial Chimitá', 'Bucaramanga', 'Colombia', 'cliente',
     (datetime.now() - timedelta(days=180)).strftime('%Y-%m-%d %H:%M:%S'),
     'Cliente frecuente. Usa servicio diario para transporte de personal. Excelente historial de pago.'),
    
    ('Claudia Torres', 'claudia.torres@email.com', '+57 320 999 0009', 'Centro Comercial Cacique', 'Carrera 27 #42-27', 'Bucaramanga', 'Colombia', 'cliente',
     (datetime.now() - timedelta(days=450)).strftime('%Y-%m-%d %H:%M:%S'),
     'Administradora de centro comercial. Cliente VIP. Contrato anual para mensajería y transporte ejecutivo.'),
    
    ('Diego Silva', 'diego.silva@email.com', '+57 315 000 0010', 'Particular', 'Urbanización Lagos del Cacique', 'Floridablanca', 'Colombia', 'cliente',
     (datetime.now() - timedelta(days=730)).strftime('%Y-%m-%d %H:%M:%S'),
     'Cliente leal desde hace 2 años. Usa servicio 3-4 veces por semana para trabajo. Siempre puntual.'),
]

count_clientes = 0
for cliente in clientes_nuevos:
    try:
        cursor.execute('''
            INSERT OR IGNORE INTO clientes (nombre, email, telefono, empresa, direccion, ciudad, pais, tipo, fecha_registro, notas)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', cliente)
        if cursor.rowcount > 0:
            count_clientes += 1
    except Exception as e:
        print(f"⚠️  Error con {cliente[0]}: {e}")

print(f"✅ {count_clientes} clientes agregados")

# Agregar algunos servicios/oportunidades
print("\n📦 Agregando servicios...")

# Obtener IDs de clientes
cursor.execute("SELECT id FROM clientes LIMIT 10")
cliente_ids = [row[0] for row in cursor.fetchall()]

servicios = [
    ('Servicio Urbano - Centro a Cabecera', 'Servicio de taxi urbano zona centro a Cabecera del Llano', 15000, 'nuevo', 30),
    ('Transporte Aeropuerto Palonegro', 'Servicio aeropuerto con vehículo ejecutivo', 45000, 'contactado', 50),
    ('Transporte Turístico - Chicamocha', 'Tour completo al Cañón del Chicamocha (8 pasajeros)', 280000, 'propuesta', 70),
    ('Servicio Empresarial Mensual', 'Contrato mensual transporte ejecutivo', 850000, 'negociacion', 85),
    ('Mudanza Local', 'Servicio de mudanza con camión pequeño', 120000, 'ganado', 100),
]

count_servicios = 0
for i, servicio in enumerate(servicios):
    cliente_id = cliente_ids[i % len(cliente_ids)]
    fecha_creacion = (datetime.now() - timedelta(days=i*5)).strftime('%Y-%m-%d %H:%M:%S')
    
    cursor.execute('''
        INSERT INTO oportunidades (titulo, descripcion, valor, estado, probabilidad, fecha_creacion, cliente_id)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', (*servicio, fecha_creacion, cliente_id))
    count_servicios += 1

print(f"✅ {count_servicios} servicios agregados")

# Commit y mostrar resumen
conn.commit()

# Mostrar resumen final
cursor.execute("SELECT COUNT(*) FROM clientes WHERE tipo='empresa_afiliada'")
total_empresas = cursor.fetchone()[0]
cursor.execute("SELECT COUNT(*) FROM clientes WHERE tipo='cliente'")
total_clientes = cursor.fetchone()[0]
cursor.execute("SELECT COUNT(*) FROM oportunidades")
total_servicios = cursor.fetchone()[0]

conn.close()

print("\n" + "="*60)
print("📊 RESUMEN FINAL")
print("="*60)
print(f"🚖 Empresas Afiliadas: {total_empresas}")
print(f"👥 Clientes: {total_clientes}")
print(f"📦 Servicios: {total_servicios}")
print("="*60)
print("✅ ¡Datos agregados exitosamente!")
print("🌐 Recarga el frontend (http://localhost:8080) para ver los cambios")
print("💡 Presiona el botón 🔄 en el frontend")
