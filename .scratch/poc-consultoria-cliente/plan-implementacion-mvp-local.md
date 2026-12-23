# Plan de implementacion del MVP local

- **Estado:** aprobado para iniciar trabajo local por incrementos; no autoriza despliegue ni uso de datos reales.
- **Aprobacion registrada:** 2026-12-23.
- **Proposito:** servir como handoff para empezar en un chat nuevo sin reconstruir el historial.
- **Contexto del producto:** [spec.md](spec.md), [flujo-ticket.md](flujo-ticket.md), [pantallas-recorte-b.md](pantallas-recorte-b.md) y [roles-permisos-iniciales.md](roles-permisos-iniciales.md).
- **Razonamiento de stack:** [decision-stack-inicial.md](decision-stack-inicial.md).

## Decisiones aprobadas para empezar

- Construir un MVP local con usuarios y datos ficticios.
- Backend con Django + Django REST Framework y PostgreSQL.
- Base de datos local PostgreSQL 17 nativa de Windows; la instalacion aun esta pendiente.
- Comunicar backend y frontend mediante API HTTP/JSON descrita con OpenAPI. Se propone `drf-spectacular` para el esquema.
- Frontend React + TypeScript + Vite, desacoplado de Django mediante la API.
- Implementar permisos en el backend para cada lectura y accion; la interfaz no es una frontera de seguridad.

Esta aprobacion no elige proveedor de alojamiento, identidad productiva ni reglas de permisos mas detalladas que las descritas como provisionales.

## Alcance del MVP candidato

Desde que el cliente crea un ticket hasta que aprueba o rechaza el paquete de clasificacion acordada, alcance y horas. Incluir:

- Crear tickets en servicios autorizados.
- Cola y asignacion de valoracion por PM/responsable.
- Clasificacion y aclaraciones entre cliente y consultora.
- Propuesta de alcance y horas y aprobacion interna cuando corresponda.
- Conversacion compartida y notas internas separadas.
- Presentacion del paquete al cliente y aprobacion o rechazo con motivo obligatorio.
- Visibilidad y acciones por rol, servicio y ticket.
- Historial de etapas suficiente para probar el flujo.

Quedan fuera: desarrollo, validacion de la entrega, proceso posterior al rechazo, cambios de alcance durante validacion, registro de esfuerzo real, calendarios laborales, integraciones y uso de clientes o datos reales.

## Plan de trabajo

1. **Preparar el entorno local:** revisar el estado de Git y las herramientas disponibles; definir una forma reproducible de ejecutar Django y PostgreSQL localmente. No desplegar ni instalar servicios externos.
2. **Elegir el frontend (completado):** React + TypeScript + Vite, aceptado el 2026-12-23. La comparacion y sus trade-offs estan en [decision-stack-inicial.md](decision-stack-inicial.md).
3. **Definir y probar el contrato API:** describir las acciones de las pantallas, sus formatos de entrada/salida y errores en OpenAPI. Evitar exponer modelos ORM directamente.
4. **Construir un corte vertical:** crear ticket con identidad ficticia de cliente; asignarlo y valorarlo con identidad de consultora; mostrar claramente conversacion compartida y notas internas.
5. **Completar la decision del paquete:** incorporar aprobacion interna condicional y aprobacion o rechazo del cliente.
6. **Validar permisos y comportamiento:** probar acciones permitidas y denegadas por rol, servicio y ticket; comprobar que el cliente nunca puede leer notas internas. Ejecutar pruebas relevantes y documentar como iniciar la aplicacion localmente.
7. **Revisar antes de ampliar:** hacer una revision adversarial de los limites de acceso y de la facilidad de mantenimiento. Aplazar autenticacion real y alojamiento hasta que exista una necesidad de piloto externo.

Cada paso debe conservar las decisiones y preguntas abiertas; no convertir una hipotesis de discovery en una regla silenciosamente.

## Estado de avance

- La base del backend Django/DRF y el frontend React/Vite estan implementados para el corte local de tickets; se agrego la migracion inicial de `workflow`.
- `DATABASE_MODE=sqlite` habilita una base SQLite persistente solo en desarrollo; `postgresql` sigue siendo el modo predeterminado y el destino aprobado. El archivo local `backend/src/db.sqlite3` queda ignorado por Git.
- La base SQLite local se migro y se cargo con identidades ficticias y una solicitud de ejemplo; el backend responde en `http://127.0.0.1:8000/`.
- La API cubre la creacion, lectura, asignacion, valoracion, conversacion compartida, notas internas, aclaraciones y decision del paquete. OpenAPI esta disponible en `/api/schema/` y Swagger UI en `/api/docs/`; la generacion del esquema valida sin errores.
- Las 10 pruebas de `workflow.tests.test_ticket_api` pasan usando una base SQLite temporal en memoria. Esto no sustituye la validacion contra PostgreSQL.
- La valoracion de la consultora se oculta a usuarios del cliente hasta presentar el paquete; los limites de notas internas y roles combinados tambien estan cubiertos por pruebas.
- El frontend esta disponible en `http://localhost:5173/`; el build de produccion pasa y lint termina con dos advertencias React sobre actualizaciones de estado en efectos.
- Al desconectar la VPN del cliente, npm instalo los bindings nativos y `drf-spectacular` se instalo desde los requisitos declarados.
- Winget descargo y verifico PostgreSQL 17.12, pero la instalacion se cancelo al iniciarse con `0x800704c7`. No se detecta servicio PostgreSQL ni cliente local; hace falta completar la instalacion con permisos de administrador.

## Estado inicial del entorno local

Comprobado el 2026-12-23: Python 3.12.8, Node.js 22.13.0 y npm 10.9.2 disponibles. Django, Django REST Framework y drf-spectacular no estan instalados; tampoco se encontraron Docker ni PostgreSQL (cliente, servidor o servicio). Se eligio PostgreSQL 17 nativo de Windows para evitar instalar Docker Desktop/WSL 2; la instalacion local sigue pendiente.

## Requisitos para el entorno de desarrollo

- Crear identidades y datos ficticios para pruebas.
- Si se incluye un selector de identidad/rol de desarrollo, debe funcionar solo en local/desarrollo y el backend debe aplicar igualmente los permisos de esa identidad.
- La aplicacion debe rechazar el selector de identidades ficticias si se habilita fuera del entorno permitido.
- No guardar credenciales reales ni conectar servicios de clientes.
- Preferir PostgreSQL local al mismo motor en posibles entornos posteriores; comprobar primero si Docker o PostgreSQL ya estan disponibles.
- Mantener instrucciones sencillas para iniciar, probar y parar el entorno.
- No hacer commit, push ni operaciones remotas salvo peticion explicita.

## Pendientes

- Asignacion detallada de usuarios a roles y servicios, y permisos precisos de lectura/escritura.
- Proveedor y flujo de identidad productiva.
- Alojamiento, despliegue, CORS para origenes productivos y requisitos operativos.
- Criterios de exito del MVP y validacion con usuarios reales.

Para continuar en otro chat, usa las instrucciones de [arranque.md](../../arranque.md). Este plan es la unica fuente operativa del alcance aprobado y sus pasos; README y arranque enlazan aqui en lugar de duplicar sus detalles.
