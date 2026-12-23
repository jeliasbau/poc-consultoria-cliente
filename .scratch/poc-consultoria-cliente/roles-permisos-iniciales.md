# Borrador inicial de roles y permisos

- **Estado:** primera matriz conceptual de discovery; no es un modelo de seguridad aprobado.
- **Alcance:** recorte B, desde la creacion del ticket hasta la aprobacion o rechazo del paquete por el cliente.
- **Contexto:** parte de los roles y limites provisionales de [spec.md](spec.md), el [flujo del ticket](flujo-ticket.md) y el [diseno de pantallas](pantallas-recorte-b.md).

## Idea base

Separar el **rol**, que sugiere que acciones puede realizar una persona, del **ambito**, que limita sobre que servicios y tickets puede realizarlas. Tener un rol no implica acceso global ni permiso automatico para aprobar.

Esta matriz sirve para empezar y podra adaptarse al crecer el producto. Las capacidades se expresan como candidatas, no como permisos tecnicos ni reglas finales.

## Matriz conceptual

| Rol conceptual | Ambito de lectura provisional | Acciones candidatas en el recorte B | Condiciones y limites |
|---|---|---|---|
| Peticionario del cliente | Tickets que creo o en los que participa, dentro de sus servicios autorizados. | Crear tickets, aportar aclaraciones y comentar en tickets que puede ver. | Aprobar o rechazar solo si recibe permiso explicito para aprobar. No ve notas internas. |
| Responsable del cliente | Tickets de los servicios que tiene asignados. | Comentar; aprobar o rechazar el paquete si esta autorizado. | Es el aprobador habitual en el modelo provisional, pero la autorizacion concreta debe asignarse. No ve notas internas. |
| Responsable superior del cliente | Tickets de su ambito o derivados para su intervencion. | Comentar; aprobar o rechazar si la aprobacion se deriva a su nivel y esta autorizado. | La derivacion y sus condiciones siguen pendientes. No ve notas internas. |
| Valorador de la consultora (por ejemplo, desarrollador asignado) | Tickets que tiene asignados. | Analizar, proponer o corregir la clasificacion de consultoria; pedir aclaraciones; proponer alcance y horas. | Si la persona desarrolla la estimacion, no la aprueba internamente. El acceso a comentarios y notas internas requiere autorizacion. |
| PM o responsable de servicio | Tickets de los servicios bajo su responsabilidad. | Gestionar la cola, asignar la valoracion, revisar propuestas, ajustar alcance u horas, aprobar internamente cuando corresponda y presentar el paquete al cliente. | La gestion de cola y asignacion es una hipotesis operativa. Solo las personas autorizadas pueden leer o escribir notas internas. |
| Responsable superior de la consultora | Tickets de su ambito o derivados. | Intervenir en una aprobacion interna si la jerarquia requiere escalarla. | Si participa, cuando y que sucede si no aprueba siguen pendientes. |

## Reglas transversales candidatas

- El acceso se limita por rol **y** por ambito: servicios autorizados, tickets propios, asignados o derivados, segun corresponda.
- Los usuarios del cliente no acceden a las notas internas de la consultora.
- La conversacion compartida y las notas internas son espacios separados. Los usuarios autorizados del cliente pueden comentar en la conversacion compartida; los permisos concretos del personal de la consultora quedan por definir.
- Comentar no concede permiso para aprobar. La aprobacion del cliente requiere autorizacion especifica, y la aprobacion interna depende de la jerarquia aplicable.
- La aprobacion o el rechazo del cliente se refiere al paquete completo de clasificacion acordada, alcance y horas. El rechazo requiere motivo.
- Este borrador no incluye desarrollo ni validacion de la entrega.

## Pendiente de concretar

- Como se asignan las personas a roles y servicios, y como se determina su ambito.
- Que usuarios de la consultora pueden leer o escribir en cada espacio de comunicacion.
- Quien recibe autorizacion de aprobacion del cliente y cuando se deriva al responsable superior.
- La ruta exacta de aprobacion interna y que ocurre si una estimacion escalada no se aprueba.
- Si existen excepciones o delegaciones temporales y como se reflejan.

Estas preguntas no impiden usar la matriz como punto de partida; se pueden resolver cuando el siguiente nivel de detalle sea necesario.

## Supuesto de permisos para el MVP local

Para probar el flujo con datos ficticios se implementa una matriz minima, no una aprobacion de permisos productivos:

- El peticionario solo ve los tickets que ha creado; el aprobador del cliente ve los tickets de sus servicios.
- El valorador de la consultora solo ve los tickets que tiene asignados; el PM/responsable ve los tickets de sus servicios.
- Cualquier rol con acceso al ticket puede usar la conversacion compartida. Las notas internas quedan limitadas al personal de consultora autorizado para ese ticket.
- La clasificacion, el alcance y las horas de la consultora solo se muestran a usuarios del cliente cuando se presenta el paquete. Un valorador no asignado que tambien tenga un rol de cliente conserva la visibilidad de cliente.
- Solo el peticionario crea tickets; el PM/responsable asigna valoradores y presenta el paquete; solo el aprobador del cliente decide. El rechazo requiere motivo.
- La identidad local se selecciona mediante `X-Demo-User` solo con `APP_ENV=development` y `DJANGO_DEBUG=true`. No sustituye una solucion de autenticacion para un piloto o produccion.

Las reglas de participantes, delegacion, permisos combinados y aprobaciones escaladas siguen pendientes y no se infieren de esta implementacion de prueba.
