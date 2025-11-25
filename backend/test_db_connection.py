"""
Script para verificar qué base de datos está usando Flask
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))

from app import app, db, Cliente, Oportunidad

with app.app_context():
    print("="*60)
    print("VERIFICACIÓN DE BASE DE DATOS")
    print("="*60)
    
    print(f"\nDatabase URI: {app.config['SQLALCHEMY_DATABASE_URI']}")
    
    try:
        clientes = Cliente.query.all()
        print(f"\n✅ Clientes encontrados: {len(clientes)}")
        for c in clientes[:3]:
            print(f"   - {c.nombre} ({c.tipo})")
    except Exception as e:
        print(f"\n❌ Error al consultar clientes: {e}")
    
    try:
        oportunidades = Oportunidad.query.all()
        print(f"\n✅ Oportunidades encontradas: {len(oportunidades)}")
        for o in oportunidades[:3]:
            print(f"   - {o.titulo} (${o.valor})")
    except Exception as e:
        print(f"\n❌ Error al consultar oportunidades: {e}")
    
    print("\n" + "="*60)
