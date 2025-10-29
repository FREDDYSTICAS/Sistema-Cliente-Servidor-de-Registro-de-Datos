"""
Script para convertir el documento Markdown a PDF con imágenes incluidas
Usa xhtml2pdf para mejor compatibilidad con Windows
"""
import os
import re
import base64
from pathlib import Path
import markdown
from xhtml2pdf import pisa

def imagen_a_base64(img_path):
    """Convierte una imagen a base64 para incluirla en el HTML"""
    try:
        with open(img_path, 'rb') as img_file:
            img_data = img_file.read()
            img_base64 = base64.b64encode(img_data).decode('utf-8')
            # Detectar tipo MIME basado en la extensión
            ext = img_path.suffix.lower()
            if ext == '.png':
                mime_type = 'image/png'
            elif ext in ['.jpg', '.jpeg']:
                mime_type = 'image/jpeg'
            elif ext == '.gif':
                mime_type = 'image/gif'
            else:
                mime_type = 'image/png'  # Por defecto
            return f'data:{mime_type};base64,{img_base64}'
    except Exception as e:
        print(f"[ERROR] Error al convertir imagen {img_path}: {e}")
        return None

def convertir_markdown_a_pdf(md_file, pdf_file, img_folder='img'):
    """
    Convierte un archivo Markdown a PDF, incluyendo las imágenes correctamente
    """
    print("Iniciando conversión de Markdown a PDF...")
    
    # Leer el archivo Markdown
    with open(md_file, 'r', encoding='utf-8') as f:
        md_content = f.read()
    
    print("[OK] Archivo Markdown leido")
    
    # Obtener directorio base
    base_dir = Path(md_file).parent
    img_path = base_dir / img_folder
    
    # Buscar y reemplazar todas las imágenes
    def procesar_imagen(match):
        alt_text = match.group(1)
        img_path_rel = match.group(2)
        img_full_path = base_dir / img_path_rel
        
        # Verificar que la imagen existe
        if img_full_path.exists():
            # Convertir imagen a base64 para incluirla en el PDF
            img_base64 = imagen_a_base64(img_full_path)
            if img_base64:
                return f'![{alt_text}]({img_base64})'
            else:
                return match.group(0)
        else:
            print(f"[ADVERTENCIA] Imagen no encontrada: {img_path_rel}")
            return match.group(0)  # Mantener el original si no existe
    
    md_content = re.sub(
        r'!\[([^\]]*)\]\(([^)]+)\)',
        procesar_imagen,
        md_content
    )
    
    print("[OK] Rutas de imagenes procesadas")
    
    # Convertir Markdown a HTML
    md = markdown.Markdown(extensions=['extra', 'codehilite', 'fenced_code', 'tables'])
    html_content = md.convert(md_content)
    
    print("[OK] Markdown convertido a HTML")
    
    # Crear HTML completo con estilos CSS compatibles con xhtml2pdf
    html_completo = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <style>
            @page {{
                size: A4;
                margin: 2.5cm;
            }}
            
            body {{
                font-family: DejaVu Sans, Arial, Helvetica, sans-serif;
                font-size: 11pt;
                line-height: 1.6;
                color: #333;
            }}
            
            h1 {{
                font-size: 24pt;
                color: #2c3e50;
                border-bottom: 3px solid #3498db;
                padding-bottom: 10px;
                margin-top: 30px;
                margin-bottom: 20px;
            }}
            
            h2 {{
                font-size: 20pt;
                color: #34495e;
                border-bottom: 2px solid #95a5a6;
                padding-bottom: 8px;
                margin-top: 25px;
                margin-bottom: 15px;
            }}
            
            h3 {{
                font-size: 16pt;
                color: #555;
                margin-top: 20px;
                margin-bottom: 12px;
            }}
            
            h4 {{
                font-size: 14pt;
                color: #666;
                margin-top: 15px;
                margin-bottom: 10px;
            }}
            
            p {{
                margin-bottom: 12px;
                text-align: justify;
            }}
            
            code {{
                background-color: #f4f4f4;
                padding: 2px 6px;
                border-radius: 3px;
                font-family: Consolas, Monaco, monospace;
                font-size: 10pt;
            }}
            
            pre {{
                background-color: #f8f8f8;
                border: 1px solid #ddd;
                border-left: 4px solid #3498db;
                padding: 15px;
                overflow-x: auto;
                font-family: Consolas, Monaco, monospace;
                font-size: 10pt;
                margin: 15px 0;
            }}
            
            pre code {{
                background-color: transparent;
                padding: 0;
            }}
            
            table {{
                border-collapse: collapse;
                width: 100%;
                margin: 20px 0;
            }}
            
            th, td {{
                border: 1px solid #ddd;
                padding: 10px;
                text-align: left;
            }}
            
            th {{
                background-color: #3498db;
                color: white;
                font-weight: bold;
            }}
            
            tr:nth-child(even) {{
                background-color: #f9f9f9;
            }}
            
            img {{
                max-width: 100%;
                height: auto;
                display: block;
                margin: 20px auto;
                border: 1px solid #ddd;
            }}
            
            ul, ol {{
                margin-bottom: 15px;
                padding-left: 30px;
            }}
            
            li {{
                margin-bottom: 8px;
            }}
            
            blockquote {{
                border-left: 4px solid #3498db;
                padding-left: 20px;
                margin: 20px 0;
                font-style: italic;
                color: #555;
            }}
            
            hr {{
                border: none;
                border-top: 2px solid #ecf0f1;
                margin: 30px 0;
            }}
            
            strong {{
                font-weight: bold;
                color: #2c3e50;
            }}
        </style>
    </head>
    <body>
        {html_content}
    </body>
    </html>
    """
    
    print("[OK] HTML completo generado con estilos")
    
    # Convertir HTML a PDF usando xhtml2pdf
    try:
        # Crear archivo PDF
        with open(pdf_file, 'w+b') as pdf_file_handle:
            # Convertir HTML a PDF
            pisa_status = pisa.CreatePDF(
                html_completo,
                dest=pdf_file_handle,
                encoding='utf-8'
            )
            
            if pisa_status.err:
                print(f"[ERROR] Error al generar PDF: {pisa_status.err}")
                return False
            else:
                print(f"[OK] PDF generado exitosamente: {pdf_file}")
                return True
    except Exception as e:
        print(f"[ERROR] Error al generar PDF: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    # Rutas de archivos
    md_file = "TALLER_GESTION_SISTEMAS.md"
    pdf_file = "TALLER_GESTION_SISTEMAS.pdf"
    img_folder = "img"
    
    # Verificar que existe el archivo Markdown
    if not os.path.exists(md_file):
        print(f"Error: No se encuentra el archivo {md_file}")
        exit(1)
    
    # Convertir
    if convertir_markdown_a_pdf(md_file, pdf_file, img_folder):
        print(f"\n{'='*60}")
        print("Conversión completada exitosamente!")
        print(f"Archivo PDF generado: {pdf_file}")
        print(f"{'='*60}")
    else:
        print("\nError en la conversión")
        exit(1)
