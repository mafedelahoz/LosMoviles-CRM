from flask import Flask, jsonify, request
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__)
# Usar ruta absoluta para la base de datos (convertir backslashes a forward slashes para SQLite URI)
db_path = os.path.abspath(os.path.join(os.path.dirname(__file__), 'crm.db')).replace('\\', '/')
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL', f'sqlite:///{db_path}')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-secret-key')

# Configuración CORS más permisiva
CORS(app, resources={
    r"/api/*": {
        "origins": "*",
        "methods": ["GET", "POST", "PUT", "DELETE", "OPTIONS"],
        "allow_headers": ["Content-Type", "Authorization"],
        "expose_headers": ["Content-Type"],
        "supports_credentials": True
    }
})
db = SQLAlchemy(app)

# Modelos
class Cliente(db.Model):
    __tablename__ = 'clientes'
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    telefono = db.Column(db.String(20))
    empresa = db.Column(db.String(100))
    direccion = db.Column(db.String(200))
    ciudad = db.Column(db.String(50))
    pais = db.Column(db.String(50))
    tipo = db.Column(db.String(20), default='cliente')  # 'cliente' o 'empresa_afiliada'
    fecha_registro = db.Column(db.DateTime, default=datetime.utcnow)
    notas = db.Column(db.Text)
    oportunidades = db.relationship('Oportunidad', backref='cliente', lazy=True, cascade='all, delete-orphan')

    def to_dict(self):
        return {
            'id': self.id,
            'nombre': self.nombre,
            'email': self.email,
            'telefono': self.telefono,
            'empresa': self.empresa,
            'direccion': self.direccion,
            'ciudad': self.ciudad,
            'pais': self.pais,
            'tipo': self.tipo,
            'fecha_registro': self.fecha_registro.isoformat() if self.fecha_registro else None,
            'notas': self.notas
        }

class Oportunidad(db.Model):
    __tablename__ = 'oportunidades'
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(200), nullable=False)
    descripcion = db.Column(db.Text)
    valor = db.Column(db.Float, nullable=False)
    estado = db.Column(db.String(50), default='nuevo')  # nuevo, contactado, propuesta, negociacion, ganado, perdido
    probabilidad = db.Column(db.Integer, default=0)  # 0-100
    fecha_creacion = db.Column(db.DateTime, default=datetime.utcnow)
    fecha_cierre_estimada = db.Column(db.DateTime)
    fecha_cierre_real = db.Column(db.DateTime)
    cliente_id = db.Column(db.Integer, db.ForeignKey('clientes.id'), nullable=False)

    def to_dict(self):
        return {
            'id': self.id,
            'titulo': self.titulo,
            'descripcion': self.descripcion,
            'valor': self.valor,
            'estado': self.estado,
            'probabilidad': self.probabilidad,
            'fecha_creacion': self.fecha_creacion.isoformat() if self.fecha_creacion else None,
            'fecha_cierre_estimada': self.fecha_cierre_estimada.isoformat() if self.fecha_cierre_estimada else None,
            'fecha_cierre_real': self.fecha_cierre_real.isoformat() if self.fecha_cierre_real else None,
            'cliente_id': self.cliente_id
        }

# Rutas - Clientes
@app.route('/api/clientes', methods=['GET'])
def obtener_clientes():
    clientes = Cliente.query.all()
    return jsonify([cliente.to_dict() for cliente in clientes]), 200

@app.route('/api/clientes/<int:id>', methods=['GET'])
def obtener_cliente(id):
    cliente = Cliente.query.get_or_404(id)
    return jsonify(cliente.to_dict()), 200

@app.route('/api/clientes', methods=['POST'])
def crear_cliente():
    data = request.get_json()
    
    if not data.get('nombre') or not data.get('email'):
        return jsonify({'error': 'Nombre y email son requeridos'}), 400
    
    # Verificar si el email ya existe
    if Cliente.query.filter_by(email=data['email']).first():
        return jsonify({'error': 'El email ya está registrado'}), 400
    
    cliente = Cliente(
        nombre=data['nombre'],
        email=data['email'],
        telefono=data.get('telefono'),
        empresa=data.get('empresa'),
        direccion=data.get('direccion'),
        ciudad=data.get('ciudad'),
        pais=data.get('pais'),
        tipo=data.get('tipo', 'cliente'),  # Por defecto es 'cliente'
        notas=data.get('notas')
    )
    
    db.session.add(cliente)
    db.session.commit()
    
    return jsonify(cliente.to_dict()), 201

