"""
Script para poblar la base de datos con datos de ejemplo
Versión automática sin confirmaciones
"""
from app import app, db, Cliente, Oportunidad
from datetime import datetime, timedelta
import random

with app.app_context():
    # Limpiar base de datos
    print("🗑️  Limpiando base de datos...")
    Oportunidad.query.delete()
    Cliente.query.delete()
    db.session.commit()
    print("✅ Base de datos limpiada")
    
    # Crear 10 empresas afiliadas
    print("\n🚚 Creando empresas afiliadas...")
    empresas = [
        {"nombre": "Transportes Express SAS", "email": "contacto@expressbucaramanga.com", "telefono": "+57 300 123 4567", "ciudad": "Bucaramanga"},
        {"nombre": "Taxi Metropolitano LTDA", "email": "info@taximetro.com", "telefono": "+57 301 234 5678", "ciudad": "Bucaramanga"},
        {"nombre": "Carga y Logística del Oriente", "email": "ventas@cargaoriente.com", "telefono": "+57 302 345 6789", "ciudad": "Floridablanca"},
        {"nombre": "Servientrega Regional", "email": "operaciones@servientrega-regional.com", "telefono": "+57 303 456 7890", "ciudad": "Girón"},
        {"nombre": "Mudanzas y Transporte Total", "email": "cotizaciones@mudanzastotal.com", "telefono": "+57 304 567 8901", "ciudad": "Piedecuesta"},
    ]
    
    for emp in empresas:
        cliente = Cliente(
            nombre=emp["nombre"],
            email=emp["email"],
            telefono=emp["telefono"],
            empresa=emp["nombre"],
            ciudad=emp["ciudad"],
            pais="Colombia",
            tipo="empresa_afiliada",
            direccion=f"Calle {random.randint(10, 100)} #{random.randint(10, 50)}-{random.randint(10, 99)}",
            fecha_registro=datetime.now() - timedelta(days=random.randint(1, 365)),
            notas=f"Empresa de transporte con {random.randint(5, 50)} vehículos disponibles"
        )
        db.session.add(cliente)
    
    db.session.commit()
    print(f"✅ {len(empresas)} empresas afiliadas creadas")
    
    # Crear 5 clientes
    print("\n👤 Creando clientes...")
    clientes = [
        {"nombre": "María García", "email": "maria.garcia@email.com", "telefono": "+57 310 111 2222", "ciudad": "Bucaramanga"},
        {"nombre": "Carlos Rodríguez", "email": "carlos.r@empresa.com", "telefono": "+57 311 222 3333", "ciudad": "Bucaramanga"},
        {"nombre": "Almacenes La Economía", "email": "compras@laeconomia.com", "telefono": "+57 312 333 4444", "ciudad": "Floridablanca"},
    ]
    
    for cli in clientes:
        cliente = Cliente(
            nombre=cli["nombre"],
            email=cli["email"],
            telefono=cli["telefono"],
            ciudad=cli["ciudad"],
            pais="Colombia",
            tipo="cliente",
            fecha_registro=datetime.now() - timedelta(days=random.randint(1, 90)),
            notas=f"Cliente que necesita servicio de transporte. Solicitud: {random.choice(['Mudanza', 'Carga pesada', 'Transporte de mercancía', 'Servicio ejecutivo'])}"
        )
        db.session.add(cliente)
    
    db.session.commit()
    print(f"✅ {len(clientes)} clientes creados")
    
    print("\n✅ Base de datos poblada exitosamente")
    print(f"📊 Total: {len(empresas)} empresas afiliadas + {len(clientes)} clientes")
