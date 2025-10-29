# Comandos para Subir el Proyecto a GitHub

## Configuración Inicial (Solo la primera vez)

```powershell
# Navegar al directorio del proyecto
cd "C:\Users\HOME\OneDrive\Escritorio\taller en clase"

# Inicializar Git (si no está inicializado)
git init

# Agregar el repositorio remoto
git remote add origin https://github.com/FREDDYSTICAS/Sistema-Cliente-Servidor-de-Registro-de-Datos.git

# Verificar que el remoto está configurado
git remote -v
```

## Subir el Proyecto

```powershell
# Ver el estado de los archivos
git status

# Agregar todos los archivos (excepto los del .gitignore)
git add .

# Ver qué archivos se agregaron
git status

# Crear el commit inicial
git commit -m "Initial commit: Sistema Cliente-Servidor de Registro de Datos"

# Subir al repositorio remoto
git push -u origin main
```

**Nota:** Si la rama se llama `master` en lugar de `main`, usa:
```powershell
git push -u origin master
```

## Si GitHub te pide autenticación

Si te solicita usuario y contraseña:
- Usuario: Tu usuario de GitHub
- Contraseña: Usa un Personal Access Token (no tu contraseña normal)

**Crear Personal Access Token:**
1. GitHub → Settings → Developer settings → Personal access tokens → Tokens (classic)
2. Generate new token
3. Selecciona los permisos: `repo` (todo)
4. Copia el token y úsalo como contraseña

## Comandos Útiles para el Futuro

```powershell
# Ver cambios realizados
git status

# Agregar archivos específicos
git add archivo.py

# Hacer commit de cambios
git commit -m "Descripción de los cambios"

# Subir cambios al repositorio
git push

# Descargar cambios del repositorio
git pull

# Ver historial de commits
git log
```

## Si Hay Errores

### Error: "refusing to merge unrelated histories"
```powershell
git pull origin main --allow-unrelated-histories
```

### Cambiar nombre de rama de master a main
```powershell
git branch -M main
git push -u origin main
```