@app.route('/api/clientes/tipo/<tipo>', methods=['GET'])
def obtener_clientes_por_tipo(tipo):
    """Obtener clientes filtrados por tipo: 'cliente' o 'empresa_afiliada'"""
    if tipo not in ['cliente', 'empresa_afiliada']:
        return jsonify({'error': 'Tipo inválido. Use "cliente" o "empresa_afiliada"'}), 400
    
    # Usar SQL directo para evitar problemas de metadata cacheada de SQLAlchemy
    import sqlite3
    import os
    db_path = os.path.join(os.path.dirname(__file__), 'instance', 'crm.db')
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM clientes WHERE tipo = ?', (tipo,))
    rows = cursor.fetchall()
    conn.close()
    
    # Convertir a diccionarios
    clientes = []
    for row in rows:
        clientes.append({
            'id': row['id'],
            'nombre': row['nombre'],
            'email': row['email'],
            'telefono': row['telefono'],
            'empresa': row['empresa'],
            'direccion': row['direccion'],
            'ciudad': row['ciudad'],
            'pais': row['pais'],
            'tipo': row['tipo'],
            'fecha_registro': row['fecha_registro'],
            'notas': row['notas']
        })
    
    return jsonify(clientes), 200

@app.route('/api/clientes/<int:id>', methods=['PUT'])
def actualizar_cliente(id):
    cliente = Cliente.query.get_or_404(id)
    data = request.get_json()
    
    # Verificar email único si se está cambiando
    if data.get('email') and data['email'] != cliente.email:
        if Cliente.query.filter_by(email=data['email']).first():
            return jsonify({'error': 'El email ya está registrado'}), 400
    
    cliente.nombre = data.get('nombre', cliente.nombre)
    cliente.email = data.get('email', cliente.email)
    cliente.telefono = data.get('telefono', cliente.telefono)
    cliente.empresa = data.get('empresa', cliente.empresa)
    cliente.direccion = data.get('direccion', cliente.direccion)
    cliente.ciudad = data.get('ciudad', cliente.ciudad)
    cliente.pais = data.get('pais', cliente.pais)
    cliente.tipo = data.get('tipo', cliente.tipo)
    cliente.notas = data.get('notas', cliente.notas)
    
    db.session.commit()
    
    return jsonify(cliente.to_dict()), 200

@app.route('/api/clientes/<int:id>', methods=['DELETE'])
def eliminar_cliente(id):
    cliente = Cliente.query.get_or_404(id)
    db.session.delete(cliente)
    db.session.commit()
    
    return jsonify({'mensaje': 'Cliente eliminado correctamente'}), 200

# Rutas - Oportunidades
@app.route('/api/oportunidades', methods=['GET'])
def obtener_oportunidades():
    oportunidades = Oportunidad.query.all()
    return jsonify([oportunidad.to_dict() for oportunidad in oportunidades]), 200

@app.route('/api/oportunidades/<int:id>', methods=['GET'])
def obtener_oportunidad(id):
    oportunidad = Oportunidad.query.get_or_404(id)
    return jsonify(oportunidad.to_dict()), 200

@app.route('/api/oportunidades', methods=['POST'])
def crear_oportunidad():
    data = request.get_json()
    
    if not data.get('titulo') or not data.get('valor') or not data.get('cliente_id'):
        return jsonify({'error': 'Título, valor y cliente_id son requeridos'}), 400
    
    # Verificar que el cliente existe
    if not Cliente.query.get(data['cliente_id']):
        return jsonify({'error': 'Cliente no encontrado'}), 404
    
    oportunidad = Oportunidad(
        titulo=data['titulo'],
        descripcion=data.get('descripcion'),
        valor=data['valor'],
        estado=data.get('estado', 'nuevo'),
        probabilidad=data.get('probabilidad', 0),
        cliente_id=data['cliente_id']
    )
    
    if data.get('fecha_cierre_estimada'):
        oportunidad.fecha_cierre_estimada = datetime.fromisoformat(data['fecha_cierre_estimada'].replace('Z', '+00:00'))
    
    db.session.add(oportunidad)
    db.session.commit()
    
    return jsonify(oportunidad.to_dict()), 201

