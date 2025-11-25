"""
Script simple para agregar el campo 'tipo' a la base de datos
"""
import sqlite3
import os

# Ruta a la base de datos
db_path = os.path.join(os.path.dirname(__file__), 'crm.db')

try:
    # Conectar a la base de datos
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Verificar si la columna existe
    cursor.execute("PRAGMA table_info(clientes)")
    columns = [column[1] for column in cursor.fetchall()]
    
    if 'tipo' in columns:
        print("✅ La columna 'tipo' ya existe en la tabla clientes")
    else:
        print("📝 Agregando columna 'tipo' a la tabla clientes...")
        cursor.execute("ALTER TABLE clientes ADD COLUMN tipo VARCHAR(20) DEFAULT 'cliente'")
        conn.commit()
        print("✅ Columna 'tipo' agregada exitosamente")
    
    # Actualizar registros existentes - por defecto empresa_afiliada
    print("📝 Actualizando registros existentes...")
    cursor.execute("UPDATE clientes SET tipo = 'empresa_afiliada' WHERE tipo IS NULL OR tipo = ''")
    conn.commit()
    
    # Mostrar estadísticas
    cursor.execute("SELECT tipo, COUNT(*) FROM clientes GROUP BY tipo")
    stats = cursor.fetchall()
    print("\n📊 Estadísticas:")
    for tipo, count in stats:
        print(f"  {tipo}: {count} registros")
    
    conn.close()
    print("\n✅ Migración completada exitosamente")
    
except Exception as e:
    print(f"❌ Error: {str(e)}")
    if 'conn' in locals():
        conn.close()
