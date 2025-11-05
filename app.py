from flask import Flask, render_template, request, jsonify, send_from_directory
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import os
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.units import cm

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

# Modelo de datos - Impresión (impresora virtual)
class Impresion(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(200), nullable=False)
    contenido = db.Column(db.Text, nullable=False)
    fecha_registro = db.Column(db.DateTime, default=datetime.now)
    ip_cliente = db.Column(db.String(50))
    ruta_pdf = db.Column(db.String(255))

    def to_dict(self):
        return {
            'id': self.id,
            'titulo': self.titulo,
            'contenido': self.contenido,
            'fecha_registro': self.fecha_registro.strftime('%Y-%m-%d %H:%M:%S'),
            'ip_cliente': self.ip_cliente,
            'ruta_pdf': self.ruta_pdf
        }

# Directorio para guardar impresiones (PDFs generados)
impresiones_dir = os.path.join(basedir, 'impresiones')
os.makedirs(impresiones_dir, exist_ok=True)

def generar_pdf_html(titulo: str, contenido: str, output_path: str) -> bool:
    """Genera un PDF simple usando reportlab (impresora virtual)."""
    try:
        c = canvas.Canvas(output_path, pagesize=A4)
        width, height = A4
        margen = 2 * cm
        y = height - margen

        # Título
        c.setFont("Helvetica-Bold", 16)
        c.drawString(margen, y, titulo)
        y -= 22

        # Metadatos
        c.setFont("Helvetica", 9)
        c.setFillColorRGB(0.4, 0.4, 0.4)
        c.drawString(margen, y, "Documento generado por Impresora Virtual")
        c.setFillColorRGB(0, 0, 0)
        y -= 16

        # Contenido con ajuste de líneas
        import textwrap
        c.setFont("Helvetica", 11)
        text = c.beginText(margen, y)
        text.setLeading(14)
        max_chars = 95
        for line in contenido.splitlines():
            wrapped_lines = textwrap.wrap(line, width=max_chars) or [""]
            for wl in wrapped_lines:
                text.textLine(wl)
        c.drawText(text)

        c.showPage()
        c.save()
        return True
    except Exception:
        return False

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

# Endpoint para enviar a "impresora virtual" y generar PDF en el servidor
@app.route('/api/imprimir', methods=['POST'])
def imprimir_documento():
    try:
        data = request.get_json()
        if not data:
            return jsonify({'error': 'Se requiere cuerpo JSON'}), 400

        titulo = (data.get('titulo') or '').strip()
        contenido = (data.get('contenido') or '').strip()
        if not titulo or not contenido:
            return jsonify({'error': 'Los campos "titulo" y "contenido" son requeridos'}), 400

        ip_cliente = request.headers.get('X-Forwarded-For', request.remote_addr)

        # Crear registro de impresión
        impresion = Impresion(titulo=titulo, contenido=contenido, ip_cliente=ip_cliente)
        db.session.add(impresion)
        db.session.commit()

        # Generar PDF
        pdf_filename = f"impresion_{impresion.id}.pdf"
        pdf_path = os.path.join(impresiones_dir, pdf_filename)
        ok = generar_pdf_html(titulo, contenido, pdf_path)
        if not ok:
            return jsonify({'error': 'No se pudo generar el PDF en el servidor'}), 500

        # Guardar ruta y responder
        impresion.ruta_pdf = pdf_filename
        db.session.commit()

        descargar_url = f"/impresiones/{pdf_filename}"
        return jsonify({
            'mensaje': 'Documento enviado a impresora virtual y generado exitosamente',
            'impresion': impresion.to_dict(),
            'descargar_url': descargar_url
        }), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

# Servir archivos PDF generados para descarga
@app.route('/impresiones/<path:filename>', methods=['GET'])
def descargar_impresion(filename):
    try:
        # Servir el PDF inline por defecto; si se pasa ?descargar=1 entonces forzar descarga
        descargar = request.args.get('descargar', '').lower() in ('1', 'true', 'yes')
        return send_from_directory(impresiones_dir, filename, as_attachment=descargar)
    except Exception as e:
        return jsonify({'error': str(e)}), 404

# Endpoint para obtener todas las impresiones (API)
@app.route('/api/impresiones', methods=['GET'])
def obtener_impresiones():
    try:
        impresiones = Impresion.query.order_by(Impresion.fecha_registro.desc()).all()
        return jsonify([imp.to_dict() for imp in impresiones]), 200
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

