"""
Script para generar datos de prueba en el backend CRM
Ejecutar: python seed_database.py
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app import app, db, Cliente, Oportunidad
from datetime import datetime, timedelta
import random

def limpiar_base_datos():
    """Eliminar todos los datos existentes"""
    print("🗑️  Limpiando base de datos...")
    with app.app_context():
        Oportunidad.query.delete()
        Cliente.query.delete()
        db.session.commit()
    print("✅ Base de datos limpiada")

def generar_clientes():
    """Generar clientes de prueba"""
    print("\n👥 Generando clientes de prueba...")
    
    clientes_data = [
        # Nuevos Clientes (últimos 7 días)
        {
            'nombre': 'Ana Martínez López',
            'email': 'ana.martinez@techsolutions.es',
            'telefono': '+34 600 111 222',
            'empresa': 'Tech Solutions Madrid',
            'ciudad': 'Madrid',
            'pais': 'España',
            'direccion': 'Calle Serrano 45, 3º A',
            'notas': 'Categoría: Nuevo Cliente. Contactó via WhatsApp interesada en servicios de consultoría IT. Muy entusiasta sobre nuestros productos.',
            'fecha_registro': datetime.now() - timedelta(days=2)
        },
        {
            'nombre': 'Carlos Ruiz Gómez',
            'email': 'carlos.ruiz@innovatech.com',
            'telefono': '+34 611 222 333',
            'empresa': 'InnovaTech',
            'ciudad': 'Barcelona',
            'pais': 'España',
            'direccion': 'Passeig de Gràcia 88',
            'notas': 'Categoría: Nuevo Cliente. Mensaje por WhatsApp preguntando por precios. Startup tecnológica en fase de crecimiento.',
            'fecha_registro': datetime.now() - timedelta(days=1)
        },
        {
            'nombre': 'Laura Sánchez Pérez',
            'email': 'laura.sanchez@digitalplus.es',
            'telefono': '+34 622 333 444',
            'empresa': 'Digital Plus Agency',
            'ciudad': 'Valencia',
            'pais': 'España',
            'direccion': 'Avenida del Puerto 150',
            'notas': 'Categoría: Nuevo Cliente. Chat de WhatsApp sobre desarrollo web. Agencia digital buscando partner tecnológico.',
            'fecha_registro': datetime.now() - timedelta(days=3)
        },
        {
            'nombre': 'Miguel Ángel Torres',
            'email': 'miguel.torres@empresarial.com',
            'telefono': '+34 633 444 555',
            'empresa': 'Consultora Empresarial SL',
            'ciudad': 'Sevilla',
            'pais': 'España',
            'direccion': 'Plaza Nueva 8',
            'notas': 'Categoría: Nuevo Cliente. Recomendado por cliente existente. Interesado en ERP.',
            'fecha_registro': datetime.now() - timedelta(days=5)
        },
        
        # Posibles Clientes (7-30 días)
        {
            'nombre': 'Patricia González Ruiz',
            'email': 'patricia.gonzalez@retail24.es',
            'telefono': '+34 644 555 666',
            'empresa': 'Retail 24 Stores',
            'ciudad': 'Málaga',
            'pais': 'España',
            'direccion': 'Calle Larios 12',
            'notas': 'Categoría: Posible Cliente. En fase de evaluación de propuesta. Cadena de retail con 15 tiendas.',
            'fecha_registro': datetime.now() - timedelta(days=15)
        },
        {
            'nombre': 'Roberto Fernández Castro',
            'email': 'roberto.fernandez@logistics.es',
            'telefono': '+34 655 666 777',
            'empresa': 'Smart Logistics',
            'ciudad': 'Zaragoza',
            'pais': 'España',
            'direccion': 'Polígono Industrial Norte',
            'notas': 'Categoría: Posible Cliente. Ha solicitado demo del producto. Empresa de logística en expansión.',
            'fecha_registro': datetime.now() - timedelta(days=20)
        },
        {
            'nombre': 'Isabel Moreno Díaz',
            'email': 'isabel.moreno@consulting.com',
            'telefono': '+34 666 777 888',
            'empresa': 'Moreno Consulting Group',
            'ciudad': 'Bilbao',
            'pais': 'España',
            'direccion': 'Gran Vía 45',
            'notas': 'Categoría: Posible Cliente. Reunión pendiente próxima semana. Consultora con 50 empleados.',
            'fecha_registro': datetime.now() - timedelta(days=12)
        },
        {
            'nombre': 'Javier López Martín',
            'email': 'javier.lopez@foodgroup.es',
            'telefono': '+34 677 888 999',
            'empresa': 'Food Group España',
            'ciudad': 'Murcia',
            'pais': 'España',
            'direccion': 'Ronda Sur 89',
            'notas': 'Categoría: Posible Cliente. Interesado en soluciones de gestión de inventario para restaurantes.',
            'fecha_registro': datetime.now() - timedelta(days=25)
        },
        
        # Clientes Antiguos (más de 30 días)
        {
            'nombre': 'María Carmen Vega Ruiz',
            'email': 'mcarmen.vega@acmecorp.es',
            'telefono': '+34 688 999 000',
            'empresa': 'Acme Corporation',
            'ciudad': 'Madrid',
            'pais': 'España',
            'direccion': 'Paseo de la Castellana 200',
            'notas': 'Categoría: Cliente Antiguo. Cliente recurrente desde 2023. Muy satisfecho con el servicio. Corporación líder en su sector.',
            'fecha_registro': datetime.now() - timedelta(days=365)
        },
        {
            'nombre': 'Francisco José Ramírez',
            'email': 'fjose.ramirez@techventures.com',
            'telefono': '+34 699 000 111',
            'empresa': 'Tech Ventures Capital',
            'ciudad': 'Barcelona',
            'pais': 'España',
            'direccion': 'Diagonal 550',
            'notas': 'Categoría: Cliente Antiguo. Cliente desde hace 2 años. Inversiones en startups tecnológicas.',
            'fecha_registro': datetime.now() - timedelta(days=730)
        },
        {
            'nombre': 'Elena Jiménez García',
            'email': 'elena.jimenez@manufacturing.es',
            'telefono': '+34 600 111 222',
            'empresa': 'Advanced Manufacturing SL',
            'ciudad': 'Valencia',
            'pais': 'España',
            'direccion': 'Polígono Industrial Este',
            'notas': 'Categoría: Cliente Antiguo. Renovación de contrato anual exitosa. Empresa manufacturera con certificación ISO.',
            'fecha_registro': datetime.now() - timedelta(days=500)
        },
        {
            'nombre': 'Alberto Martín Santos',
            'email': 'alberto.martin@education.es',
            'telefono': '+34 611 222 333',
            'empresa': 'Education Online Platform',
            'ciudad': 'Granada',
            'pais': 'España',
            'direccion': 'Camino de Ronda 100',
            'notas': 'Categoría: Cliente Antiguo. Cliente fidelizado con múltiples proyectos completados. Plataforma educativa online.',
            'fecha_registro': datetime.now() - timedelta(days=180)
        },
        {
            'nombre': 'Cristina Delgado Morales',
            'email': 'cristina.delgado@healthcare.es',
            'telefono': '+34 622 333 444',
            'empresa': 'HealthCare Solutions',
            'ciudad': 'Alicante',
            'pais': 'España',
            'direccion': 'Avenida Alfonso X El Sabio 25',
            'notas': 'Categoría: Cliente Antiguo. Cliente VIP del sector salud. Excelente relación comercial.',
            'fecha_registro': datetime.now() - timedelta(days=450)
        },
        {
            'nombre': 'David Herrera Ortiz',
            'email': 'david.herrera@finance.com',
            'telefono': '+34 633 444 555',
            'empresa': 'Global Finance Partners',
            'ciudad': 'Madrid',
            'pais': 'España',
            'direccion': 'Calle Alcalá 567',
            'notas': 'Categoría: Cliente Antiguo. Sector financiero. Cliente estratégico con alto volumen de negocio.',
            'fecha_registro': datetime.now() - timedelta(days=600)
        },
        {
            'nombre': 'Silvia Romero Navarro',
            'email': 'silvia.romero@ecommerce.es',
            'telefono': '+34 644 555 666',
            'empresa': 'E-Commerce España',
            'ciudad': 'Sevilla',
            'pais': 'España',
            'direccion': 'Calle Betis 45',
            'notas': 'Categoría: Cliente Antiguo. Plataforma de comercio electrónico. Cliente con crecimiento constante.',
            'fecha_registro': datetime.now() - timedelta(days=280)
        }
    ]
    
    clientes_creados = []
    with app.app_context():
        for data in clientes_data:
            cliente = Cliente(**data)
            db.session.add(cliente)
            clientes_creados.append(cliente)
        
        db.session.commit()
        print(f"✅ {len(clientes_creados)} clientes creados")
    
    return clientes_creados

def generar_oportunidades():
    """Generar oportunidades de venta para los clientes"""
    print("\n💼 Generando oportunidades de venta...")
    
    estados_posibles = ['nuevo', 'contactado', 'propuesta', 'negociacion', 'ganado', 'perdido']
    
    oportunidades_templates = [
        {'titulo': 'Implementación ERP Completo', 'valor_base': 50000, 'descripcion': 'Sistema ERP con módulos de contabilidad, inventario, RRHH y CRM integrado'},
        {'titulo': 'Desarrollo Aplicación Móvil', 'valor_base': 30000, 'descripcion': 'App nativa iOS y Android con backend cloud'},
        {'titulo': 'Consultoría IT Anual', 'valor_base': 25000, 'descripcion': 'Servicio de consultoría y soporte técnico por 12 meses'},
        {'titulo': 'Migración a Cloud', 'valor_base': 40000, 'descripcion': 'Migración completa de infraestructura a AWS/Azure'},
        {'titulo': 'Desarrollo Web Corporativo', 'valor_base': 15000, 'descripcion': 'Sitio web responsive con CMS personalizado'},
        {'titulo': 'Sistema de BI y Analytics', 'valor_base': 35000, 'descripcion': 'Implementación de Business Intelligence y dashboards'},
        {'titulo': 'Auditoría de Ciberseguridad', 'valor_base': 12000, 'descripcion': 'Análisis completo de seguridad y plan de mejora'},
        {'titulo': 'Automatización de Procesos', 'valor_base': 20000, 'descripcion': 'RPA y automatización de flujos de trabajo'},
        {'titulo': 'Licencias Software Empresarial', 'valor_base': 8000, 'descripcion': 'Paquete de licencias anuales'},
        {'titulo': 'Formación y Capacitación', 'valor_base': 6000, 'descripcion': 'Programa de formación para equipos'},
    ]
    
    oportunidades_creadas = []
    with app.app_context():
        clientes = Cliente.query.all()
        
        for cliente in clientes:
            # Clientes antiguos tienen más oportunidades
            num_oportunidades = random.randint(2, 4) if 'Antiguo' in (cliente.notas or '') else random.randint(1, 2)
            
            for j in range(num_oportunidades):
                template = random.choice(oportunidades_templates)
                
                # Determinar estado basado en el tipo de cliente
                notas = cliente.notas or ''
                if 'Nuevo' in notas:
                    estado = random.choice(['nuevo', 'contactado'])
                    probabilidad = random.randint(20, 50)
                elif 'Posible' in notas:
                    estado = random.choice(['contactado', 'propuesta', 'negociacion'])
                    probabilidad = random.randint(50, 80)
                else:  # Cliente Antiguo
                    estado = random.choice(['propuesta', 'negociacion', 'ganado'])
                    probabilidad = random.randint(70, 100)
                
                # Variación en el valor
                valor = template['valor_base'] * random.uniform(0.8, 1.3)
                
                # Fechas
                dias_atras = random.randint(1, 60)
                fecha_creacion = datetime.now() - timedelta(days=dias_atras)
                fecha_cierre_estimada = datetime.now() + timedelta(days=random.randint(15, 90))
                fecha_cierre_real = datetime.now() - timedelta(days=random.randint(1, 30)) if estado == 'ganado' else None
                
                oportunidad = Oportunidad(
                    titulo=f"{template['titulo']} - {cliente.empresa}",
                    descripcion=template['descripcion'],
                    valor=round(valor, 2),
                    estado=estado,
                    probabilidad=probabilidad,
                    fecha_creacion=fecha_creacion,
                    fecha_cierre_estimada=fecha_cierre_estimada,
                    fecha_cierre_real=fecha_cierre_real,
                    cliente_id=cliente.id
                )
                
                db.session.add(oportunidad)
                oportunidades_creadas.append(oportunidad)
        
        db.session.commit()
        print(f"✅ {len(oportunidades_creadas)} oportunidades creadas")
    
    return oportunidades_creadas

def mostrar_resumen():
    """Mostrar resumen de datos generados"""
    print("\n" + "="*60)
    print("📊 RESUMEN DE DATOS GENERADOS")
    print("="*60)
    
    with app.app_context():
        total_clientes = Cliente.query.count()
        total_oportunidades = Oportunidad.query.count()
        
        nuevos = Cliente.query.filter(Cliente.notas.contains('Nuevo Cliente')).count()
        posibles = Cliente.query.filter(Cliente.notas.contains('Posible Cliente')).count()
        antiguos = Cliente.query.filter(Cliente.notas.contains('Antiguo')).count()
        
        oportunidades_ganadas = Oportunidad.query.filter_by(estado='ganado').all()
        valor_ganado = sum(op.valor for op in oportunidades_ganadas)
        
        oportunidades_activas = Oportunidad.query.filter(
            Oportunidad.estado.in_(['nuevo', 'contactado', 'propuesta', 'negociacion'])
        ).all()
        valor_potencial = sum(op.valor for op in oportunidades_activas)
        
        print(f"\n👥 CLIENTES:")
        print(f"   • Total: {total_clientes}")
        print(f"   • Nuevos Clientes: {nuevos}")
        print(f"   • Posibles Clientes: {posibles}")
        print(f"   • Clientes Antiguos: {antiguos}")
        
        print(f"\n💼 OPORTUNIDADES:")
        print(f"   • Total: {total_oportunidades}")
        print(f"   • Ganadas: {len(oportunidades_ganadas)}")
        print(f"   • Activas: {len(oportunidades_activas)}")
        
        print(f"\n💰 VALORES:")
        print(f"   • Valor Ganado: €{valor_ganado:,.2f}")
        print(f"   • Valor Potencial: €{valor_potencial:,.2f}")
        
        print("\n" + "="*60)
        print("✅ Base de datos poblada exitosamente")
        print("="*60)
        print(f"\n🌐 Accede al backend en: http://localhost:5000")
        print(f"🌐 Accede al frontend en: http://localhost:3000")
        print(f"\n💡 Presiona el botón 🔄 en el frontend para recargar los datos")

def main():
    print("="*60)
    print("🚀 GENERADOR DE DATOS DE PRUEBA - CRM")
    print("="*60)
    
    respuesta = input("\n⚠️  ¿Deseas limpiar la base de datos actual? (s/n): ")
    if respuesta.lower() == 's':
        limpiar_base_datos()
    
    generar_clientes()
    generar_oportunidades()
    mostrar_resumen()
    
    print("\n✨ ¡Proceso completado!")

if __name__ == '__main__':
    main()
