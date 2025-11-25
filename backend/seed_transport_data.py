"""
Script para poblar la base de datos con datos de empresas de transporte
Adaptado para Los Móviles - Plataforma de servicios de transporte
"""

import sys
import os
from datetime import datetime, timedelta
import random

# Agregar el directorio actual al path
sys.path.insert(0, os.path.dirname(__file__))

from app import app, db, Cliente, Oportunidad

def limpiar_base_datos():
    """Limpiar todos los datos existentes"""
    print("\n🗑️  Limpiando base de datos...")
    with app.app_context():
        Oportunidad.query.delete()
        Cliente.query.delete()
        db.session.commit()
    print("✅ Base de datos limpiada")

def generar_clientes_regulares():
    """Generar clientes regulares (personas que solicitan servicios)"""
    print("\n👥 Generando clientes regulares...")
    
    clientes_data = [
        # En Proceso (nuevo - menos de 7 días)
        {
            'nombre': 'María Fernández',
            'email': 'maria.fernandez@email.com',
            'telefono': '+57 320 111 0001',
            'empresa': 'Particular',
            'ciudad': 'Bucaramanga',
            'pais': 'Colombia',
            'direccion': 'Carrera 27 #38-15',
            'notas': 'Cliente nuevo. Solicitó servicio al aeropuerto. Primera experiencia con la plataforma.',
            'fecha_registro': datetime.now() - timedelta(days=1)
        },
        {
            'nombre': 'Carlos Rodríguez',
            'email': 'carlos.r@email.com',
            'telefono': '+57 315 222 0002',
            'empresa': 'Tech Solutions SAS',
            'ciudad': 'Bucaramanga',
            'pais': 'Colombia',
            'direccion': 'Calle 45 #29-40',
            'notas': 'Gerente de operaciones. Interesado en servicio corporativo mensual para empleados.',
            'fecha_registro': datetime.now() - timedelta(days=3)
        },
        {
            'nombre': 'Ana López Martínez',
            'email': 'ana.lopez@email.com',
            'telefono': '+57 310 333 0003',
            'empresa': 'Comercial El Progreso',
            'ciudad': 'Floridablanca',
            'pais': 'Colombia',
            'direccion': 'Carrera 9 #15-28',
            'notas': 'Dueña de comercio. Necesita transporte de mercancía semanal.',
            'fecha_registro': datetime.now() - timedelta(days=5)
        },
        
        # En Negociación (posible - 7 a 30 días)
        {
            'nombre': 'Roberto Gómez',
            'email': 'roberto.gomez@email.com',
            'telefono': '+57 318 444 0004',
            'empresa': 'Clínica San Rafael',
            'ciudad': 'Bucaramanga',
            'pais': 'Colombia',
            'direccion': 'Avenida González #20-50',
            'notas': 'Director administrativo. Evaluando contrato para transporte de pacientes. Pendiente cotización final.',
            'fecha_registro': datetime.now() - timedelta(days=10)
        },
        {
            'nombre': 'Laura Pérez',
            'email': 'laura.perez@email.com',
            'telefono': '+57 321 555 0005',
            'empresa': 'Eventos & Catering Ltda',
            'ciudad': 'Piedecuesta',
            'pais': 'Colombia',
            'direccion': 'Calle 8 #12-35',
            'notas': 'Organizadora de eventos. Necesita transporte para eventos corporativos. Negociando tarifas especiales.',
            'fecha_registro': datetime.now() - timedelta(days=15)
        },
        {
            'nombre': 'Jorge Ramírez',
            'email': 'jorge.ramirez@email.com',
            'telefono': '+57 314 666 0006',
            'empresa': 'Universidad del Oriente',
            'ciudad': 'Bucaramanga',
            'pais': 'Colombia',
            'direccion': 'Carrera 33 #48-10',
            'notas': 'Coordinador de logística. Interesado en rutas universitarias para estudiantes. En revisión de propuesta.',
            'fecha_registro': datetime.now() - timedelta(days=20)
        },
        {
            'nombre': 'Patricia Morales',
            'email': 'patricia.morales@email.com',
            'telefono': '+57 317 777 0007',
            'empresa': 'Hotel Boutique Santander',
            'ciudad': 'Girón',
            'pais': 'Colombia',
            'direccion': 'Calle Real #15-40',
            'notas': 'Gerente de hotel. Requiere servicio de transporte para huéspedes. Pendiente de aprobación presupuestal.',
            'fecha_registro': datetime.now() - timedelta(days=25)
        },
        
        # Clientes Activos (antiguos - más de 30 días)
        {
            'nombre': 'Andrés Mendoza',
            'email': 'andres.mendoza@email.com',
            'telefono': '+57 319 888 0008',
            'empresa': 'Industrias Metalmecánicas SAS',
            'ciudad': 'Bucaramanga',
            'pais': 'Colombia',
            'direccion': 'Zona Industrial Chimitá',
            'notas': 'Cliente frecuente. Usa servicio diario para transporte de personal. Excelente historial de pago.',
            'fecha_registro': datetime.now() - timedelta(days=180)
        },
        {
            'nombre': 'Claudia Torres',
            'email': 'claudia.torres@email.com',
            'telefono': '+57 320 999 0009',
            'empresa': 'Centro Comercial Cacique',
            'ciudad': 'Bucaramanga',
            'pais': 'Colombia',
            'direccion': 'Carrera 27 #42-27',
            'notas': 'Administradora de centro comercial. Cliente VIP. Contrato anual para mensajería y transporte ejecutivo.',
            'fecha_registro': datetime.now() - timedelta(days=450)
        },
        {
            'nombre': 'Diego Silva',
            'email': 'diego.silva@email.com',
            'telefono': '+57 315 000 0010',
            'empresa': 'Particular',
            'ciudad': 'Floridablanca',
            'pais': 'Colombia',
            'direccion': 'Urbanización Lagos del Cacique',
            'notas': 'Cliente leal desde hace 2 años. Usa servicio 3-4 veces por semana para trabajo. Siempre puntual.',
            'fecha_registro': datetime.now() - timedelta(days=730)
        },
        {
            'nombre': 'Valentina Castro',
            'email': 'valentina.castro@email.com',
            'telefono': '+57 318 111 0011',
            'empresa': 'Restaurante Sabor Santandereano',
            'ciudad': 'Bucaramanga',
            'pais': 'Colombia',
            'direccion': 'Calle 35 #19-25',
            'notas': 'Propietaria de restaurante. Cliente desde hace año y medio. Servicio de domicilios y abastecimiento diario.',
            'fecha_registro': datetime.now() - timedelta(days=540)
        },
        {
            'nombre': 'Miguel Ángel Vargas',
            'email': 'miguel.vargas@email.com',
            'telefono': '+57 321 222 0012',
            'empresa': 'Constructora Andina S.A.',
            'ciudad': 'Bucaramanga',
            'pais': 'Colombia',
            'direccion': 'Avenida La Rosita #45-80',
            'notas': 'Ingeniero de proyectos. Cliente corporativo con contrato de 1 año. Transporte de materiales y personal.',
            'fecha_registro': datetime.now() - timedelta(days=365)
        },
    ]
    
    with app.app_context():
        for data in clientes_data:
            cliente = Cliente(
                nombre=data['nombre'],
                email=data['email'],
                telefono=data['telefono'],
                empresa=data['empresa'],
                direccion=data['direccion'],
                ciudad=data['ciudad'],
                pais=data['pais'],
                tipo='cliente',  # Tipo cliente regular
                fecha_registro=data['fecha_registro'],
                notas=data['notas']
            )
            db.session.add(cliente)
        
        db.session.commit()
    
    print(f"✅ {len(clientes_data)} clientes regulares creados")

