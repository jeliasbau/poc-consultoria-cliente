# Flujo inicial del ticket

- **Estado:** borrador de discovery; representa el flujo provisional descrito en [spec.md](spec.md).
- **Proposito:** visualizar actores y transiciones principales sin convertir los casos pendientes en reglas de producto.
- **Alcance:** desde la creacion por el cliente hasta la validacion o cierre del ciclo inicial.

## Diagrama

```mermaid
flowchart TD
    Inicio((Inicio))

    subgraph Cliente
        Crear["Crear ticket: servicio permitido,<br/>tipo inicial y descripcion"]
        Aclarar["Aportar aclaraciones"]
        Revisar["Revisar paquete:<br/>clasificacion + alcance + horas"]
        Aprueba{"Aprueba el paquete completo?"}
        Motivo["Registrar motivo del rechazo<br/>en un comentario"]
        Validar["Validar el resultado"]
        Acepta{"Acepta el resultado?"}
    end

    subgraph Consultora
        AsignarValoracion["PM/responsable asigna<br/>quien valora"]
        Valorar["Valorar ticket y confirmar<br/>o corregir la clasificacion"]
        Desacuerdo{"Hay desacuerdo sobre<br/>incidencia/peticion?"}
        Dialogar["Dialogar mediante comentarios<br/>en el mismo ticket"]
        Acuerdo{"Se alcanzo un acuerdo?"}
        FaltaInfo{"Falta informacion?"}
        Alcance["Definir alcance<br/>y estimar horas"]
        AprobacionInterna{"Requiere aprobacion interna?"}
        AprobarInternamente["Aprobar segun la jerarquia<br/>definida para este caso"]
        Enviar["Presentar el paquete al cliente"]
        AsignarEjecucion["Asignar responsable<br/>de ejecucion"]
        Desarrollar["Desarrollar el trabajo"]
        Corregir["Corregir errores y volver<br/>a presentar para validacion"]
    end

    Inicio --> Crear --> AsignarValoracion --> Valorar --> Desacuerdo
    Desacuerdo -->|Si| Dialogar --> Acuerdo
    Acuerdo -->|No; continuar dialogo| Dialogar
    Acuerdo -->|Si| Valorar
    Desacuerdo -->|No| FaltaInfo
    FaltaInfo -->|Si| Aclarar --> Valorar
    FaltaInfo -->|No| Alcance --> AprobacionInterna
    AprobacionInterna -->|Si| AprobarInternamente --> Enviar
    AprobacionInterna -->|No| Enviar
    Enviar --> Revisar --> Aprueba
    Aprueba -->|Rechaza| Motivo --> Rechazado["Estado: Rechazado<br/>flujo posterior pendiente"]
    Aprueba -->|Aprueba| AsignarEjecucion --> Desarrollar --> Validar --> Acepta
    Acepta -->|Si| Cerrado["Validado / ciclo cerrado"]
    Acepta -->|No; encuentra errores| Corregir --> Validar
    Acepta -->|Solicita cambio de alcance u horas| Cambio["Flujo pendiente:<br/>reclasificar o crear otro ticket"]
```

## Lectura y limites

- El cliente selecciona una clasificacion inicial entre **incidencia**, **peticion** o **No estoy seguro**. Esta ultima opcion no es un tercer tipo. La consultora confirma la clasificacion durante la valoracion.
- Si cliente y consultora discrepan sobre la clasificacion, el ticket permanece en valoracion y el dialogo ocurre mediante comentarios. El sistema no convierte automaticamente una incidencia en peticion ni asigna un coste.
- La seleccion del servicio se limita a los servicios para los que el solicitante tenga permiso. Si solo tiene acceso a uno, el comportamiento del formulario sigue por concretar.
- El modelo provisional del cliente incluye peticionario, responsable y responsable del responsable. El responsable seria el aprobador habitual; el responsable del responsable podria intervenir si la aprobacion se deriva a ese nivel. El peticionario tambien puede aprobar si tiene permiso explicito. La asignacion tecnica de permisos queda fuera de este flujo.
- La visibilidad del cliente se restringe a sus servicios autorizados. El peticionario ve tickets propios o en los que participa; el responsable ve tickets de sus servicios asignados; el responsable del responsable ve los de su ambito o los derivados. Ningun rol cliente ve notas internas de la consultora.
- Cualquier usuario cliente autorizado para ver un ticket puede comentar en la conversacion compartida. Aprobar y validar requieren permisos especificos.
- Puede validar el peticionario si tiene permiso; si no, puede hacerlo el responsable o el responsable del responsable segun corresponda. La autorizacion para validar no se presume igual a la autorizacion para aprobar.
- En la consultora, el desarrollador ve solo tickets asignados; el responsable ve los tickets de sus servicios; el responsable del responsable ve los de su ambito o los derivados.
- Se distinguen asignacion a valoracion y asignacion a ejecucion; pueden recaer en el mismo desarrollador o cambiar segun decida el responsable. Se explora que el PM/responsable gestione una cola y delegue valoraciones.
- Los criterios para cambiar la asignacion de ejecucion dependeran del acuerdo entre cliente y consultora o de una decision interna de la consultora, segun corresponda; no se fijan como regla universal ni se automatizan en este flujo.
- Reglas de enrutamiento por tipo, cliente o servicio, o un desarrollador como contacto habitual del cliente, son posibilidades futuras; el diagrama no presupone su automatizacion.
- Hay una conversacion compartida entre cliente y consultora y un espacio separado de notas internas, visible solo para personal de consultora autorizado sobre el ticket. Los permisos concretos para leer o escribir en cada espacio quedan por definir.
- Si estima el desarrollador, su responsable revisa y aprueba la estimacion; puede dialogar con el desarrollador, aceptar su propuesta o cambiar las horas y reescribir el alcance antes de aprobar la version final. Si estima el responsable, puede aprobarla. El responsable de responsable puede intervenir si se decide que la aprobacion pase por el. La ruta concreta no se representa como una configuracion automatica.
- La aprobacion del cliente cubre conjuntamente clasificacion acordada, alcance y horas estimadas. Si rechaza, se registra el motivo y el ticket queda en estado **Rechazado**; el flujo posterior no esta definido.
- Si el cliente encuentra errores durante la validacion, el trabajo vuelve a desarrollo. Si pide un cambio de alcance u horas, el flujo para decidir entre reclasificar o crear otro ticket esta pendiente.
- El ticket conserva su historial durante todo el ciclo. Se propone registrar fecha y hora de entrada y salida de cada etapa; los calendarios de trabajo y el registro de esfuerzo real por persona quedan fuera de este diagrama.

## Pendientes que afectan al flujo

- Como se configura en detalle la aprobacion interna y que ocurre si una estimacion derivada al responsable de responsable no se aprueba.
- Como se asignan los permisos de aprobacion del cliente y cuando se deriva la aprobacion al responsable de responsable.
- Como se asignan servicios y permisos para validar y aprobar a cada usuario.
- Permisos de lectura/escritura de cada espacio de comunicacion.
- Gobierno de la asignacion (ejecucion y reasignaciones): flujo a definir mas adelante, no prioritario.
- Que sigue despues de un rechazo del cliente o de un desacuerdo que no llega a resolverse.
- Como se tramitan los cambios de alcance u horas solicitados durante la validacion.
- Como calcular duraciones con los calendarios laborales de consultora o cliente.
