"""
Script mejorado para consultar la base de datos SQLite
Puedes ejecutarlo de varias formas:
  py consultar_db.py                    - Ver todos los registros
  py consultar_db.py --count            - Solo contar registros
  py consultar_db.py --stats            - Ver estadísticas
  py consultar_db.py --query "SQL"      - Ejecutar query SQL personalizada
"""
import sqlite3
import os
import sys
from datetime import datetime

# Ruta a la base de datos
db_path = os.path.join(os.path.dirname(__file__), 'datos.db')

if not os.path.exists(db_path):
    print(f"Error: No se encuentra la base de datos en {db_path}")
    sys.exit(1)

def ejecutar_query(query):
    """Ejecuta una query SQL y retorna los resultados"""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    try:
        cursor.execute(query)
        resultados = cursor.fetchall()
        column_names = [description[0] for description in cursor.description]
        return resultados, column_names
    finally:
        conn.close()

def mostrar_todos_registros():
    """Muestra todos los registros en formato tabla"""
    query = "SELECT * FROM registro ORDER BY fecha_registro DESC"
    resultados, columnas = ejecutar_query(query)
    
    print("=" * 80)
    print("BASE DE DATOS SQLite - Todos los Registros")
    print("=" * 80)
    print(f"\nTotal de registros: {len(resultados)}\n")
    
    if resultados:
        # Encabezados
        print(f"{'ID':<5} | {'Dato':<40} | {'IP Cliente':<18} | {'Fecha y Hora':<20}")
        print("-" * 80)
        
        for registro in resultados:
            id_reg, dato, fecha_reg, ip_cliente = registro
            # Formatear fecha
            if isinstance(fecha_reg, str):
                fecha_str = fecha_reg[:19] if len(fecha_reg) > 19 else fecha_reg
            else:
                fecha_str = fecha_reg.strftime('%Y-%m-%d %H:%M:%S') if fecha_reg else 'N/A'
            
            dato_str = dato[:40] if len(dato) > 40 else dato
            print(f"{id_reg:<5} | {dato_str:<40} | {ip_cliente or 'N/A':<18} | {fecha_str:<20}")
    else:
        print("No hay registros en la base de datos.")
    
    print("=" * 80)

def mostrar_estadisticas():
    """Muestra estadísticas de la base de datos"""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    print("\n" + "=" * 80)
    print("ESTADISTICAS DE LA BASE DE DATOS")
    print("=" * 80)
    
    # Total de registros
    cursor.execute("SELECT COUNT(*) FROM registro")
    total = cursor.fetchone()[0]
    print(f"\nTotal de registros: {total}")
    
    # Clientes únicos
    cursor.execute("SELECT COUNT(DISTINCT ip_cliente) FROM registro WHERE ip_cliente IS NOT NULL")
    clientes_unicos = cursor.fetchone()[0]
    print(f"Clientes unicos: {clientes_unicos}")
    
    # IPs únicas
    cursor.execute("SELECT DISTINCT ip_cliente FROM registro WHERE ip_cliente IS NOT NULL")
    ips = cursor.fetchall()
    if ips:
        print(f"\nIPs que han enviado datos:")
        for ip in ips:
            cursor.execute("SELECT COUNT(*) FROM registro WHERE ip_cliente = ?", (ip[0],))
            count = cursor.fetchone()[0]
            print(f"  - {ip[0]}: {count} registro(s)")
    
    # Registro más reciente
    cursor.execute("SELECT MAX(fecha_registro) FROM registro")
    fecha_max = cursor.fetchone()[0]
    if fecha_max:
        print(f"\nRegistro mas reciente: {fecha_max}")
    
    # Registro más antiguo
    cursor.execute("SELECT MIN(fecha_registro) FROM registro")
    fecha_min = cursor.fetchone()[0]
    if fecha_min:
        print(f"Registro mas antiguo: {fecha_min}")
    
    print("=" * 80 + "\n")
    conn.close()

def mostrar_solo_count():
    """Solo muestra el conteo de registros"""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM registro")
    total = cursor.fetchone()[0]
    conn.close()
    print(f"Total de registros en la base de datos: {total}")

def ejecutar_query_personalizada(sql_query):
    """Ejecuta una query SQL personalizada"""
    try:
        resultados, columnas = ejecutar_query(sql_query)
        
        print("=" * 80)
        print("RESULTADO DE QUERY SQL")
        print("=" * 80)
        print(f"\nQuery: {sql_query}\n")
        
        if resultados:
            # Mostrar nombres de columnas
            print(" | ".join(columnas))
            print("-" * 80)
            
            # Mostrar resultados
            for row in resultados:
                print(" | ".join(str(val) if val is not None else "NULL" for val in row))
        else:
            print("No se encontraron resultados.")
        
        print(f"\nTotal de filas: {len(resultados)}")
        print("=" * 80)
        
    except sqlite3.Error as e:
        print(f"Error al ejecutar query: {e}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        if sys.argv[1] == "--count":
            mostrar_solo_count()
        elif sys.argv[1] == "--stats":
            mostrar_estadisticas()
        elif sys.argv[1] == "--query" and len(sys.argv) > 2:
            sql_query = " ".join(sys.argv[2:])
            ejecutar_query_personalizada(sql_query)
        elif sys.argv[1] == "--help" or sys.argv[1] == "-h":
            print("""
Uso: py consultar_db.py [opciones]

Opciones:
  (sin argumentos)     - Ver todos los registros
  --count             - Solo contar registros
  --stats             - Ver estadísticas completas
  --query "SQL"       - Ejecutar query SQL personalizada
  --help, -h          - Mostrar esta ayuda

Ejemplos:
  py consultar_db.py
  py consultar_db.py --count
  py consultar_db.py --stats
  py consultar_db.py --query "SELECT * FROM registro WHERE ip_cliente = '10.91.200.6'"
  py consultar_db.py --query "SELECT COUNT(*) as total, ip_cliente FROM registro GROUP BY ip_cliente"
            """)
        else:
            print(f"Opción desconocida: {sys.argv[1]}")
            print("Usa --help para ver las opciones disponibles")
    else:
        mostrar_todos_registros()
        mostrar_estadisticas()

