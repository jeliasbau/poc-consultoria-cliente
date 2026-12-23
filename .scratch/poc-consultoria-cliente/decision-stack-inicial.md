# Proceso de decision: backend, datos y contrato con el frontend

- **Estado:** recomendacion aprobada para iniciar la implementacion local del MVP; no autoriza despliegue ni uso de datos reales.
- **Alcance:** registrar el stack aprobado para el MVP local y sus limites; el contrato API mantiene desacoplado el frontend.
- **Contexto de producto:** [spec.md](spec.md), [flujo-ticket.md](flujo-ticket.md), [pantallas-recorte-b.md](pantallas-recorte-b.md) y [roles-permisos-iniciales.md](roles-permisos-iniciales.md).

## 1. Resumen

Se usara **Django + Django REST Framework + PostgreSQL** para el backend y los datos, con una API HTTP/JSON descrita con OpenAPI. El frontend del MVP sera **React + TypeScript + Vite** y consumira esa API como cliente independiente.

La separacion importante es la del **contrato de comunicacion**, no necesariamente la de infraestructura: al principio el frontend y el backend pueden desarrollarse localmente y servirse bajo el mismo origen, sin microservicios ni alojamiento en la nube.

## 2. Contexto, alcance y supuestos

### Contexto conocido

- El objetivo es un MVP local con usuarios y datos ficticios; no hay proveedor de alojamiento elegido.
- La persona usuaria conoce SQL, DAX y M, y puede leer algo de Python, pero no se considera desarrolladora.
- La empresa usa distintas tecnologias. La familiaridad con Microsoft no se considera una restriccion de plataforma.
- El recorte de producto es B: crear ticket, valorar, aprobar internamente cuando corresponda y presentar el paquete al cliente para aprobarlo o rechazarlo.
- Las pantallas incluyen vistas distintas para cliente, PM/responsable y valorador.
- Deben separarse la conversacion compartida y las notas internas, y limitar el acceso por rol, servicio y ticket.

### Supuestos de trabajo

- El uso inicial es de bajo volumen y no requiere rendimiento intensivo en CPU ni colaboracion en tiempo real.
- PostgreSQL puede ejecutarse localmente y, si conviene, alojarse mas adelante en un servicio compatible.
- El frontend consumira capacidades de negocio mediante una API; no accedera directamente a la base de datos.
- La identidad productiva, el alojamiento y el uso de datos reales se decidiran antes de cualquier piloto externo.

Estos supuestos no son evidencia de mercado, disponibilidad de un equipo de desarrollo ni requisitos de produccion confirmados.

## 3. Alternativas consideradas

| Alternativa | Ventajas para este caso | Sacrificios y riesgos |
|---|---|---|
| Django con plantillas de servidor, PostgreSQL y HTMX opcional | Menos piezas iniciales; adecuado para formularios y colas; la interfaz se implementa dentro de Django. | La interfaz queda mas acoplada a las plantillas y convenciones del backend. Cambiar a React/Svelte mas adelante requeriria separar y crear una API. No satisface tan directamente la preferencia actual por libertad de frontend. |
| **Django REST Framework + PostgreSQL y frontend independiente** | Contrato explicito entre interfaz y backend; permite cambiar React, Svelte u otro cliente sin reescribir las reglas de negocio. La API puede reutilizarse en otros clientes si aparece esa necesidad. | Algo mas de trabajo inicial: definir y probar la API, mas el cliente frontend. Autenticacion entre origenes y CORS se deberan resolver antes de separar despliegues. |
| Backend y frontend en un stack TypeScript, por ejemplo Next.js + PostgreSQL | Un solo lenguaje principal para interfaz y servidor; ecosistema amplio para UI. | Cambia la implementacion backend propuesta; sigue requiriendo separar y probar las reglas de autorizacion del codigo de presentacion. Anade conceptos de servidor/cliente propios del framework. |

Rust no se descarta como lenguaje, pero no se propone para este MVP: no hay un requisito de rendimiento que justifique asumir mayor complejidad de aprendizaje e implementacion. Podria reconsiderarse si aparecen necesidades concretas o experiencia de equipo relevante.

## 4. Comparacion cualitativa en ocho dimensiones

