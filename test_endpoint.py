import requests

print("\n" + "="*80)
print("🔍 PROBANDO ENDPOINT DEL BACKEND")
print("="*80)

try:
    response = requests.get('http://localhost:5000/api/clientes/tipo/cliente')
    data = response.json()
    
    print(f"\n✅ Respuesta recibida correctamente")
    print(f"📊 Total clientes devueltos: {len(data)}")
    
    # Buscar a Nicolas
    nicolas = [c for c in data if 'Nicolas' in c['nombre'] or 'Nicolás' in c['nombre']]
    
    print(f"\n🔍 Clientes con nombre 'Nicolas': {len(nicolas)}")
    
    if nicolas:
        for cliente in nicolas:
            print(f"\n   ✅ ID: {cliente['id']}")
            print(f"      Nombre: {cliente['nombre']}")
            print(f"      Email: {cliente['email']}")
            print(f"      Teléfono: {cliente['telefono']}")
    else:
        print("\n   ❌ NO SE ENCONTRÓ A NICOLAS ARDILA EN LA RESPUESTA")
    
    print("\n" + "="*80)
    print("📋 LISTA COMPLETA DE CLIENTES:")
    print("="*80)
    for i, cliente in enumerate(data, 1):
        print(f"{i}. {cliente['nombre']} ({cliente['email']})")
    
except Exception as e:
    print(f"\n❌ ERROR: {e}")

print("\n" + "="*80)