def generar_empresas_transporte():
    """Generar empresas de transporte de prueba"""
    print("\n🚖 Generando empresas de transporte...")
    
    empresas_data = [
        # En Proceso (menos de 7 días)
        {
            'nombre': 'TransRápido Bucaramanga',
            'email': 'gerencia@transrapido.com.co',
            'telefono': '+57 320 555 1001',
            'empresa': 'TransRápido S.A.S',
            'ciudad': 'Bucaramanga',
            'pais': 'Colombia',
            'direccion': 'Carrera 27 #45-23',
            'notas': 'Categoría: En Proceso. Flota de 25 vehículos interesada en afiliarse. Empresa familiar con 10 años de experiencia.',
            'fecha_registro': datetime.now() - timedelta(days=2)
        },
        {
            'nombre': 'Taxis Unidos Santander',
            'email': 'contacto@taxisunidos.com.co',
            'telefono': '+57 315 444 2002',
            'empresa': 'Taxis Unidos del Santander',
            'ciudad': 'Bucaramanga',
            'pais': 'Colombia',
            'direccion': 'Calle 36 #19-45',
            'notas': 'Categoría: En Proceso. Cooperativa de taxistas con 40 vehículos. Buscan modernizar sus operaciones.',
            'fecha_registro': datetime.now() - timedelta(days=4)
        },
        {
            'nombre': 'Expreso Cúcuta',
            'email': 'admin@expresocucuta.com',
            'telefono': '+57 310 888 3003',
            'empresa': 'Expreso Cúcuta Ltda.',
            'ciudad': 'Cúcuta',
            'pais': 'Colombia',
            'direccion': 'Avenida 0 #12-34',
            'notas': 'Categoría: En Proceso. Transporte intermunicipal con 15 vehículos. Quieren integrar su flota a la plataforma.',
            'fecha_registro': datetime.now() - timedelta(days=6)
        },
        {
            'nombre': 'MoviTrans Girón',
            'email': 'info@movitrans.co',
            'telefono': '+57 318 777 4004',
            'empresa': 'MoviTrans Girón S.A.S',
            'ciudad': 'Girón',
            'pais': 'Colombia',
            'direccion': 'Carrera 25 #28-15',
            'notas': 'Categoría: En Proceso. Empresa nueva con 12 vehículos. Muy interesados en la plataforma digital.',
            'fecha_registro': datetime.now() - timedelta(days=5)
        },
        
        # En Negociación (7-30 días)
        {
            'nombre': 'Coopetrans Piedecuesta',
            'email': 'gerencia@coopetrans.com.co',
            'telefono': '+57 321 666 5005',
            'empresa': 'Cooperativa Coopetrans',
            'ciudad': 'Piedecuesta',
            'pais': 'Colombia',
            'direccion': 'Calle 10 #8-22',
            'notas': 'Categoría: En Negociación. 35 vehículos. Evaluando costos de afiliación y comisiones.',
            'fecha_registro': datetime.now() - timedelta(days=12)
        },
        {
            'nombre': 'Trans Floridablanca',
            'email': 'contacto@transflorida.com',
            'telefono': '+57 314 555 6006',
            'empresa': 'Trans Floridablanca S.A.',
            'ciudad': 'Floridablanca',
            'pais': 'Colombia',
            'direccion': 'Carrera 9 #25-50',
            'notas': 'Categoría: En Negociación. Flota de 28 taxis. Negociando términos contractuales.',
            'fecha_registro': datetime.now() - timedelta(days=18)
        },
        {
            'nombre': 'Rápidos del Norte',
            'email': 'admin@rapidosnorte.co',
            'telefono': '+57 317 333 7007',
            'empresa': 'Rápidos del Norte Ltda.',
            'ciudad': 'Pamplona',
            'pais': 'Colombia',
            'direccion': 'Calle 5 #4-18',
            'notas': 'Categoría: En Negociación. 18 vehículos de carga liviana. Interesados en servicios especiales.',
            'fecha_registro': datetime.now() - timedelta(days=22)
        },
        {
            'nombre': 'ServiTaxi Express',
            'email': 'info@servitaxi.com.co',
            'telefono': '+57 319 222 8008',
            'empresa': 'ServiTaxi Express S.A.S',
            'ciudad': 'Bucaramanga',
            'pais': 'Colombia',
            'direccion': 'Carrera 33 #48-12',
            'notas': 'Categoría: En Negociación. 22 taxis modernos. Pendiente firma de contrato.',
            'fecha_registro': datetime.now() - timedelta(days=15)
        },
        
        # Afiliados Activos (más de 30 días)
        {
            'nombre': 'Transportes Metropolitanos',
            'email': 'gerencia@transmetro.com.co',
            'telefono': '+57 320 111 9001',
            'empresa': 'Transportes Metropolitanos S.A.',
            'ciudad': 'Bucaramanga',
            'pais': 'Colombia',
            'direccion': 'Avenida Quebradaseca #25-40',
            'notas': 'Categoría: Afiliado Activo. Socio estratégico con 80 vehículos. Excelente desempeño y cumplimiento.',
            'fecha_registro': datetime.now() - timedelta(days=365)
        },
        {
            'nombre': 'Taxis Oro',
            'email': 'admin@taxisoro.com.co',
            'telefono': '+57 315 222 9002',
            'empresa': 'Taxis Oro del Oriente',
            'ciudad': 'Bucaramanga',
            'pais': 'Colombia',
            'direccion': 'Calle 45 #27-08',
            'notas': 'Categoría: Afiliado Activo. 65 taxis afiliados desde hace 2 años. Alta calificación de usuarios.',
            'fecha_registro': datetime.now() - timedelta(days=730)
        },
        {
            'nombre': 'TransCarga Regional',
            'email': 'operaciones@transcarga.co',
            'telefono': '+57 318 333 9003',
            'empresa': 'TransCarga Regional Ltda.',
            'ciudad': 'Barrancabermeja',
            'pais': 'Colombia',
            'direccion': 'Carrera 20 #52-30',
            'notas': 'Categoría: Afiliado Activo. Transporte de carga con 45 vehículos. Renovación automática de contrato.',
            'fecha_registro': datetime.now() - timedelta(days=540)
        },
        {
            'nombre': 'Coopertaxi del Magdalena',
            'email': 'info@coopertaxi.com',
            'telefono': '+57 321 444 9004',
            'empresa': 'Coopertaxi del Magdalena',
            'ciudad': 'Barrancabermeja',
            'pais': 'Colombia',
            'direccion': 'Calle 48 #18-25',
            'notas': 'Categoría: Afiliado Activo. Cooperativa con 55 vehículos. Excelente relación comercial y operacional.',
            'fecha_registro': datetime.now() - timedelta(days=450)
        },
        {
            'nombre': 'Trans Andina',
            'email': 'gerencia@transandina.co',
            'telefono': '+57 314 555 9005',
            'empresa': 'Trans Andina S.A.S',
            'ciudad': 'San Gil',
            'pais': 'Colombia',
            'direccion': 'Carrera 10 #15-42',
            'notas': 'Categoría: Afiliado Activo. Transporte turístico con 30 vehículos. Cliente VIP desde hace 3 años.',
            'fecha_registro': datetime.now() - timedelta(days=1095)
        },
        {
            'nombre': 'Expresos Comuneros',
            'email': 'contacto@expresoscomuneros.com',
            'telefono': '+57 317 666 9006',
            'empresa': 'Expresos Comuneros Ltda.',
            'ciudad': 'Socorro',
            'pais': 'Colombia',
            'direccion': 'Calle 14 #8-30',
            'notas': 'Categoría: Afiliado Activo. Rutas intermunicipales con 38 buses. Socio fundador de la plataforma.',
            'fecha_registro': datetime.now() - timedelta(days=900)
        },
        {
            'nombre': 'TaxiSeguro Santander',
            'email': 'admin@taxiseguro.com.co',
            'telefono': '+57 319 777 9007',
            'empresa': 'TaxiSeguro Santander S.A.',
            'ciudad': 'Bucaramanga',
            'pais': 'Colombia',
            'direccion': 'Carrera 15 #35-18',
            'notas': 'Categoría: Afiliado Activo. 72 taxis con GPS y cámaras. Líder en seguridad y tecnología.',
            'fecha_registro': datetime.now() - timedelta(days=820)
        },
    ]
    
    with app.app_context():
        for data in empresas_data:
            cliente = Cliente(
                nombre=data['nombre'],
                email=data['email'],
                telefono=data['telefono'],
                empresa=data['empresa'],
                direccion=data['direccion'],
                ciudad=data['ciudad'],
                pais=data['pais'],
                tipo='empresa_afiliada',  # Todas son empresas de transporte
                fecha_registro=data['fecha_registro'],
                notas=data['notas']
            )
            db.session.add(cliente)
        
        db.session.commit()
    
    print(f"✅ {len(empresas_data)} empresas de transporte creadas")

