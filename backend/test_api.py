"""
Script de prueba para el API CRM
Ejecutar con: python test_api.py
"""

import requests
import json
from datetime import datetime, timedelta

BASE_URL = "http://localhost:5000"

def print_response(response, title):
    print(f"\n{'='*60}")
    print(f"{title}")
    print(f"{'='*60}")
    print(f"Status Code: {response.status_code}")
    try:
        print(f"Response: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
    except:
        print(f"Response: {response.text}")

def test_crm_api():
    print("🚀 Iniciando pruebas del API CRM...")
    
    # Test 1: Verificar que el servidor está funcionando
    print("\n1️⃣ Verificando servidor...")
    response = requests.get(f"{BASE_URL}/")
    print_response(response, "TEST: Verificar Servidor")
    
    # Test 2: Crear clientes
    print("\n2️⃣ Creando clientes...")
    clientes_data = [
        {
            "nombre": "Juan Pérez",
            "email": "juan.perez@example.com",
            "telefono": "+34 600 111 222",
            "empresa": "Acme Corp",
            "ciudad": "Madrid",
            "pais": "España",
            "notas": "Cliente VIP interesado en servicios premium"
        },
        {
            "nombre": "María García",
            "email": "maria.garcia@example.com",
            "telefono": "+34 611 222 333",
            "empresa": "Tech Solutions SL",
            "ciudad": "Barcelona",
            "pais": "España",
            "notas": "Contacto inicial en conferencia tecnológica"
        },
        {
            "nombre": "Carlos Rodríguez",
            "email": "carlos.rodriguez@example.com",
            "telefono": "+34 622 333 444",
            "empresa": "Innovate Ltd",
            "ciudad": "Valencia",
            "pais": "España",
            "notas": "Recomendado por cliente existente"
        }
    ]
    
    clientes_creados = []
    for cliente_data in clientes_data:
        response = requests.post(f"{BASE_URL}/api/clientes", json=cliente_data)
        print_response(response, f"TEST: Crear Cliente - {cliente_data['nombre']}")
        if response.status_code == 201:
            clientes_creados.append(response.json())
    
    # Test 3: Listar todos los clientes
    print("\n3️⃣ Listando todos los clientes...")
    response = requests.get(f"{BASE_URL}/api/clientes")
    print_response(response, "TEST: Listar Clientes")
    
    # Test 4: Obtener un cliente específico
    if clientes_creados:
        cliente_id = clientes_creados[0]['id']
        print(f"\n4️⃣ Obteniendo cliente ID {cliente_id}...")
        response = requests.get(f"{BASE_URL}/api/clientes/{cliente_id}")
        print_response(response, f"TEST: Obtener Cliente ID {cliente_id}")
    
    # Test 5: Crear oportunidades
    print("\n5️⃣ Creando oportunidades de venta...")
    oportunidades_data = [
        {
            "titulo": "Implementación ERP",
            "descripcion": "Sistema ERP completo con módulos de contabilidad, inventario y RRHH",
            "valor": 45000.00,
            "estado": "propuesta",
            "probabilidad": 70,
            "cliente_id": clientes_creados[0]['id'] if clientes_creados else 1,
            "fecha_cierre_estimada": (datetime.now() + timedelta(days=45)).isoformat()
        },
        {
            "titulo": "Consultoría IT",
            "descripcion": "Auditoría de infraestructura tecnológica",
            "valor": 12000.00,
            "estado": "negociacion",
            "probabilidad": 85,
            "cliente_id": clientes_creados[1]['id'] if len(clientes_creados) > 1 else 1,
            "fecha_cierre_estimada": (datetime.now() + timedelta(days=30)).isoformat()
        },
        {
            "titulo": "Desarrollo Web Corporativo",
            "descripcion": "Sitio web responsive con panel de administración",
            "valor": 8500.00,
            "estado": "contactado",
            "probabilidad": 50,
            "cliente_id": clientes_creados[2]['id'] if len(clientes_creados) > 2 else 1,
            "fecha_cierre_estimada": (datetime.now() + timedelta(days=60)).isoformat()
        },
        {
            "titulo": "Licencias Software",
            "descripcion": "Renovación anual de licencias",
            "valor": 5000.00,
            "estado": "ganado",
            "probabilidad": 100,
            "cliente_id": clientes_creados[0]['id'] if clientes_creados else 1,
            "fecha_cierre_estimada": datetime.now().isoformat()
        }
    ]
    
    oportunidades_creadas = []
    for oportunidad_data in oportunidades_data:
        response = requests.post(f"{BASE_URL}/api/oportunidades", json=oportunidad_data)
        print_response(response, f"TEST: Crear Oportunidad - {oportunidad_data['titulo']}")
        if response.status_code == 201:
            oportunidades_creadas.append(response.json())
    
    # Test 6: Listar todas las oportunidades
    print("\n6️⃣ Listando todas las oportunidades...")
    response = requests.get(f"{BASE_URL}/api/oportunidades")
    print_response(response, "TEST: Listar Oportunidades")
    
    # Test 7: Actualizar una oportunidad
    if oportunidades_creadas:
        oportunidad_id = oportunidades_creadas[0]['id']
        print(f"\n7️⃣ Actualizando oportunidad ID {oportunidad_id}...")
        update_data = {
            "estado": "negociacion",
            "probabilidad": 80,
            "descripcion": "Sistema ERP completo con módulos de contabilidad, inventario, RRHH y CRM integrado"
        }
        response = requests.put(f"{BASE_URL}/api/oportunidades/{oportunidad_id}", json=update_data)
        print_response(response, f"TEST: Actualizar Oportunidad ID {oportunidad_id}")
    
    # Test 8: Obtener oportunidades de un cliente
    if clientes_creados:
        cliente_id = clientes_creados[0]['id']
        print(f"\n8️⃣ Obteniendo oportunidades del cliente ID {cliente_id}...")
        response = requests.get(f"{BASE_URL}/api/clientes/{cliente_id}/oportunidades")
        print_response(response, f"TEST: Oportunidades del Cliente ID {cliente_id}")
    
    # Test 9: Obtener resumen general
    print("\n9️⃣ Obteniendo resumen general del CRM...")
    response = requests.get(f"{BASE_URL}/api/reportes/resumen")
    print_response(response, "TEST: Resumen General")
    
    # Test 10: Obtener reporte por estado
    print("\n🔟 Obteniendo oportunidades por estado...")
    response = requests.get(f"{BASE_URL}/api/reportes/oportunidades-por-estado")
    print_response(response, "TEST: Oportunidades por Estado")
    
    # Test 11: Obtener reporte de cliente
    if clientes_creados:
        cliente_id = clientes_creados[0]['id']
        print(f"\n1️⃣1️⃣ Obteniendo reporte del cliente ID {cliente_id}...")
        response = requests.get(f"{BASE_URL}/api/reportes/cliente/{cliente_id}")
        print_response(response, f"TEST: Reporte Cliente ID {cliente_id}")
    
    # Test 12: Actualizar cliente
    if clientes_creados:
        cliente_id = clientes_creados[1]['id']
        print(f"\n1️⃣2️⃣ Actualizando cliente ID {cliente_id}...")
        update_data = {
            "telefono": "+34 611 999 888",
            "notas": "Cliente actualizado - Aumentar seguimiento"
        }
        response = requests.put(f"{BASE_URL}/api/clientes/{cliente_id}", json=update_data)
        print_response(response, f"TEST: Actualizar Cliente ID {cliente_id}")
    
    print("\n" + "="*60)
    print("✅ Pruebas completadas exitosamente!")
    print("="*60)
    print("\n📊 Resumen de pruebas:")
    print(f"   • Clientes creados: {len(clientes_creados)}")
    print(f"   • Oportunidades creadas: {len(oportunidades_creadas)}")
    print("\n💡 Puedes acceder al API en: http://localhost:5000")
    print("📖 Documentación completa en: README.md")

if __name__ == "__main__":
    try:
        test_crm_api()
    except requests.exceptions.ConnectionError:
        print("\n❌ Error: No se puede conectar al servidor.")
        print("   Asegúrate de que el servidor está ejecutándose:")
        print("   python app.py")
    except Exception as e:
        print(f"\n❌ Error durante las pruebas: {str(e)}")
