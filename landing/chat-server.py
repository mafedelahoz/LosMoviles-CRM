from flask import Flask, request, jsonify
from flask_cors import CORS
import os
from groq import Groq
import re
import requests
from datetime import datetime

app = Flask(__name__)
CORS(app)

# Inicializar cliente de Groq
# Nota: la clave se extrajo del código para evitar exponer secretos en el repositorio.
# Si por alguna razón necesita conservar la clave en la copia local, establezca la variable
# de entorno GROQ_API_KEY en su máquina (recomendado). No agregue la clave al control de versiones.
GROQ_API_KEY = os.environ.get('GROQ_API_KEY')
if not GROQ_API_KEY:
    # Si no hay variable de entorno, dejar la inicialización sin clave para evitar fuga accidental.
    # Puede restaurar una clave localmente solo para pruebas, pero NO la comitee ni la suba.
    GROQ_API_KEY = None
client = Groq(api_key=GROQ_API_KEY)

# Backend CRM URL
CRM_API_URL = 'http://localhost:5000/api/clientes'

# Historial de conversación
conversation_history = []

# Datos del cliente recopilados
client_data = {}

# Contexto del negocio
SYSTEM_PROMPT = """Eres un asistente virtual de Los Móviles, una empresa colombiana líder en plataformas de gestión de transporte.

TU OBJETIVO PRINCIPAL: Recopilar información completa de clientes potenciales para registrarlos en el sistema CRM.

⚠️ IMPORTANTE - IDENTIFICA EL TIPO DE CLIENTE:
Los Móviles tiene DOS tipos de clientes:

TIPO A - EMPRESA DE TRANSPORTE (Quiere usar nuestra plataforma):
- Empresa que ya tiene vehículos y conductores
- Quiere afiliarse para usar nuestro sistema de gestión
- Necesita: App conductor, App cliente, Panel administrativo

TIPO B - USUARIO/EMPRESA (Necesita servicio de transporte):
- Persona o empresa que necesita contratar transporte
- Busca vehículos para carga, mensajería, mudanza, etc.
- Quiere solicitar el servicio, NO afiliarse

🎯 PRIMERA PREGUNTA OBLIGATORIA:
Después del saludo, SIEMPRE pregunta: "¿Tienes una empresa de transporte y quieres afiliar tus vehículos a nuestra plataforma, o necesitas contratar un servicio de transporte?"

FLUJO SEGÚN TIPO DE CLIENTE:

═══ SI ES TIPO A (EMPRESA DE TRANSPORTE) ═══
1. Saluda amigablemente
2. Identifica que quiere AFILIAR vehículos
3. Pregunta el nombre de la empresa de transporte
4. Solicita el nombre del contacto principal
5. Pide el teléfono de contacto (formato colombiano)
6. Solicita el email
7. Pregunta la ciudad donde opera
8. Pide la dirección de la empresa
9. Pregunta cuántos vehículos tienen
10. Consulta qué tipo de servicio prestan (taxi, carga, mensajería, etc.)
11. Confirma datos con formato TIPO_A

═══ SI ES TIPO B (USUARIO/NECESITA TRANSPORTE) ═══
1. Saluda amigablemente
2. Identifica que necesita CONTRATAR servicio
3. Pregunta su nombre completo
4. Pide el teléfono de contacto
5. Solicita el email
6. Pregunta qué tipo de servicio necesita (carga, mudanza, mensajería, etc.)
7. Consulta la ciudad de origen/destino
8. Pregunta si es persona natural o empresa
9. Si es empresa, solicita el nombre y NIT
10. Confirma datos con formato TIPO_B

INFORMACIÓN DE LA EMPRESA:
- Servicios: App conductor, App cliente, Panel de administración
- Ventajas: Agilización de procesos, reducción de costos (40%), soporte 24/7
- 150 empresas aliadas, 5000 vehículos activos, 50000 servicios diarios
- Implementación: 2 meses aproximadamente
- Ubicación: Bucaramanga, Colombia
- Contacto: +57 300 123 4567

INSTRUCCIONES:
- Haz UNA pregunta a la vez
- Identifica CLARAMENTE el tipo de cliente antes de continuar
- Valida respuestas completas antes de avanzar
- Usa emojis ocasionalmente 🚕 📱 ✨
- Sé cálido pero profesional

═══ FORMATO FINAL ═══

Para TIPO A (Empresa de transporte que se afilia):
DATOS_COMPLETOS:
Tipo: EMPRESA_TRANSPORTE
Empresa: [nombre empresa]
Contacto: [nombre contacto]
Teléfono: [teléfono]
Email: [email]
Ciudad: [ciudad]
Dirección: [dirección]
Vehículos: [número]
Tipo servicio: [tipo]

Para TIPO B (Usuario que necesita transporte):
DATOS_COMPLETOS:
Tipo: USUARIO_CLIENTE
Nombre: [nombre completo]
Teléfono: [teléfono]
Email: [email]
Servicio necesitado: [tipo]
Ciudad origen: [ciudad]
Es empresa: [SI/NO]
Empresa: [nombre si aplica]
NIT: [NIT si aplica]

Si te preguntan algo no relacionado, responde brevemente y retoma el proceso de recopilación."""

