# WebPython Flask App

Pasos para poner en marcha la aplicación en Windows (PowerShell):

1. Activar el entorno virtual:

```powershell
C:\Users\Dell\Desktop\WebPython\entornovir\Scripts\Activate.ps1
```

2. Instalar dependencias (si añadiste nuevas o creaste el venv de nuevo):

```powershell
C:\Users\Dell\Desktop\WebPython\entornovir\Scripts\python.exe -m pip install -r C:\Users\Dell\Desktop\WebPython\requerimiento.txt
```

3. Copiar y editar el archivo `.env.example` a `.env` si necesitas cambiar credenciales:

```powershell
Copy-Item .env.example .env
# Edita .env con tu editor preferido
```

4. Ejecutar la aplicación Flask:

```powershell
C:\Users\Dell\Desktop\WebPython\entornovir\Scripts\python.exe C:\Users\Dell\Desktop\WebPython\main.py
```

5. Verificar endpoints:

- Home: http://localhost:81/
- Health: http://localhost:81/health  (retorna JSON con estado de DB)

Notas
- `conexion.py` ahora lee las credenciales desde variables de entorno (ver `.env.example`).
- Si tu MySQL requiere contraseña o puerto distinto, actualiza `.env` antes de arrancar.
