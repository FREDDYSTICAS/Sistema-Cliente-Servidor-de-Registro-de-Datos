from flask import Flask, render_template, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import os

app = Flask(__name__)

# Configuración de la base de datos SQLite
basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'datos.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Inicializar SQLAlchemy
db = SQLAlchemy(app)

# Modelo de datos - Registro simple
class Registro(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    dato = db.Column(db.String(200), nullable=False)
    fecha_registro = db.Column(db.DateTime, default=datetime.now)
    ip_cliente = db.Column(db.String(50))
    
    def __repr__(self):
        return f'<Registro {self.id}: {self.dato}>'
    
    def to_dict(self):
        return {
            'id': self.id,
            'dato': self.dato,
            'fecha_registro': self.fecha_registro.strftime('%Y-%m-%d %H:%M:%S'),
            'ip_cliente': self.ip_cliente
        }

# Crear las tablas
with app.app_context():
    db.create_all()

# Ruta principal - Formulario para enviar datos (para clientes)
@app.route('/')
def enviar():
    return render_template('enviar.html')

# Ruta de administración - Visualización de datos (para el servidor)
@app.route('/admin')
def admin():
    registros = Registro.query.order_by(Registro.fecha_registro.desc()).all()
    return render_template('index.html', registros=registros)

# Endpoint para recibir datos del cliente
@app.route('/api/registro', methods=['POST'])
def registrar_dato():
    try:
        data = request.get_json()
        
        if not data or 'dato' not in data:
            return jsonify({'error': 'El campo "dato" es requerido'}), 400
        
        # Obtener la IP del cliente
        ip_cliente = request.remote_addr
        
        # Crear nuevo registro
        nuevo_registro = Registro(
            dato=data['dato'],
            ip_cliente=ip_cliente
        )
        
        db.session.add(nuevo_registro)
        db.session.commit()
        
        return jsonify({
            'mensaje': 'Dato registrado exitosamente',
            'registro': nuevo_registro.to_dict()
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

# Endpoint para obtener todos los registros (API)
@app.route('/api/registros', methods=['GET'])
def obtener_registros():
    try:
        registros = Registro.query.order_by(Registro.fecha_registro.desc()).all()
        return jsonify([registro.to_dict() for registro in registros]), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    # Obtener la IP local para mostrar en consola
    import socket
    hostname = socket.gethostname()
    local_ip = socket.gethostbyname(hostname)
    
    print(f"\n{'='*60}")
    print(f"Servidor Flask iniciado")
    print(f"\nPara clientes (enviar datos):")
    print(f"   http://127.0.0.1:5000")
    print(f"   http://{local_ip}:5000")
    print(f"\nPara administrador (ver datos recibidos):")
    print(f"   http://127.0.0.1:5000/admin")
    print(f"   http://{local_ip}:5000/admin")
    print(f"{'='*60}\n")
    
    # Ejecutar en todas las interfaces de red (0.0.0.0)
    # para permitir conexiones desde otros equipos
    app.run(host='0.0.0.0', port=5000, debug=True)

