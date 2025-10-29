"""
Cliente de ejemplo para enviar datos al servidor Flask
Puedes ejecutar este script desde otro equipo en la red local
"""
import requests
import json
import sys

def enviar_dato(ip_servidor, dato, puerto=5000):
    """
    Envía un dato al servidor Flask
    
    Args:
        ip_servidor: IP del servidor (ej: '192.168.1.100')
        dato: El dato a enviar
        puerto: Puerto del servidor (default: 5000)
    """
    url = f"http://{ip_servidor}:{puerto}/api/registro"
    
    payload = {
        "dato": dato
    }
    
    headers = {
        "Content-Type": "application/json"
    }
    
    try:
        response = requests.post(url, json=payload, headers=headers, timeout=5)
        
        if response.status_code == 201:
            resultado = response.json()
            print(f"✅ Dato enviado exitosamente!")
            print(f"   ID Registro: {resultado['registro']['id']}")
            print(f"   Dato: {resultado['registro']['dato']}")
            print(f"   Fecha: {resultado['registro']['fecha_registro']}")
            return True
        else:
            print(f"❌ Error al enviar dato: {response.status_code}")
            print(f"   Respuesta: {response.text}")
            return False
            
    except requests.exceptions.ConnectionError:
        print(f"❌ Error: No se puede conectar al servidor {ip_servidor}:{puerto}")
        print(f"   Verifica que:")
        print(f"   1. El servidor esté ejecutándose")
        print(f"   2. La IP sea correcta")
        print(f"   3. Ambos equipos estén en la misma red")
        return False
    except requests.exceptions.Timeout:
        print(f"❌ Error: Tiempo de espera agotado")
        return False
    except Exception as e:
        print(f"❌ Error inesperado: {str(e)}")
        return False

def main():
    print("=" * 60)
    print("Cliente de Ejemplo - Envío de Datos")
    print("=" * 60)
    
    # Solicitar IP del servidor
    if len(sys.argv) > 1:
        ip_servidor = sys.argv[1]
    else:
        ip_servidor = input("\nIngresa la IP del servidor (ej: 192.168.1.100): ").strip()
    
    if not ip_servidor:
        print("❌ Error: Debes proporcionar la IP del servidor")
        sys.exit(1)
    
    # Solicitar el dato a enviar
    if len(sys.argv) > 2:
        dato = sys.argv[2]
    else:
        dato = input("Ingresa el dato a enviar: ").strip()
    
    if not dato:
        print("❌ Error: Debes proporcionar un dato")
        sys.exit(1)
    
    print(f"\n📤 Enviando dato al servidor {ip_servidor}...")
    print(f"   Dato: {dato}\n")
    
    enviar_dato(ip_servidor, dato)

if __name__ == "__main__":
    main()