| Dimension | Django con plantillas | Django REST + frontend independiente | Stack full TypeScript |
|---|---|---|---|
| **Latencia** | Suficiente para el flujo conocido. | Suficiente; la llamada API anade un salto que no parece material para este uso. | Suficiente. No hay un objetivo de latencia definido. |
| **Complejidad** | La menor al inicio. | Moderada: contrato y cliente separados, pero una sola API de negocio. | Moderada; depende de las convenciones del framework y de los limites servidor/cliente. |
| **Fiabilidad** | Menos componentes desplegables. | El contrato y las pruebas reducen desajustes; la disponibilidad seguira dependiendo de la aplicacion y la base de datos. | Puede ser fiable, pero no ofrece por si solo una ventaja necesaria en este flujo. |
| **Coste** | Bajo coste de infraestructura local; el coste principal es construir y mantener. | Algo mas de esfuerzo inicial de desarrollo. El coste futuro de alojamiento no se puede comparar sin volumen ni proveedor. | Coste local similar; el esfuerzo depende de la experiencia real del equipo, hoy desconocida. |
| **Seguridad** | Las reglas se pueden verificar en el servidor, aunque la interfaz y backend esten juntos. | Limite de autorizacion explicito en la API; cada operacion debe verificar identidad, servicio, ticket y accion. La separacion no protege por si sola. | Tambien exige autorizacion en el servidor; ocultar botones en el cliente no es un control de seguridad. |
| **Escalabilidad** | Suficiente para el MVP previsto; sin datos de volumen. | Suficiente y permite escalar cliente y API por separado si una necesidad real lo justifica. | Suficiente; separar servicios ahora no esta justificado. |
| **Reversibilidad** | Menor para cambiar de frontend porque las pantallas dependen de Django. | Mayor para cambiar de frontend si se conserva el contrato HTTP/OpenAPI y se evita acoplar la API a modelos internos de Django. | Media; el frontend y backend pueden seguir compartiendo convenciones del framework. |
| **Encaje organizativo** | Menos conceptos de desarrollo al principio, pero ata la interfaz al framework. | Mejor alineacion con el requisito de flexibilidad; implica aprender y mantener un contrato API y un frontend. Experiencia del equipo aun por validar. | No hay experiencia de desarrollo TypeScript confirmada; no se elige solo por popularidad. |

No hay evidencia suficiente para cuantificar latencia, coste, volumen o esfuerzo de mantenimiento. Las valoraciones son cualitativas y deben revisarse despues de una prueba local.

## 5. Recomendacion provisional

Probar **Django + Django REST Framework + PostgreSQL**, manteniendo el frontend separado a nivel de contrato. No se recomienda microservicios ni desplegar frontend y backend por separado en esta etapa.

### Frontend del MVP local

Se compararon React + TypeScript + Vite y SvelteKit para este cliente de la API. React + Vite ofrece una aplicacion cliente directa, amplia disponibilidad de ejemplos y separacion clara del backend; requiere elegir mas piezas de interfaz y tiene una curva inicial de TypeScript. SvelteKit permite componentes concisos y aporta convenciones integradas, pero sus capacidades de servidor no son necesarias para el MVP previsto.

Se selecciona **React + TypeScript + Vite** para el MVP local, aceptado por el usuario el 2026-12-23. La eleccion es reversible y no cambia el contrato OpenAPI.

PostgreSQL es una base relacional adecuada para tickets, servicios, asignaciones, decisiones e historial, que requieren relaciones y transacciones. Usar PostgreSQL localmente evita desarrollar contra un motor distinto del que podria elegirse para un alojamiento posterior. La seleccion del servicio de alojamiento y su coste quedan aplazados.

Para este MVP se usara PostgreSQL nativo en Windows, no Docker: solo la base de datos necesita un servicio local y asi se evita añadir Docker Desktop y WSL 2 al entorno. Se fija PostgreSQL 17 para el desarrollo local; la instalacion y configuracion se documentaran en el plan. La contrapartida es que la version y el servicio local requieren preparacion en cada maquina.