@app.route('/api/oportunidades/<int:id>', methods=['PUT'])
def actualizar_oportunidad(id):
    oportunidad = Oportunidad.query.get_or_404(id)
    data = request.get_json()
    
    oportunidad.titulo = data.get('titulo', oportunidad.titulo)
    oportunidad.descripcion = data.get('descripcion', oportunidad.descripcion)
    oportunidad.valor = data.get('valor', oportunidad.valor)
    oportunidad.estado = data.get('estado', oportunidad.estado)
    oportunidad.probabilidad = data.get('probabilidad', oportunidad.probabilidad)
    
    if data.get('fecha_cierre_estimada'):
        oportunidad.fecha_cierre_estimada = datetime.fromisoformat(data['fecha_cierre_estimada'].replace('Z', '+00:00'))
    
    if data.get('fecha_cierre_real'):
        oportunidad.fecha_cierre_real = datetime.fromisoformat(data['fecha_cierre_real'].replace('Z', '+00:00'))
    
    db.session.commit()
    
    return jsonify(oportunidad.to_dict()), 200

@app.route('/api/oportunidades/<int:id>', methods=['DELETE'])
def eliminar_oportunidad(id):
    oportunidad = Oportunidad.query.get_or_404(id)
    db.session.delete(oportunidad)
    db.session.commit()
    
    return jsonify({'mensaje': 'Oportunidad eliminada correctamente'}), 200

# Rutas - Reportes y Métricas
@app.route('/api/reportes/resumen', methods=['GET'])
def obtener_resumen():
    total_clientes = Cliente.query.count()
    total_oportunidades = Oportunidad.query.count()
    
    oportunidades_ganadas = Oportunidad.query.filter_by(estado='ganado').all()
    valor_ganado = sum(op.valor for op in oportunidades_ganadas)
    
    oportunidades_activas = Oportunidad.query.filter(
        Oportunidad.estado.in_(['nuevo', 'contactado', 'propuesta', 'negociacion'])
    ).all()
    valor_potencial = sum(op.valor for op in oportunidades_activas)
    
    return jsonify({
        'total_clientes': total_clientes,
        'total_oportunidades': total_oportunidades,
        'oportunidades_ganadas': len(oportunidades_ganadas),
        'valor_ganado': valor_ganado,
        'oportunidades_activas': len(oportunidades_activas),
        'valor_potencial': valor_potencial
    }), 200

@app.route('/api/reportes/oportunidades-por-estado', methods=['GET'])
def oportunidades_por_estado():
    estados = ['nuevo', 'contactado', 'propuesta', 'negociacion', 'ganado', 'perdido']
    resultado = {}
    
    for estado in estados:
        oportunidades = Oportunidad.query.filter_by(estado=estado).all()
        resultado[estado] = {
            'cantidad': len(oportunidades),
            'valor_total': sum(op.valor for op in oportunidades)
        }
    
    return jsonify(resultado), 200

@app.route('/api/reportes/cliente/<int:cliente_id>', methods=['GET'])
def reporte_cliente(cliente_id):
    cliente = Cliente.query.get_or_404(cliente_id)
    oportunidades = Oportunidad.query.filter_by(cliente_id=cliente_id).all()
    
    oportunidades_ganadas = [op for op in oportunidades if op.estado == 'ganado']
    oportunidades_activas = [op for op in oportunidades if op.estado in ['nuevo', 'contactado', 'propuesta', 'negociacion']]
    
    return jsonify({
        'cliente': cliente.to_dict(),
        'total_oportunidades': len(oportunidades),
        'oportunidades_ganadas': len(oportunidades_ganadas),
        'valor_ganado': sum(op.valor for op in oportunidades_ganadas),
        'oportunidades_activas': len(oportunidades_activas),
        'valor_potencial': sum(op.valor for op in oportunidades_activas),
        'oportunidades': [op.to_dict() for op in oportunidades]
    }), 200

@app.route('/api/clientes/<int:id>/oportunidades', methods=['GET'])
def obtener_oportunidades_cliente(id):
    cliente = Cliente.query.get_or_404(id)
    oportunidades = Oportunidad.query.filter_by(cliente_id=id).all()
    return jsonify([oportunidad.to_dict() for oportunidad in oportunidades]), 200

# Ruta principal
@app.route('/', methods=['GET'])
def index():
    return jsonify({
        'mensaje': 'API CRM Backend',
        'version': '1.0',
        'endpoints': {
            'clientes': '/api/clientes',
            'oportunidades': '/api/oportunidades',
            'reportes': '/api/reportes'
        }
    }), 200

if __name__ == '__main__':
    # NO crear tablas con SQLAlchemy - usar init_fresh_db.py en su lugar
    # with app.app_context():
    #     db.create_all()
    app.run(debug=True, host='0.0.0.0', port=5000)
