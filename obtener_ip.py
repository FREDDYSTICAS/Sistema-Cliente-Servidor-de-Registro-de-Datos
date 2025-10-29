"""
Script simple para obtener tu IP local automáticamente
Útil para saber qué IP compartir con tu compañero
"""
import socket

def obtener_ip_local():
    """Obtiene la IP local del equipo"""
    try:
        # Conectar a un servidor externo para obtener nuestra IP local
        # No se envía ningún dato, solo se usa para determinar la IP de salida
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))  # Google DNS
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception as e:
        return f"Error: {str(e)}"

if __name__ == "__main__":
    print("=" * 60)
    print("OBTENER IP LOCAL PARA SERVIDOR")
    print("=" * 60)
    print()
    
    ip_local = obtener_ip_local()
    
    print(f"📍 Tu IP local es: {ip_local}")
    print()
    print(f"🔗 URL para compartir con tu compañero:")
    print(f"   http://{ip_local}:5000")
    print()
    print(f"💡 Cuando ejecutes 'python app.py', el servidor")
    print(f"   también mostrará esta IP automáticamente")
    print("=" * 60)