def generar_servicios():
    """Generar servicios de transporte"""
    print("\n📦 Generando servicios de transporte...")
    
    servicios_templates = [
        {'titulo': 'Servicio Urbano - Centro a Cabecera', 'valor_base': 15000, 'descripcion': 'Servicio de taxi urbano zona centro a Cabecera del Llano'},
        {'titulo': 'Transporte Aeropuerto Palonegro', 'valor_base': 45000, 'descripcion': 'Servicio aeropuerto con vehículo ejecutivo'},
        {'titulo': 'Recorrido Intermunicipal Bucaramanga-Girón', 'valor_base': 12000, 'descripcion': 'Servicio intermunicipal ruta fija'},
        {'titulo': 'Transporte Turístico - Chicamocha', 'valor_base': 280000, 'descripcion': 'Tour completo al Cañón del Chicamocha (8 pasajeros)'},
        {'titulo': 'Servicio Empresarial Mensual', 'valor_base': 850000, 'descripcion': 'Contrato mensual transporte ejecutivo'},
        {'titulo': 'Mudanza Local', 'valor_base': 120000, 'descripcion': 'Servicio de mudanza con camión pequeño'},
        {'titulo': 'Mensajería Express', 'valor_base': 25000, 'descripcion': 'Entrega urgente de documentos y paquetes'},
        {'titulo': 'Transporte Especial Clínica', 'valor_base': 35000, 'descripcion': 'Traslado a centros médicos con asistencia'},
        {'titulo': 'Ruta Corporativa Diaria', 'valor_base': 650000, 'descripcion': 'Servicio diario para empleados de empresa'},
        {'titulo': 'Transporte de Carga Liviana', 'valor_base': 95000, 'descripcion': 'Furgón para transporte de mercancía'},
    ]
    
    estados_posibles = ['nuevo', 'contactado', 'propuesta', 'negociacion', 'ganado', 'perdido']
    
    servicios_creados = []
    with app.app_context():
        empresas = Cliente.query.all()
        
        for empresa in empresas:
            # Empresas afiliadas tienen más servicios
            notas = empresa.notas or ''
            num_servicios = random.randint(3, 6) if 'Afiliado Activo' in notas else random.randint(1, 3)
            
            for _ in range(num_servicios):
                template = random.choice(servicios_templates)
                
                # Determinar estado basado en el tipo de empresa
                if 'En Proceso' in notas:
                    estado = random.choice(['nuevo', 'contactado'])
                    probabilidad = random.randint(20, 50)
                elif 'Negociación' in notas:
                    estado = random.choice(['contactado', 'propuesta', 'negociacion'])
                    probabilidad = random.randint(50, 80)
                else:  # Afiliado Activo
                    estado = random.choice(['propuesta', 'negociacion', 'ganado'])
                    probabilidad = random.randint(70, 100)
                
                # Variación en el valor
                valor = template['valor_base'] * random.uniform(0.85, 1.25)
                
                # Fechas
                dias_atras = random.randint(1, 60)
                fecha_creacion = datetime.now() - timedelta(days=dias_atras)
                
                fecha_cierre_estimada = None
                fecha_cierre_real = None
                
                if estado in ['nuevo', 'contactado']:
                    fecha_cierre_estimada = fecha_creacion + timedelta(days=random.randint(15, 45))
                elif estado in ['propuesta', 'negociacion']:
                    fecha_cierre_estimada = fecha_creacion + timedelta(days=random.randint(7, 30))
                elif estado == 'ganado':
                    fecha_cierre_real = fecha_creacion + timedelta(days=random.randint(3, 25))
                
                oportunidad = Oportunidad(
                    titulo=template['titulo'],
                    descripcion=template['descripcion'],
                    valor=round(valor, 2),
                    estado=estado,
                    probabilidad=probabilidad,
                    fecha_creacion=fecha_creacion,
                    fecha_cierre_estimada=fecha_cierre_estimada,
                    fecha_cierre_real=fecha_cierre_real,
                    cliente_id=empresa.id
                )
                
                db.session.add(oportunidad)
                servicios_creados.append(oportunidad)
        
        db.session.commit()
    
    print(f"✅ {len(servicios_creados)} servicios creados")
    return servicios_creados

