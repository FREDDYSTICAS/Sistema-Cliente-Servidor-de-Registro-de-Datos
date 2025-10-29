# Sistema de Registro de Datos - Cliente-Servidor

Aplicación web con arquitectura cliente-servidor desarrollada con Flask, SQLite y SQLAlchemy (ORM) para simular un sistema de información que permite el intercambio de datos entre equipos conectados en una red local (LAN).

## 📋 Características

- Servidor web Flask con SQLite como base de datos
- ORM con SQLAlchemy para gestión de datos
- API REST para recepción de datos
- Interfaz web para visualización de registros
- Compatible con conexiones desde otros equipos en la red local

## 🛠️ Requisitos

- Python 3.7 o superior
- Conexión de red local (LAN) entre equipos

## 📦 Instalación

1. Clona o descarga este proyecto

2. Instala las dependencias:
```bash
pip install -r requirements.txt
```

## 🚀 Uso

### Paso 1: Instalación de Dependencias

1. Clona o descarga el repositorio
2. Instala las dependencias:
```bash
pip install -r requirements.txt
```

### Paso 2: Configurar la Red Local

**Opción A: Red Local (Recomendada)**
- Ambos equipos deben estar conectados a la misma red WiFi o LAN por cable
- Obtener la IP del servidor:
  ```bash
  # Windows
  ipconfig | findstr /i "ipv4"
  
  # Linux/Mac
  ifconfig | grep inet
  ```

**Opción B: Zona con Cobertura (Hotspot)**
1. Windows: Configuración → Red e Internet → Zona con cobertura
2. Activar la zona con cobertura
3. Anotar la IP que se muestra (generalmente 192.168.x.x)

### Paso 3: Iniciar el Servidor

En el equipo servidor, ejecuta:
```bash
python app.py
```

Verás un mensaje como:
```
============================================================
Servidor Flask iniciado

Para clientes (enviar datos):
   http://127.0.0.1:5000
   http://10.91.200.6:5000

Para administrador (ver datos recibidos):
   http://127.0.0.1:5000/admin
   http://10.91.200.6:5000/admin
============================================================
```

**Importante:** Anota la IP que aparece (ejemplo: `10.91.200.6`)

### Paso 4: Usar el Sistema desde el Cliente

**Interfaz Web (Recomendado - No requiere instalación en el cliente):**

1. En otro equipo conectado a la misma red, abre un navegador web
2. Ingresa la URL del servidor:
   ```
   http://[IP_DEL_SERVIDOR]:5000
   ```
   Ejemplo: `http://10.91.200.6:5000`
3. Se mostrará un formulario web
4. Ingresa el dato que deseas enviar y haz clic en "Enviar Dato"

**Cliente Python (Alternativa):**
```bash
python cliente_ejemplo.py
# O con argumentos:
python cliente_ejemplo.py 10.91.200.6 "Mi dato de prueba"
```

### Paso 5: Visualizar los Datos (Administrador)

- Desde cualquier navegador en la red local, accede a:
  ```
  http://[IP_DEL_SERVIDOR]:5000/admin
  ```
  Ejemplo: `http://10.91.200.6:5000/admin`

- La interfaz muestra todos los registros recibidos con:
  - ID del registro
  - Dato recibido
  - IP del cliente que envió el dato
  - Fecha y hora del registro
  - Actualización automática cada 5 segundos

### Paso 6: Consultar Base de Datos (Opcional)

Para ver los datos directamente desde la terminal:
```bash
# Ver todos los registros
python consultar_db.py

# Solo contar registros
python consultar_db.py --count

# Ver estadísticas
python consultar_db.py --stats

# Consulta SQL personalizada
python consultar_db.py --query "SELECT * FROM registro WHERE ip_cliente = '10.91.200.6'"
```

## 🔌 Endpoints del Sistema

### GET /
Interfaz web para clientes - Formulario para enviar datos

### GET /admin
Interfaz web de administración - Visualización de todos los registros recibidos

### POST /api/registro
Registra un nuevo dato desde un cliente

**Request:**
```json
{
  "dato": "Texto o dato a registrar"
}
```

