"""
Script para inicializar la base de datos con el nuevo campo 'tipo'
"""
from app import app, db

with app.app_context():
    # Crear todas las tablas
    db.create_all()
    print("✅ Base de datos inicializada correctamente")
    print("✅ Todas las tablas creadas con el campo 'tipo'")
