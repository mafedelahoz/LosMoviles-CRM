"""
Script de migración para agregar el campo 'tipo' a la tabla clientes
"""
from app import app, db, Cliente
import sys

def migrate():
    with app.app_context():
        try:
            # Verificar si la columna ya existe
            inspector = db.inspect(db.engine)
            columns = [col['name'] for col in inspector.get_columns('clientes')]
            
            if 'tipo' in columns:
                print("✅ La columna 'tipo' ya existe en la tabla clientes")
                return
            
            # Agregar la columna tipo
            print("📝 Agregando columna 'tipo' a la tabla clientes...")
            with db.engine.connect() as conn:
                conn.execute(db.text("ALTER TABLE clientes ADD COLUMN tipo VARCHAR(20) DEFAULT 'cliente'"))
                conn.commit()
            
            print("✅ Columna 'tipo' agregada exitosamente")
            
            # Actualizar registros existentes basándose en el contenido de 'notas' o 'empresa'
            print("📝 Actualizando registros existentes...")
            clientes = Cliente.query.all()
            
            for cliente in clientes:
                # Si tiene muchos datos de empresa de transporte, probablemente es empresa_afiliada
                if cliente.empresa and (cliente.notas and 'vehículo' in cliente.notas.lower()):
                    cliente.tipo = 'empresa_afiliada'
                else:
                    cliente.tipo = 'cliente'
            
            db.session.commit()
            print(f"✅ Se actualizaron {len(clientes)} registros")
            print("✅ Migración completada exitosamente")
            
        except Exception as e:
            print(f"❌ Error durante la migración: {str(e)}")
            db.session.rollback()
            sys.exit(1)

if __name__ == '__main__':
    migrate()
