# PoC Consultoria-Cliente

## Estado

- **Fase:** implementacion local del MVP.
- **Autorizacion vigente:** plan de implementacion aprobado el 2026-12-23.
- **Limite:** datos ficticios y ejecucion local; no autoriza despliegue ni uso de datos reales.
- **Fuente operativa:** [plan de implementacion](.scratch/poc-consultoria-cliente/plan-implementacion-mvp-local.md).

## Preparacion local en Windows

Estos pasos permiten ejecutar el MVP con SQLite en desarrollo, sin instalar PostgreSQL.
Se han usado Python 3.12.8 y Node.js 22.13.0 con npm. Instala Python 3.12 y
Node.js 22 antes de empezar. Abre PowerShell en la raiz del repositorio y comprueba:

```powershell
py -3.12 --version
node --version
npm --version
```

### Primera instalacion

Desde la raiz del repositorio:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r backend\requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

Si ya existe `.env`, no lo sobrescribas: revisa su configuracion. Abre `.env` y
cambia `DATABASE_MODE=postgresql` por `DATABASE_MODE=sqlite`. Manten
`APP_ENV=development`, `DJANGO_DEBUG=true` y `DEMO_AUTH_ENABLED=true` para la
demostracion local. No guardes credenciales reales en el repositorio.

Prepara la base de datos y los usuarios ficticios:

```powershell
.\.venv\Scripts\python.exe backend\src\manage.py migrate
.\.venv\Scripts\python.exe backend\src\manage.py seed_demo_data
```

Instala el frontend:

```powershell
Set-Location frontend
npm ci
Set-Location ..
```

El comando de datos ficticios crea usuarios y un servicio de demostracion, no
crea tickets. La base SQLite y `.env` son locales y estan ignorados por Git:
los tickets creados en otro equipo no se copiaran con el repositorio.

### Iniciar la aplicacion

Abre dos terminales PowerShell en la raiz del repositorio:

```powershell
# Terminal 1: API
.\.venv\Scripts\python.exe backend\src\manage.py runserver 127.0.0.1:8000
```

```powershell
# Terminal 2: frontend
Set-Location frontend
npm run dev
```

Abre [http://localhost:5173/](http://localhost:5173/) y selecciona una identidad
ficticia. La documentacion de la API esta en
[http://localhost:8000/api/docs/](http://localhost:8000/api/docs/). Para detener
la aplicacion, pulsa `Ctrl+C` en cada terminal.

### Comprobar la instalacion

Desde la raiz del repositorio:

```powershell
.\.venv\Scripts\python.exe backend\src\manage.py test workflow.tests.test_ticket_api
Set-Location frontend
npm run build
Set-Location ..
```

SQLite es una alternativa temporal solo para desarrollo. PostgreSQL sigue siendo
el destino aprobado y requiere una instalacion y configuracion independientes.
No expongas estos servidores a la red ni utilices datos reales.

## Documentos

- [Plan de implementacion](.scratch/poc-consultoria-cliente/plan-implementacion-mvp-local.md): alcance aprobado, pasos de trabajo y pendientes.
- [Spec de discovery](.scratch/poc-consultoria-cliente/spec.md): contexto de producto; las hipotesis no son requisitos aprobados.
- [Flujo del ticket](.scratch/poc-consultoria-cliente/flujo-ticket.md), [pantallas](.scratch/poc-consultoria-cliente/pantallas-recorte-b.md) y [roles y permisos](.scratch/poc-consultoria-cliente/roles-permisos-iniciales.md): referencias del dominio para el MVP.
- [Decision de stack](.scratch/poc-consultoria-cliente/decision-stack-inicial.md): razonamiento del stack aprobado, incluido React + TypeScript + Vite.
- [Arranque](arranque.md): instrucciones para continuar el trabajo en un chat nuevo.

El plan gobierna la implementacion. Consultar los documentos de discovery como contexto y no ampliar el alcance ni convertir hipotesis en decisiones sin aprobacion.
