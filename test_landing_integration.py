"""
Script para verificar si los datos del landing llegan al CRM
"""
import sqlite3
import os
from datetime import datetime, timedelta

# Ruta a la base de datos
db_path = os.path.join(os.path.dirname(__file__), 'backend', 'instance', 'crm.db')

# Conectar a la base de datos
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

print("\n" + "="*80)
print("VERIFICANDO INTEGRACIÓN LANDING → CRM")
print("="*80)

# Obtener clientes creados en los últimos 30 minutos
hace_30_min = datetime.now() - timedelta(minutes=30)
fecha_filtro = hace_30_min.strftime('%Y-%m-%d %H:%M:%S')

cursor.execute("""
    SELECT id, nombre, email, telefono, empresa, tipo, fecha_registro, notas
    FROM clientes 
    WHERE fecha_registro >= ?
    ORDER BY fecha_registro DESC 
    LIMIT 20
""", (fecha_filtro,))

clientes_recientes = cursor.fetchall()

print(f"\n✅ CLIENTES REGISTRADOS EN LOS ÚLTIMOS 30 MINUTOS: {len(clientes_recientes)}")
print("="*80)

if clientes_recientes:
    for cliente in clientes_recientes:
        print(f"\nID: {cliente[0]}")
        print(f"Nombre: {cliente[1]}")
        print(f"Email: {cliente[2]}")
        print(f"Teléfono: {cliente[3]}")
        print(f"Empresa: {cliente[4]}")
        print(f"Tipo: {cliente[5]}")
        print(f"Fecha: {cliente[6]}")
        print(f"Notas: {cliente[7][:100]}..." if cliente[7] and len(cliente[7]) > 100 else f"Notas: {cliente[7]}")
        print("-" * 80)
else:
    print("\n⚠️  NO HAY CLIENTES REGISTRADOS EN LOS ÚLTIMOS 30 MINUTOS")
    print("\nEsto indica que:")
    print("  1. El landing no está enviando datos al CRM")
    print("  2. El servidor del landing no está corriendo")
    print("  3. Hay un error en la integración")

# Obtener total de clientes
cursor.execute("SELECT COUNT(*) FROM clientes")
total = cursor.fetchone()[0]
print(f"\n📊 TOTAL DE CLIENTES EN LA BASE DE DATOS: {total}")

# Obtener clientes por tipo
cursor.execute("SELECT tipo, COUNT(*) FROM clientes GROUP BY tipo")
tipos = cursor.fetchall()
print(f"\n📈 DISTRIBUCIÓN POR TIPO:")
for tipo, count in tipos:
    print(f"  - {tipo}: {count}")

conn.close()

print("\n" + "="*80)
print("RECOMENDACIONES:")
print("="*80)
print("1. Asegúrate de que el backend (app.py) esté corriendo en http://localhost:5000")
print("2. Asegúrate de que el landing (chat-server.py) esté corriendo en http://localhost:5001")
print("3. Verifica que no haya errores de CORS en la consola del navegador")
print("4. Prueba el chat del landing para generar un nuevo cliente")
print("="*80 + "\n")