def mostrar_resumen():
    """Mostrar resumen de los datos generados"""
    print("\n" + "="*60)
    print("📊 RESUMEN DE DATOS GENERADOS - LOS MÓVILES")
    print("="*60)
    
    with app.app_context():
        # Empresas Afiliadas
        total_empresas = Cliente.query.filter_by(tipo='empresa_afiliada').count()
        empresas = Cliente.query.filter_by(tipo='empresa_afiliada').all()
        empresas_nuevas = sum(1 for e in empresas if (datetime.now() - e.fecha_registro).days < 7)
        empresas_posibles = sum(1 for e in empresas if 7 <= (datetime.now() - e.fecha_registro).days < 30)
        empresas_antiguas = sum(1 for e in empresas if (datetime.now() - e.fecha_registro).days >= 30)
        
        # Clientes Regulares
        total_clientes = Cliente.query.filter_by(tipo='cliente').count()
        clientes = Cliente.query.filter_by(tipo='cliente').all()
        clientes_nuevos = sum(1 for c in clientes if (datetime.now() - c.fecha_registro).days < 7)
        clientes_posibles = sum(1 for c in clientes if 7 <= (datetime.now() - c.fecha_registro).days < 30)
        clientes_antiguos = sum(1 for c in clientes if (datetime.now() - c.fecha_registro).days >= 30)
        
        # Servicios
        total_servicios = Oportunidad.query.count()
        servicios_ganados = Oportunidad.query.filter_by(estado='ganado').count()
        servicios_activos = total_servicios - servicios_ganados
        
        valor_total_ganado = db.session.query(db.func.sum(Oportunidad.valor)).\
            filter_by(estado='ganado').scalar() or 0
        
        valor_potencial = db.session.query(db.func.sum(Oportunidad.valor)).\
            filter(Oportunidad.estado.in_(['nuevo', 'contactado', 'propuesta', 'negociacion'])).scalar() or 0
        
        print("\n🚖 EMPRESAS AFILIADAS:")
        print(f"   • Total: {total_empresas}")
        print(f"   • En Proceso (< 7 días): {empresas_nuevas}")
        print(f"   • En Negociación (7-30 días): {empresas_posibles}")
        print(f"   • Activos (> 30 días): {empresas_antiguas}")
        
        print("\n👥 CLIENTES REGULARES:")
        print(f"   • Total: {total_clientes}")
        print(f"   • En Proceso (< 7 días): {clientes_nuevos}")
        print(f"   • En Negociación (7-30 días): {clientes_posibles}")
        print(f"   • Activos (> 30 días): {clientes_antiguos}")
        
        print("\n📦 SERVICIOS:")
        print(f"   • Total: {total_servicios}")
        print(f"   • Completados: {servicios_ganados}")
        print(f"   • Activos: {servicios_activos}")
        
        print("\n💰 VALORES:")
        print(f"   • Facturado: ${valor_total_ganado:,.0f} COP")
        print(f"   • Potencial: ${valor_potencial:,.0f} COP")
    
    print("\n" + "="*60)
    print("✅ Base de datos poblada exitosamente")
    print("="*60)
    print("\n🌐 Accede al CRM en: http://localhost:8080")
    print("💡 Presiona el botón 🔄 en el frontend para recargar los datos")
    print("\n✨ ¡Proceso completado!")

def main():
    print("="*60)
    print("🚖 GENERADOR DE DATOS - LOS MÓVILES CRM")
    print("="*60)
    
    respuesta = input("\n⚠️  ¿Deseas limpiar la base de datos actual? (s/n): ")
    if respuesta.lower() == 's':
        limpiar_base_datos()
    
    generar_empresas_transporte()
    generar_clientes_regulares()
    generar_servicios()
    mostrar_resumen()

if __name__ == '__main__':
    main()
