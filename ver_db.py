"""
Script para ver los datos de la base de datos SQLite directamente
"""
import sqlite3
import os
from datetime import datetime

# Ruta a la base de datos
db_path = os.path.join(os.path.dirname(__file__), 'datos.db')

if not os.path.exists(db_path):
    print(f"Error: No se encuentra la base de datos en {db_path}")
    exit(1)

# Conectar a la base de datos
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

print("=" * 80)
print("BASE DE DATOS SQLite - Registros")
print("=" * 80)

# Obtener todos los registros
cursor.execute("SELECT * FROM registro ORDER BY fecha_registro DESC")
registros = cursor.fetchall()

# Obtener nombres de columnas
column_names = [description[0] for description in cursor.description]

print(f"\nTotal de registros: {len(registros)}\n")

if registros:
    # Imprimir encabezados
    print(f"{'ID':<5} | {'Dato':<30} | {'IP Cliente':<20} | {'Fecha y Hora':<20}")
    print("-" * 80)
    
    # Imprimir cada registro
    for registro in registros:
        id_reg, dato, fecha_reg, ip_cliente = registro
        # Formatear fecha si es string
        if isinstance(fecha_reg, str):
            fecha_str = fecha_reg
        else:
            fecha_str = fecha_reg.strftime('%Y-%m-%d %H:%M:%S') if fecha_reg else 'N/A'
        
        print(f"{id_reg:<5} | {dato[:30]:<30} | {ip_cliente or 'N/A':<20} | {fecha_str:<20}")
else:
    print("No hay registros en la base de datos.")

print("\n" + "=" * 80)

# Opcional: mostrar estadísticas
cursor.execute("SELECT COUNT(*) FROM registro")
total = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(DISTINCT ip_cliente) FROM registro")
clientes_unicos = cursor.fetchone()[0]

print(f"\nEstadisticas:")
print(f"  - Total registros: {total}")
print(f"  - Clientes unicos: {clientes_unicos}")

conn.close()