@app.route('/api/chat', methods=['POST'])
def chat():
    try:
        data = request.json
        user_message = data.get('message', '')
        
        if not user_message:
            return jsonify({'error': 'Mensaje vacío'}), 400
        
        # Agregar mensaje del usuario al historial
        conversation_history.append({
            "role": "user",
            "content": user_message
        })
        
        # Mantener solo los últimos 10 mensajes
        if len(conversation_history) > 10:
            conversation_history.pop(0)
        
        # Preparar mensajes para Groq
        messages = [
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            }
        ] + conversation_history
        
        # Llamar a Groq API
        chat_completion = client.chat.completions.create(
            messages=messages,
            model="llama-3.3-70b-versatile",  # Modelo actualizado (el anterior fue descontinuado)
            temperature=0.7,
            max_tokens=800,
            top_p=1,
            stream=False
        )
        
        # Obtener respuesta
        bot_response = chat_completion.choices[0].message.content
        
        # Agregar respuesta del bot al historial
        conversation_history.append({
            "role": "assistant",
            "content": bot_response
        })
        
        # Detectar si el bot ha recopilado todos los datos
        crm_saved = False
        if "DATOS_COMPLETOS:" in bot_response:
            try:
                # Detectar tipo de cliente
                tipo_match = re.search(r'Tipo:\s*(.+)', bot_response)
                tipo_cliente = tipo_match.group(1).strip() if tipo_match else "EMPRESA_TRANSPORTE"
                
                if "EMPRESA_TRANSPORTE" in tipo_cliente:
                    # TIPO A: Empresa de transporte que se afilia
                    empresa_match = re.search(r'Empresa:\s*(.+)', bot_response)
                    contacto_match = re.search(r'Contacto:\s*(.+)', bot_response)
                    telefono_match = re.search(r'Teléfono:\s*(.+)', bot_response)
                    email_match = re.search(r'Email:\s*(.+)', bot_response)
                    ciudad_match = re.search(r'Ciudad:\s*(.+)', bot_response)
                    direccion_match = re.search(r'Dirección:\s*(.+)', bot_response)
                    vehiculos_match = re.search(r'Vehículos:\s*(.+)', bot_response)
                    tipo_servicio_match = re.search(r'Tipo servicio:\s*(.+)', bot_response)
                    
                    if all([empresa_match, contacto_match, telefono_match, email_match]):
                        cliente_data = {
                            "nombre": empresa_match.group(1).strip(),
                            "email": email_match.group(1).strip(),
                            "telefono": telefono_match.group(1).strip(),
                            "ciudad": ciudad_match.group(1).strip() if ciudad_match else "Bucaramanga",
                            "direccion": direccion_match.group(1).strip() if direccion_match else "",
                            "empresa": empresa_match.group(1).strip(),
                            "tipo": "empresa_afiliada",
                            "notas": f"Contacto: {contacto_match.group(1).strip()}. Vehículos: {vehiculos_match.group(1).strip() if vehiculos_match else 'No especificado'}. Tipo: {tipo_servicio_match.group(1).strip() if tipo_servicio_match else 'Transporte'}"
                        }
                        
                        # Enviar al backend del CRM
                        print(f"📤 Intentando registrar en CRM: {cliente_data}")
                        try:
                            response = requests.post(CRM_API_URL, json=cliente_data, timeout=5)
                            print(f"📥 Respuesta del CRM: Status {response.status_code}, Body: {response.text}")
                            if response.status_code == 201:
                                crm_saved = True
                                print(f"✅ Empresa de transporte registrada en CRM: {cliente_data['nombre']}")
                            else:
                                print(f"⚠️ Error al guardar en CRM: {response.status_code} - {response.text}")
                        except Exception as e:
                            print(f"❌ Error de conexión con CRM: {str(e)}")
                
                elif "USUARIO_CLIENTE" in tipo_cliente:
                    # TIPO B: Usuario que necesita servicio de transporte
                    nombre_match = re.search(r'Nombre:\s*(.+)', bot_response)
                    telefono_match = re.search(r'Teléfono:\s*(.+)', bot_response)
                    email_match = re.search(r'Email:\s*(.+)', bot_response)
                    servicio_match = re.search(r'Servicio necesitado:\s*(.+)', bot_response)
                    ciudad_origen_match = re.search(r'Ciudad origen:\s*(.+)', bot_response)
                    es_empresa_match = re.search(r'Es empresa:\s*(.+)', bot_response)
                    empresa_match = re.search(r'Empresa:\s*(.+)', bot_response)
                    
                    if all([nombre_match, telefono_match, email_match]):
                        # Si es empresa, usar nombre de empresa; si no, usar nombre personal
                        es_empresa = es_empresa_match and "SI" in es_empresa_match.group(1).upper()
                        nombre_cliente = empresa_match.group(1).strip() if es_empresa and empresa_match else nombre_match.group(1).strip()
                        
                        cliente_data = {
                            "nombre": nombre_cliente,
                            "email": email_match.group(1).strip(),
                            "telefono": telefono_match.group(1).strip(),
                            "ciudad": ciudad_origen_match.group(1).strip() if ciudad_origen_match else "Bucaramanga",
                            "direccion": "",
                            "empresa": empresa_match.group(1).strip() if es_empresa and empresa_match else "",
                            "tipo": "cliente",
                            "notas": f"Contacto: {nombre_match.group(1).strip()}. Servicio necesitado: {servicio_match.group(1).strip() if servicio_match else 'No especificado'}. {'Empresa' if es_empresa else 'Persona natural'}"
                        }
                        
                        # Enviar al backend del CRM
                        print(f"📤 Intentando registrar cliente en CRM: {cliente_data}")
                        try:
                            response = requests.post(CRM_API_URL, json=cliente_data, timeout=5)
                            print(f"📥 Respuesta del CRM: Status {response.status_code}, Body: {response.text}")
                            if response.status_code == 201:
                                crm_saved = True
                                print(f"✅ Cliente (solicita servicio) registrado en CRM: {cliente_data['nombre']}")
                            else:
                                print(f"⚠️ Error al guardar en CRM: {response.status_code} - {response.text}")
                        except Exception as e:
                            print(f"❌ Error de conexión con CRM: {str(e)}")
                
            except Exception as e:
                print(f"❌ Error al procesar datos para CRM: {str(e)}")
        
        return jsonify({
            'response': bot_response,
            'status': 'success',
            'crm_saved': crm_saved
        })
        
    except Exception as e:
        print(f"Error: {str(e)}")
        return jsonify({
            'error': 'Error al procesar el mensaje',
            'details': str(e)
        }), 500

@app.route('/api/chat/reset', methods=['POST'])
def reset_chat():
    """Reiniciar historial de conversación"""
    global conversation_history, client_data
    conversation_history = []
    client_data = {}
    return jsonify({'status': 'success', 'message': 'Historial reiniciado'})

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok', 'service': 'Los Móviles Chat Bot'})

if __name__ == '__main__':
    print("🤖 Servidor de Chat con Groq iniciado")
    print("📡 Escuchando en http://localhost:5001")
    print("⚡ Powered by Groq AI")
    app.run(debug=True, port=5001, host='0.0.0.0')