Django REST Framework ofrece una API HTTP para el frontend. Su documentacion recomienda `drf-spectacular` para generar y presentar esquemas OpenAPI, en vez de depender de su generador OpenAPI integrado, que esta deprecado: [Documenting your API](https://www.django-rest-framework.org/topics/documenting-your-api/). OpenAPI define un contrato HTTP independiente del lenguaje, util para describir operaciones y formatos que pueden consumir clientes distintos: [OpenAPI Specification](https://spec.openapis.org/oas/v3.2.0.html).

## 6. Como evitar limitar el frontend

La separacion debe ser explicita en el contrato y en las pruebas:

1. **API HTTP/JSON documentada.** Definir esquemas de entrada y salida, errores, filtros y operaciones. No exponer directamente modelos ORM ni depender de HTML producido por Django.
2. **Operaciones de negocio completas.** El contrato debe cubrir las acciones de las pantallas, como crear ticket, comentar en el espacio compartido, aportar una nota interna autorizada, enviar una valoracion, aprobar internamente y aprobar o rechazar el paquete del cliente. La lista final se deriva de la matriz de roles y se revisa antes de implementar.
3. **Autorizacion siempre en el backend.** Cada lectura y mutacion comprueba identidad y ambito del usuario. La interfaz puede ocultar acciones no disponibles para facilitar el uso, pero nunca sustituye esa comprobacion.
4. **Separacion de datos internos y compartidos.** La API no devuelve notas internas a clientes ni permite acceder a ellas mediante una ruta alternativa. Leer y escribir cada espacio son permisos diferenciables.
5. **Contrato comprobable.** Validar el esquema OpenAPI y probar solicitudes/respuestas de la interfaz contra el contrato; anadir pruebas de integracion para las acciones permitidas y denegadas por rol.
6. **Cliente intercambiable.** El frontend puede implementarse en React, Svelte, Vue u otra tecnologia que consuma HTTP/JSON. Si cambia, la API y las reglas de negocio no deberian cambiar, salvo que cambien las necesidades del producto.
7. **Sin bloqueo de despliegue.** En local se puede usar un proxy de desarrollo para que el navegador acceda a frontend y API bajo el mismo origen. Evita abrir CORS de forma general. Si mas adelante se despliegan en origenes distintos, se configura una lista de origenes permitidos y se elige un flujo de identidad seguro; ambas decisiones siguen pendientes.

La documentacion de React lo presenta como una biblioteca de interfaz que no prescribe por si sola el enrutamiento ni la obtencion de datos, lo que refuerza que su compatibilidad depende del contrato con el backend, no de usar el mismo lenguaje: [React](https://react.dev/).

## 7. Entorno local y datos ficticios

- Crear identidades de prueba para los perfiles cliente, PM/responsable y valorador.
- Permitir seleccionar una identidad de prueba solo en modo local/desarrollo; el backend debe aplicar de todos modos las reglas de permisos de esa identidad.
- Hacer que la aplicacion falle al arrancar si el selector de identidad de desarrollo se habilita fuera del entorno permitido.
- Mantener pruebas que comprueben que un perfil cliente no puede leer notas internas y que un usuario no accede a servicios o tickets fuera de su ambito.
- No cargar datos ni credenciales reales. El acceso productivo y el proveedor de identidad se resolveran antes de probar con clientes reales.

## 8. Revision adversarial inicial

- **Seguridad — importante:** OpenAPI describe capacidades, pero no otorga permisos. Una API bien documentada aun puede filtrar notas internas si la autorizacion se basa solo en la interfaz. Mitigacion: comprobaciones servidoras por recurso y accion, denegacion por defecto y pruebas negativas por rol.
- **Seguridad/operacion — importante antes de piloto:** el selector de identidades ficticias seria peligroso si llega a un entorno compartido. Mitigacion: restringirlo a desarrollo y verificar la configuracion al arrancar.
- **Ingenieria — observacion:** separar frontend y API anade piezas antes de saber si habra otros clientes. Mitigacion: mantener una aplicacion modular y un solo contrato; no separar despliegues ni crear servicios independientes.
- **Fiabilidad — observacion:** una API y su esquema pueden evolucionar de forma incompatible. Mitigacion: probar el esquema y el cliente en conjunto; mientras no haya consumidores externos, coordinar cambios dentro del mismo proyecto.
- **Coste — desconocido:** no se conocen proveedor, trafico, almacenamiento, disponibilidad esperada ni presupuesto. Mitigacion: aplazar la comparacion de alojamiento y no inventar estimaciones.
- **Encaje del equipo — desconocido:** la persona usuaria no desarrolla habitualmente y no hay un equipo implementador confirmado. Mitigacion: validar primero que puede ejecutarse y probar localmente con instrucciones reproducibles; el esfuerzo de mantenimiento debe formar parte de la prueba.

No se identifica un requisito que justifique Rust, microservicios ni alojamiento cloud desde el primer dia. React + Vite se mantiene como cliente desacoplado, sin dividir los despliegues.

## 9. Prueba de viabilidad y criterios para reconsiderar

Antes de construir el MVP completo, realizar una prueba local estrecha que cubra:

- Crear un ticket con una identidad ficticia de cliente.
- Leerlo y valorarlo con una identidad de consultora autorizada.
- Separar conversacion compartida y nota interna.
- Exponer la propuesta de clasificacion, alcance y horas y registrar la decision del cliente.
- Demostrar que el frontend puede consumir la API a partir del contrato y que las acciones no autorizadas fallan en el backend.

Reconsiderar Django + DRF si la prueba requiere demasiadas convenciones o paquetes para el nivel de interactividad buscado, si el mantenimiento resulta poco comprensible, o si un requisito de UI exige otro enfoque. Reconsiderar PostgreSQL si aparece una restriccion de plataforma o de datos que lo haga inadecuado. No se fijan criterios de rendimiento, volumen o coste hasta que exista evidencia.

## 10. Decision y aprobacion

- **Recomendacion:** Django + Django REST Framework + PostgreSQL; frontend desacoplado mediante HTTP/JSON y OpenAPI.
- **Decision de backend/base de datos/API:** aprobada por el usuario el 2026-12-23 para comenzar el MVP local con datos ficticios.
- **Decision de servidor local:** PostgreSQL nativo de Windows, version 17, aceptado por el usuario el 2026-12-23; no implica una decision de hosting.
- **Frontend del MVP local:** React + TypeScript + Vite, aceptado por el usuario el 2026-12-23.
- **Identidad productiva, alojamiento, CORS entre origenes y uso de datos reales:** pendientes de fases posteriores.
- **Implementacion:** autorizada para el alcance local definido en [plan-implementacion-mvp-local.md](plan-implementacion-mvp-local.md).
- **Aprobacion de produccion o de un despliegue:** no concedida.
