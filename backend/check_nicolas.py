import sqlite3
import os

db_path = os.path.join(os.path.dirname(__file__), 'instance', 'crm.db')
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# Contar por tipo
cursor.execute('SELECT COUNT(*) FROM clientes WHERE tipo = ?', ('cliente',))
total_clientes = cursor.fetchone()[0]

cursor.execute('SELECT COUNT(*) FROM clientes WHERE tipo = ?', ('empresa_afiliada',))
total_empresas = cursor.fetchone()[0]

print("\n" + "="*80)
print("📊 RESUMEN DE LA BASE DE DATOS")
print("="*80)
print(f"\n✅ Total CLIENTES (tipo='cliente'): {total_clientes}")
print(f"✅ Total EMPRESAS AFILIADAS (tipo='empresa_afiliada'): {total_empresas}")
print(f"✅ TOTAL GENERAL: {total_clientes + total_empresas}")

# Buscar a Nicolas
print("\n" + "="*80)
print("🔍 BUSCANDO A NICOLAS ARDILA...")
print("="*80)

cursor.execute("SELECT id, nombre, email, telefono, tipo, fecha_registro FROM clientes WHERE nombre LIKE '%Nicolas%' OR nombre LIKE '%Ardila%'")
nicolas = cursor.fetchall()

if nicolas:
    for cliente in nicolas:
        print(f"\n✅ ENCONTRADO:")
        print(f"   ID: {cliente[0]}")
        print(f"   Nombre: {cliente[1]}")
        print(f"   Email: {cliente[2]}")
        print(f"   Teléfono: {cliente[3]}")
        print(f"   Tipo: {cliente[4]}")
        print(f"   Fecha: {cliente[5]}")
else:
    print("\n❌ NO SE ENCONTRÓ A NICOLAS ARDILA")

# Últimos 5 registros
print("\n" + "="*80)
print("📋 ÚLTIMOS 5 CLIENTES REGISTRADOS")
print("="*80)

cursor.execute('SELECT id, nombre, tipo, fecha_registro FROM clientes ORDER BY id DESC LIMIT 5')
ultimos = cursor.fetchall()

for row in ultimos:
    print(f"\nID: {row[0]}")
    print(f"Nombre: {row[1]}")
    print(f"Tipo: {row[2]}")
    print(f"Fecha: {row[3]}")
    print("-" * 40)

conn.close()

print("\n" + "="*80)
print("💡 RECOMENDACIÓN")
print("="*80)
print("\nSi Nicolas Ardila aparece en la lista pero no en el CRM frontend:")
print("1. Verifica que el backend esté corriendo (puerto 5000)")
print("2. Recarga la página del CRM (F5)")
print("3. Revisa la consola del navegador (F12) para ver errores")
print("4. Haz clic en el botón 'Clientes' (no 'Empresas Afiliadas')")
print("5. Haz clic en el botón de recargar (🔄) en el sidebar")
print("="*80 + "\n")
