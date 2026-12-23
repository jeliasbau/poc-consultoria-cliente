# Diseno conceptual de pantallas: recorte B

- **Estado:** propuesta conceptual de discovery; pendiente de iteracion y validacion.
- **Alcance:** desde que el cliente crea un ticket hasta que aprueba o rechaza el paquete de clasificacion acordada, alcance y horas.
- **Contexto:** complementa el ciclo provisional descrito en [spec.md](spec.md) y [flujo-ticket.md](flujo-ticket.md). No constituye una especificacion final de producto.

## Principios de la propuesta

- Cliente, PM/responsable y valorador trabajan sobre el mismo ticket, con informacion y acciones distintas segun su rol.
- La conversacion compartida y las notas internas son espacios separados. El cliente no ve notas internas.
- La aprobacion del cliente cubre conjuntamente clasificacion acordada, alcance y horas; no se plantea aprobacion parcial.
- La aprobacion interna tiene lugar cuando corresponda antes de presentar el paquete al cliente.
- Las etiquetas de estado descritas abajo son orientativas; no definen una maquina de estados aprobada.

## Navegacion general

```text
Cliente: lista de tickets -> crear ticket o abrir detalle -> revisar paquete y decidir
PM: cola de valoracion -> abrir detalle / asignar valorador -> revisar y presentar paquete
Valorador: tickets asignados -> valorar y aclarar -> enviar propuesta a revision interna
```

El detalle del ticket concentra la solicitud, la actividad y la conversacion compartida. En las vistas internas incluye tambien la asignacion, las notas internas y, cuando corresponda, la revision del paquete.

## Vista del cliente

### Lista de tickets

- **Proposito:** localizar solicitudes y detectar cuales requieren atencion.
- **Informacion:** titulo, servicio, fecha, estado visible, clasificacion inicial y accion pendiente, si la hay.
- **Acciones:** abrir un ticket, crear uno nuevo si tiene permiso y filtrar por servicio o estado.
- **Visibilidad:** limitada a los servicios autorizados y al ambito del rol. El peticionario ve tickets propios o en los que participa; los responsables ven los de su ambito o los que se les deriven.

### Creacion del ticket

- **Proposito:** registrar una solicitud con contexto suficiente para su valoracion.
- **Campos candidatos:** servicio, titulo, descripcion, resultado esperado y evidencias opcionales; clasificacion inicial de incidencia, peticion o «No estoy seguro».
- **Accion:** enviar la solicitud.
- Si la persona tiene acceso a varios servicios, selecciona uno. Los campos obligatorios y el comportamiento cuando solo tiene acceso a un servicio siguen pendientes.

### Detalle y conversacion compartida

- **Proposito:** seguir la solicitud y centralizar aclaraciones y acuerdos.
- **Informacion:** descripcion, servicio, clasificacion inicial y valoracion de la consultora, etapa actual e historial de actividad.
- **Acciones:** comentar y aportar aclaraciones; revisar el paquete cuando se presente.
- Si hay desacuerdo sobre la clasificacion, se muestran ambas valoraciones y se mantiene el dialogo en el ticket; no se reclasifica automaticamente.

### Revision del paquete

Puede ser una seccion destacada del detalle, no necesariamente una pantalla separada.

- **Informacion:** clasificacion acordada, alcance propuesto y horas estimadas; persona a quien corresponde aprobar y situacion de la aprobacion.
- **Acciones:** aprobar el paquete completo o rechazarlo indicando el motivo.
- Solo una persona autorizada ve las acciones de aprobacion o rechazo. Comentar y aprobar son permisos distintos.

## Vista del PM o responsable

### Cola de valoracion

- **Proposito:** priorizar y distribuir tickets dentro de sus servicios.
- **Informacion:** tickets nuevos o en valoracion, servicio, antiguedad, clasificacion inicial, necesidad de aclaracion o desacuerdo, valorador asignado y etapa.
- **Acciones:** abrir el ticket, asignar o cambiar quien lo valora y seguir casos pendientes de respuesta o revision.

### Espacio de trabajo del ticket

- **Proposito:** coordinar la valoracion sin mezclar contenido compartido e interno.
- **Informacion:** solicitud, conversacion compartida, notas internas separadas, clasificaciones, asignacion y paquete de alcance y horas.
- **Acciones:** conversar con el cliente en el hilo compartido; usar notas internas; asignar o cambiar el valorador; preparar o revisar el paquete; gestionar su revision interna y presentarlo al cliente cuando corresponda.
- Los permisos concretos para leer o escribir en cada espacio siguen pendientes.

### Revision interna

- **Proposito:** revisar la propuesta del valorador cuando se requiere aprobacion interna.
- **Informacion:** propuesta de alcance y horas, autor y situacion de la revision.
- **Acciones:** conversar con el valorador, aceptar su propuesta o modificar alcance y horas antes de aprobar la version final. Si estima el responsable, este puede aprobarla segun el modelo provisional.
- La ruta de escalado al responsable del responsable y el resultado de una revision interna no aprobada siguen pendientes.

## Vista de quien valora

### Tickets asignados

- **Proposito:** consultar la carga de trabajo de valoracion propia.
- **Informacion:** tickets asignados, servicio, etapa y solicitudes que esperan aclaracion.
- **Accion:** abrir un ticket para valorarlo.

### Valoracion del ticket

- **Proposito:** comprender la solicitud y proponer clasificacion, alcance y esfuerzo.
- **Informacion:** contexto aportado por el cliente, conversacion compartida, clasificacion inicial y notas internas que la persona este autorizada a ver.
- **Acciones:** pedir aclaraciones en la conversacion compartida; conversar internamente con el PM; confirmar o corregir la clasificacion de la consultora; redactar el alcance y estimar horas; enviar la propuesta a revision interna cuando corresponda.
- Si el desacuerdo sobre incidencia o peticion no se resuelve, el ticket permanece en valoracion. El proceso posterior sigue pendiente.

## Estados y pendientes que afectan a las pantallas

Como etiquetas orientativas se podrian mostrar: **Nuevo**, **En valoracion**, **Esperando aclaracion**, **Revision interna**, **Pendiente de aprobacion del cliente**, **Aprobado** y **Rechazado**. El flujo nombra explicitamente «En valoracion» para desacuerdos y «Rechazado» tras el rechazo del cliente; la lista completa y las transiciones formales no estan definidas.

Se puede mostrar el tiempo en cada etapa, de acuerdo con la propuesta de registrar sus entradas y salidas. El calculo con calendarios laborales queda fuera del recorte.

Siguen pendientes: campos obligatorios y comportamiento del selector de servicio; configuracion de aprobaciones y derivaciones; permisos concretos para leer o escribir en cada espacio; resolucion de desacuerdos sin acuerdo; y el flujo posterior al rechazo. Desarrollo, validacion y cambios de alcance durante validacion quedan fuera de este diseno.

## Hipotesis de esta propuesta

- Cliente, PM y valorador usan el detalle del mismo ticket, con acciones distintas por rol.
- El paquete se presenta al cliente despues de la aprobacion interna que corresponda.
- Las etiquetas de estado son ayudas de navegacion, no estados de dominio ya aprobados.