**Response (201):**
```json
{
  "mensaje": "Dato registrado exitosamente",
  "registro": {
    "id": 1,
    "dato": "Texto o dato a registrar",
    "fecha_registro": "2024-01-15 10:30:45",
    "ip_cliente": "192.168.1.101"
  }
}
```

### GET /api/registros
Obtiene todos los registros en formato JSON

**Response (200):**
```json
[
  {
    "id": 1,
    "dato": "Primer dato",
    "fecha_registro": "2024-01-15 10:30:45",
    "ip_cliente": "192.168.1.101"
  },
  {
    "id": 2,
    "dato": "Segundo dato",
    "fecha_registro": "2024-01-15 10:31:20",
    "ip_cliente": "192.168.1.102"
  }
]
```

## 📝 Ejemplo de Uso del Cliente

### Opción 1: Interfaz Web (Recomendado)
Simplemente abre un navegador y accede a `http://[IP_SERVIDOR]:5000` desde cualquier equipo en la red.

### Opción 2: Cliente Python - Desde la línea de comandos:
```bash
# Método 1: Interactivo
python cliente_ejemplo.py

# Método 2: Con argumentos
python cliente_ejemplo.py 10.91.200.6 "Mi dato de prueba"
```

### Opción 3: Cliente Python - Desde código:
```python
import requests

url = "http://10.91.200.6:5000/api/registro"
payload = {"dato": "Mi mensaje"}
response = requests.post(url, json=payload)
print(response.json())
```

## 🗄️ Base de Datos

La aplicación utiliza SQLite con una tabla `Registro` que contiene:
- `id`: Identificador único (auto-incremental)
- `dato`: El dato recibido (String, máximo 200 caracteres)
- `fecha_registro`: Fecha y hora del registro (DateTime)
- `ip_cliente`: IP del equipo que envió el dato (String)

El archivo `datos.db` se crea automáticamente al ejecutar el servidor por primera vez.

## 🔒 Notas de Seguridad

- Esta aplicación está diseñada para uso en redes locales privadas
- No incluye autenticación ni cifrado
- Para uso en producción, considera agregar:
  - Autenticación de usuarios
  - HTTPS/SSL
  - Validación y sanitización de datos
  - Rate limiting

## 🐛 Solución de Problemas

**No puedo conectar desde otro equipo:**
1. Verifica que ambos equipos estén en la misma red
2. Asegúrate de que el firewall permita conexiones en el puerto 5000
3. Verifica que la IP del servidor sea correcta
4. En Windows, puedes necesitar permitir Python en el Firewall de Windows

**El servidor no inicia:**
1. Verifica que el puerto 5000 no esté en uso
2. Comprueba que todas las dependencias estén instaladas
3. Revisa los permisos de escritura para crear la base de datos

## 👥 Autores

- **Freddy Stiven Castro**
- **Felipe Patiño**

## 📄 Licencia

Este proyecto es un ejemplo educativo para simular sistemas de información cliente-servidor.

---

Desarrollado para simular intercambio de datos en una arquitectura cliente-servidor sobre LAN.

## 📚 Estructura del Proyecto

```
Sistema-Cliente-Servidor-de-Registro-de-Datos/
├── app.py                 # Servidor Flask principal
├── cliente_ejemplo.py      # Cliente de ejemplo para terminal
├── cliente_gui.py          # Cliente con interfaz gráfica (opcional)
├── consultar_db.py         # Script para consultar la base de datos
├── convertir_a_pdf.py      # Script para convertir Markdown a PDF
├── obtener_ip.py          # Script auxiliar para obtener IP local
├── requirements.txt       # Dependencias del proyecto
├── README.md              # Este archivo
├── TALLER_GESTION_SISTEMAS.md  # Documento completo del taller
├── TALLER_GESTION_SISTEMAS.pdf  # PDF del taller
├── templates/
│   ├── enviar.html        # Template para formulario de envío
│   └── index.html         # Template para visualización de datos
└── img/                   # Carpeta con capturas de pantalla
    ├── 1.png
    ├── 2.png
    ├── 3.png
    ├── 4.png
    └── 5.png
```

## 🔗 Repositorio

[GitHub - Sistema Cliente-Servidor de Registro de Datos](https://github.com/FREDDYSTICAS/Sistema-Cliente-Servidor-de-Registro-de-Datos.git)

