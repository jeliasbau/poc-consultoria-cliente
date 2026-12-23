# Descubrimiento inicial: plataforma de colaboracion consultora-cliente

- **Fecha de inicio:** 2026-12-23
- **Estado:** borrador de descubrimiento; no aprobado como especificacion de producto.
- **Origen:** conversacion exploratoria con el usuario. No contiene nombres de clientes ni datos confidenciales.
- **Alcance de esta nota:** conservar el contexto, observaciones, hipotesis y preguntas abiertas para continuar en nuevos chats.

## 1. Resumen

Se explora una plataforma para coordinar la relacion operativa entre una consultora y un cliente cuando participan varias areas de servicio. El problema observado no se limita a crear tickets: la informacion y las decisiones pueden quedar repartidas entre hojas de calculo, correo, Teams, sistemas de tickets, herramientas de desarrollo y repositorios documentales.

La vision expresada es ofrecer un lugar coherente para cliente, consultores, desarrolladores y responsables, con una perspectiva interna de la cuenta y una experiencia compartida con el cliente. No se ha decidido si el producto reemplazaria herramientas existentes, se integraria con ellas o combinaria ambos enfoques.

## 2. Observaciones comunicadas por el usuario

Estas son observaciones cualitativas relatadas por el usuario; aun no se han documentado con muestras, mediciones ni validacion formal.

### 2.1 Flujo de solicitudes y trabajo

- Un cliente usa una hoja Excel compartida como registro de incidencias y peticiones; los consultores deben revisarla para detectar novedades.
- Las descripciones pueden carecer de adjuntos o contexto suficiente, lo que lleva a crear hojas adicionales o continuar la conversacion por correo.
- Las solicitudes ambiguas generan aclaraciones con copias a managers.
- A veces hay que decidir si una peticion es incidencia, solicitud o cambio de alcance antes de estimarla.
- La estimacion puede requerir aprobacion interna y luego aprobacion del cliente, posiblemente con su propia cadena de responsables.
- Tras ejecutar el trabajo, se actualiza el Excel y se comunica el resultado por correo.
- La validacion del cliente puede generar nuevas conversaciones, capturas, correcciones y revalidaciones.
- Las horas y el consumo pueden ser dificiles de seguir para consultora, manager y cliente.

### 2.2 Coordinacion y conocimiento

- El contexto se reparte entre correo, reuniones, canales de Teams, chats privados, hojas de calculo y documentos.
- Puede haber varios formatos y repositorios documentales, incluidos espacios de SharePoint de la consultora y del cliente.
- Las reuniones de seguimiento son utiles, pero a veces compensan una visibilidad deficiente del estado del trabajo.
- Las propuestas pueden implicar responsables de ambas organizaciones, revisiones, reestimaciones, aprobaciones y varias rondas de comunicacion.

### 2.3 Trabajo entre areas de servicio

- Una misma consultora puede atender a una cuenta desde areas distintas (por ejemplo, SAP, comercial o Microsoft) de forma aislada.
- El cliente puede desconocer que otros equipos de la consultora ya trabajan para el o no saber a quien acudir para otro tema.
- El usuario ha observado patrones parecidos con distintas tecnologias, clientes, roles y tambien en conversaciones con colegas de otras consultoras.
- Esto es evidencia cualitativa de repeticion en la experiencia del usuario; no demuestra prevalencia del mercado ni disposicion a pagar.

### 2.4 Brecha entre negocio y desarrollo

- El cliente o negocio puede no introducir directamente necesidades en la herramienta de desarrollo.
- Un manager o PM puede actuar como intermediario: interpretar la necesidad, crear tareas/issues, gestionar estimaciones y explicar despues el resultado.
- Esa traduccion manual puede perder contexto o producir resultados que no cubren la necesidad original.
- GitHub y Azure DevOps ofrecen capacidades establecidas para trabajo de desarrollo (issues, tableros, aprobaciones de codigo y PRs); reemplazarlos podria ser dificil y no esta decidido que el producto deba hacerlo.
- En algunos entornos existen cadenas entre sistemas operativos como Maximo, Jira y reporting con ETL/SQL/Power BI. Puede haber SLA por ticket sin una vista sencilla del flujo completo de trabajo, horas y aprobaciones.

## 3. Problema e hipotesis

### Problema provisional

En algunos servicios de consultoria, cliente y proveedor coordinan solicitudes, alcance, aprobaciones, ejecucion, horas, validacion y documentacion mediante herramientas y canales separados. Cuando participan varias areas, puede faltar una vision compartida de quien trabaja en la cuenta, que se acordo, en que estado esta cada trabajo y que necesita atencion.

### Hipotesis de producto

Una plataforma con un espacio de cuenta y trabajo compartido, pero con vistas y permisos diferenciados, podria reducir la coordinacion manual y mejorar la continuidad entre cliente, responsables, consultores y equipos tecnicos.

### Hipotesis de valor

- El cliente podria entender que equipos le atienden y seguir el trabajo autorizado sin conocer la estructura interna de la consultora.
- La consultora podria coordinar mejor los servicios que presta a una cuenta y detectar dependencias o necesidades entre areas.
- Las solicitudes conservarian su contexto desde el origen hasta la entrega.
- Estimaciones, aprobaciones, horas reales y validaciones podrian relacionarse sin confundir sus significados.

Estas hipotesis no estan validadas ni cuantificadas.

## 4. Vision, objetivo y alcance provisional

### Vision provisional

Que cliente y consultora puedan colaborar sobre una vision coherente de los servicios y trabajos de una cuenta, sin perder los limites de confidencialidad y responsabilidad de cada parte.

### Objetivo de descubrimiento

Definir y evaluar un PoC acotado que permita comprobar si una experiencia de cuenta y trabajo compartida resuelve una friccion concreta mejor que la combinacion actual de herramientas.

### Intencion de producto

La vision puede abarcar tickets, propuestas, horas, documentacion y coordinacion entre areas. No se ha acordado que todo forme parte del primer PoC ni que se reemplacen los sistemas actuales.

### Posibles capacidades a explorar

- Vista interna de una cuenta y sus areas de servicio, contactos, responsables y trabajos activos.
- Espacio compartido con el cliente para solicitudes, aclaraciones, acuerdos, aprobaciones, estado y validacion.
- Relacion entre una necesidad de negocio y las tareas tecnicas que la implementan.
- Seguimiento de estimacion, aprobacion, horas reales y consumo, manteniendo cada concepto separado.
- Propuestas y cambios de alcance vinculados al trabajo correspondiente.
- Acceso a documentacion y evidencias sin crear repositorios duplicados innecesarios.
- Historial claro de decisiones, responsables y comunicaciones relevantes.

## 5. Usuarios y roles por explorar

- Cliente que crea una solicitud o aporta contexto y evidencias.
- Cliente tecnico que aclara o valida el trabajo.
- Responsable/aprobador del cliente para estimaciones, horas, alcance o propuestas.
- Consultor o desarrollador que analiza y ejecuta el trabajo.
- Manager o PM que coordina entrega, estimaciones y comunicacion.
- Responsable de servicio o de cuenta que necesita una vista de varias areas.
- Responsables de nivel superior que aprueban o intervienen en excepciones.

Como modelo provisional para el cliente se consideran tres niveles: peticionario, responsable y responsable del responsable. El responsable seria el aprobador habitual; el responsable del responsable podria participar si la aprobacion se deriva a ese nivel, y el peticionario podria aprobar si tiene permiso explicito. Estos perfiles son distintos de los roles de la consultora y no implican la misma visibilidad. La asignacion detallada de permisos sigue pendiente.

La visibilidad provisional de tickets para el cliente se limita primero a los servicios autorizados del usuario. Dentro de ese ambito, el peticionario ve los tickets que creo o en los que participa; el responsable ve los tickets de los servicios que tiene asignados; y el responsable del responsable ve los de su ambito o los que se le deriven para aprobar. Todos ven solo la informacion compartida con el cliente, no las notas internas de la consultora. Cualquier usuario cliente autorizado para ver un ticket puede comentar en su conversacion compartida.

En la consultora, el desarrollador ve solo los tickets que tiene asignados; el responsable ve los tickets de sus servicios; y el responsable del responsable ve los de su ambito o los que se le deriven. La asignacion concreta de servicios y tickets queda por definir.

Se distinguen dos espacios de comunicacion: una conversacion compartida entre cliente y consultora, y notas internas separadas, visibles solo para personal de la consultora autorizado sobre el ticket. La asignacion de permisos concretos para leer o escribir en cada espacio queda pendiente.

La validacion de la entrega sigue tambien permisos: puede validar el peticionario si esta autorizado; si no, puede hacerlo el responsable o el responsable del responsable segun corresponda. El permiso de validar no se asume identico al de aprobar.

Los roles son hipotesis descriptivas, no un modelo de permisos final aprobado. Los permisos para validar y aprobar son especificos y distintos entre si; la asignacion de usuarios a servicios o roles sigue pendiente.

La primera matriz conceptual para el recorte B se documenta en [borrador inicial de roles y permisos](roles-permisos-iniciales.md). Separa las capacidades candidatas del rol de su ambito de acceso y mantiene abiertas las reglas de asignacion y aprobacion.

## 6. Principios y limites importantes

- Una cuenta compartida no implica que todos deban ver toda la informacion.
- Deben distinguirse la vista interna de la consultora, los espacios de cada servicio/proyecto y la informacion compartida con el cliente.
- La informacion comercial interna, notas de gestion, margenes y otros datos restringidos no deben aparecer automaticamente en la vista del cliente.
- No confundir SLA (objetivo de tiempo de respuesta/resolucion), esfuerzo estimado, horas aprobadas y horas realmente trabajadas.
- Evitar que la plataforma sea otro canal que obligue a duplicar actualizaciones.
- No decidir aun si GitHub/Azure DevOps se mantienen, se integran o se reemplazan en algun alcance.
- No asumir que CRM, PSA, ITSM, DevOps, Teams o SharePoint estan disponibles o tienen una configuracion concreta en la empresa del usuario.
- No usar datos de clientes ni nombres de personas en este repositorio.

## 7. Audiencia y posible encaje comercial

Se consideran tres posibles rutas, sin elegir:

1. Herramienta interna para mejorar la operacion de la consultora.
2. Solucion que la consultora podria ofrecer a sus clientes.
3. Producto para otras consultoras u organizaciones con problemas similares.

El usuario no conoce aun suficientemente la oferta comercial de su empresa como para evaluar si habria solapamiento con productos, licencias, implantaciones o alianzas existentes.

Un informe comercial preliminar puede estudiar categorias y alternativas publicas. Sin conversaciones con compradores/usuarios ni datos de uso, no debe presentarse como validacion de mercado, ROI o disposicion a pagar. El usuario prefiere no buscar clientes ni entrevistar personas por ahora; primero quiere entender y estructurar la idea.

## 8. Alternativas de producto pendientes

1. **Reemplazo amplio:** una plataforma que sustituya gran parte de Excel, sistemas de tickets y gestion del trabajo.
2. **Espacio de cuenta y coordinacion:** centralizar la experiencia y el flujo consultora-cliente, manteniendo inicialmente herramientas tecnicas especializadas conectadas.
3. **Configuracion de herramientas existentes:** adaptar o integrar productos existentes antes de crear un producto independiente.

El usuario inicialmente imagina una herramienta que sustituya varias herramientas, pero reconoce la dificultad de desplazar GitHub/Azure DevOps y aun no ha decidido si la planificacion tecnica debe formar parte del producto.

## 9. Metodologia de trabajo prevista

- Usar practicas FDE para entender proceso, problema, viabilidad y criterios de exito; tratar el contexto observado como hipotesis hasta contrastarlo.
- Usar modelado de dominio para aclarar terminos y relaciones de negocio.
- Usar System Design Thinking para comparar alternativas y explicitar trade-offs, con revision adversarial y aprobacion humana.
- Aplicar skills de especificacion, ingenieria, pruebas y seguridad solo cuando el trabajo concreto lo requiera; no cargar todas las capas por defecto.
- Se pueden consultar y reutilizar selectivamente skills, material FDE y System Design Thinking del repositorio de aprendizaje `C:\Dev\poc-investigacion-engineer`. En chats nuevos, leer solo los recursos pertinentes; no asumir que todo el contenido o sus instrucciones especificas aplican a este producto.
- Si se incorporan archivos al nuevo repositorio para portabilidad, hacerlo solo cuando aporten valor, conservar procedencia y excluir configuracion/perfiles Fabric, datos, credenciales, arquitectura del caso Distribuciones Norte y reglas que no correspondan.
- Distinguir discovery, prototipo, PoC tecnico y MVP:
  - Un **prototipo** prueba flujos y comprension de pantallas.
  - Un **PoC** reduce un riesgo tecnico o de factibilidad concreto.
  - Un **MVP** ofrece valor util a usuarios reales dentro de un alcance acotado.
- Sin validacion con usuarios, no describir el PoC como MVP validado.

## 10. Candidatas tecnicas, no decisiones

- Una aplicacion web adaptable a movil es una candidata natural para acceso de cliente y consultora.
- La capa operativa probablemente necesite datos transaccionales y controles de acceso adecuados; Fabric no esta elegido como nucleo operativo.
- Fabric podria considerarse despues para analitica sobre horas, presupuesto, carga o tendencias, si el caso lo justifica.
- No se ha elegido framework, base de datos, identidad, hosting, integraciones ni estrategia de multi-tenancy.
- No se ha aprobado ninguna escritura ni despliegue en Azure/Fabric.

## 11. Riesgos y preguntas abiertas

- Que parte del problema se debe a herramientas, cual a proceso/roles y cual a incentivos o capacidad.
- Quien es el comprador y quien tiene presupuesto: consultora, cliente, ambas partes u otro.
- Que sistemas son fuente de verdad para cuentas, solicitudes, horas, propuestas y documentos.
- Si se necesita una experiencia compartida con clientes externos desde el primer PoC.
- Que nivel de visibilidad necesita cada rol y como separar datos entre areas, proyectos, cliente y consultora.
- Si la plataforma gestiona tareas tecnicas o enlaza sistemas de desarrollo existentes.
- Si una vista de cuenta multi-area crea valor practico suficiente frente a CRM, PSA, ITSM y herramientas ya disponibles.
- Que oferta propia, licencias, partners o servicios de la consultora podrian solaparse con el producto.
- Que proceso pequeño probaria la hipotesis sin implementar todos los modulos.
- Como medir mejora: tiempo de coordinacion, espera de aprobaciones, duplicacion, discrepancias de alcance, horas no visibles u otras metricas por acordar.

## 12. Proximo trabajo recomendado

1. Refinar este brief sin convertir hipotesis en requisitos.
2. Crear un mapa visual del ciclo actual y de los actores, manteniendo anonimos cliente y empresa.
3. Aclarar el dominio: cuenta, area de servicio, trabajo/engagement, solicitud, propuesta, estimacion, aprobacion, imputacion, entrega y documento.
4. Preparar un analisis comercial de escritorio de categorias y productos existentes, explicitando limites de evidencia.
5. Formular varias alternativas de alcance y arquitectura; aplicar las ocho dimensiones y las lentes de revision del metodo de System Design.
6. Diseñar pantallas conceptuales para vista interna y vista del cliente.
7. Solo despues seleccionar un PoC, sus datos sinteticos, stack candidato y criterios verificables.

No se ha tomado ninguna decision de arquitectura, marca, stack, modelo de negocio ni alcance de MVP.

## 13. Charter inicial propuesto (pendiente de aprobacion)

Este charter organiza la exploracion; no convierte las hipotesis en requisitos ni constituye una decision aprobada de producto.

### Objetivo de descubrimiento

Determinar si una friccion concreta de coordinacion entre cliente y consultora justifica una experiencia compartida, y delimitar un experimento acotado antes de elegir tecnologia.

### Mision y vision provisionales

- **Mision provisional:** hacer mas comprensible y trazable la colaboracion operativa entre cliente y consultora, evitando duplicacion y protegiendo la informacion de cada parte.
- **Vision provisional:** que ambas partes compartan una imagen fiable del trabajo y los acuerdos de una cuenta, sin borrar sus distintas responsabilidades ni sus limites de acceso.

### Usuarios candidatos

- Solicitantes y validadores del cliente.
- Aprobadores del cliente.
- Consultores y desarrolladores.
- PMs y managers.
- Responsables de servicio y de cuenta.

Son perfiles a explorar, no roles ni permisos definidos.

### Valor esperado como hipotesis

- **Para el cliente:** mayor claridad sobre solicitudes, compromisos, estado y validacion.
- **Para la consultora:** mejor continuidad del contexto y coordinacion entre equipos y areas.

Estas expectativas no tienen ROI ni metricas objetivo acordados.

### Alcance candidato a explorar

Explorar un flujo acotado desde la solicitud hasta su clasificacion, acuerdo o aprobacion, ejecucion y validacion; la relacion entre necesidad de negocio y trabajo tecnico; el estado e historial compartidos; y la separacion entre la vista interna y la del cliente. Propuestas, horas y documentos son posibles extensiones, no requisitos del primer experimento.

### Fuera de alcance por ahora

- Decidir marca, stack, arquitectura, modelo comercial o comprador.
- Sustituir sistemas existentes o implementar todos los modulos imaginados.
- Asumir integraciones concretas con CRM, PSA, ITSM, DevOps, Teams o SharePoint.
- Presentar el analisis de escritorio como validacion de mercado o llamar MVP validado a un PoC sin validar.
- Usar datos reales de clientes o escribir/desplegar en Azure o Fabric.

### Secuencia de descubrimiento propuesta

1. Acordar el charter y modelar actores, terminos y un flujo actual, separando observaciones relatadas, inferencias e hipotesis.
2. Comparar de forma documental las rutas comerciales consideradas y las categorias o alternativas publicas, sin entrevistas ni contacto con clientes.
3. Comparar alternativas de producto y arquitectura. Para decisiones arquitectonicas sustanciales, usar System Design Thinking con alternativas reales, trade-offs en ocho dimensiones y revision adversarial; no aceptar un ADR sin aprobacion.
4. Explorar conceptualmente las vistas interna y del cliente, sus flujos y limites de visibilidad.
5. Elegir un riesgo concreto para un PoC, con datos sinteticos y criterios verificables.
6. Considerar un MVP solo despues de evaluar el PoC y acordar usuarios, permisos, fuentes de verdad y criterios de exito.

Un prototipo explora flujos y comprension visual; un PoC reduce una incertidumbre tecnica o de factibilidad; un MVP ofrece valor util a usuarios reales dentro de un alcance acotado. Sin validacion con usuarios, el resultado no se presentara como MVP validado.

### Incertidumbres que condicionan los siguientes pasos

Para elaborar el mapa inicial de dominio, el contexto actual puede tratarse como provisional. Seleccionar un PoC requiere escoger un flujo representativo y la friccion que se quiere comprobar. Disenar permisos detallados o arquitectura requiere aclarar que informacion seria interna o compartida y si el experimento necesita un cliente externo desde el inicio. La ruta comercial, el comprador y un posible solapamiento con la oferta de la consultora condicionan decisiones de producto y comercializacion, pero no bloquean el mapa inicial.

## 14. Ciclo inicial del ticket (modelo provisional de discovery)

Este ciclo recoge el punto de partida acordado durante el discovery. Es un modelo de trabajo, no una especificacion final de producto ni una decision de implementacion. Los campos y reglas no confirmados se indican como candidatos o preguntas abiertas.

El diagrama asociado esta en [flujo inicial del ticket](flujo-ticket.md).

### Flujo principal

1. **Creacion por el cliente.** Se crea un unico ticket que se actualiza durante su vida. El formulario candidato incluye titulo y descripcion de la necesidad; resultado esperado y evidencias pueden ser opcionales. El solicitante solo puede crear tickets en servicios para los que tenga permiso. Si tiene acceso a varios servicios, selecciona entre ellos; el comportamiento cuando solo tiene uno queda por concretar.
2. **Clasificacion y valoracion por la consultora.** El cliente indica una clasificacion inicial: **incidencia**, **peticion** o **No estoy seguro** (esta ultima no es un tercer tipo). La consultora confirma o corrige la clasificacion, aclara la necesidad con el cliente, define el alcance y estima las horas. La seleccion inicial del cliente no determina por si sola la responsabilidad ni el coste.
3. **Aprobacion interna, cuando corresponda.** Si estima el desarrollador, su responsable revisa y debe aprobar la estimacion. Puede dialogar con el desarrollador, aceptar la propuesta o cambiar las horas y reescribir el alcance antes de aprobar la version final. Si estima el responsable, puede aprobarla. El responsable de responsable puede participar si se decide que la aprobacion pase por el. La ruta y configuracion concreta siguen pendientes.
4. **Aprobacion del cliente.** La consultora presenta el paquete de clasificacion acordada, alcance y horas estimadas. Como modelo provisional, el responsable del cliente seria el aprobador habitual; el responsable del responsable podria intervenir si la aprobacion se deriva a ese nivel. El peticionario tambien puede aprobar si tiene permiso explicito. La persona que aprueba debe estar autorizada. No se contempla aprobacion parcial en este flujo inicial. No se ha definido un importe monetario ni una tarifa.
5. **Desarrollo.** Tras la aprobacion del cliente, la consultora desarrolla el trabajo acordado y actualiza el ticket.
6. **Validacion.** El cliente valida el resultado: puede hacerlo el peticionario si tiene permiso; de lo contrario, el responsable o el responsable del responsable segun corresponda. Si encuentra errores, el ticket vuelve a desarrollo y luego a validacion. Si durante la validacion solicita un cambio de alcance u horas, el flujo para decidir entre reclasificar o crear otro ticket queda pendiente.

### Hipotesis de operacion y delegacion

- Se explora que el PM/responsable gestione una cola de tickets de sus clientes o servicios y decida quien debe valorar cada ticket. Puede delegar la valoracion en un desarrollador, que devuelve su propuesta de alcance y horas para la revision y aprobacion interna del responsable.
- **Asignado a valoracion** y **asignado a ejecucion** son responsabilidades distintas; pueden recaer en la misma persona. El responsable puede cambiar la asignacion segun el caso.
- Los criterios para cambiar la asignacion de ejecucion no seran universales: dependeran de lo que acuerden cliente y consultora o de una decision interna de la consultora, segun corresponda. No se define una regla automatica para estos cambios.
- Definir reglas de enrutamiento por tipo de ticket, cliente o servicio, o asignar un desarrollador como contacto habitual de un cliente, son posibilidades futuras por explorar. No se acuerda ahora un motor de reglas ni su automatizacion.

### Clasificacion y desacuerdos

- **Incidencia:** algo desarrollado y pagado que no funciona como se acordo. Si se confirma que es responsabilidad de la consultora, su correccion no deberia tener coste para el cliente.
- **Peticion:** algo nuevo o un cambio sobre algo existente; se estima y puede tener coste.
- Si cliente y consultora discrepan sobre si algo es incidencia o peticion, no se reclasifica ni se asigna un coste automaticamente. Se conserva la clasificacion inicial del cliente y la valoracion de la consultora, y se dialoga mediante comentarios en el mismo ticket, que permanece **En valoracion**. Al llegar a un acuerdo, se registra y continua la valoracion. No se pretende normalizar todos los conflictos mediante una tabla de reglas.
- Si el cliente rechaza el paquete de alcance y horas, el ticket queda en estado **Rechazado** y se registra un comentario con el motivo. El flujo posterior se definira mas adelante.

### Seguimiento temporal

Se propone registrar fecha y hora de entrada y salida de cada etapa del ticket. Si vuelve a una etapa (por ejemplo, de validacion a desarrollo), se conserva un nuevo intervalo en vez de sobrescribir el anterior. Esto permitiria calcular la duracion por etapa, del ciclo completo y por grupos, si se definen.

El calculo con tiempo natural o calendarios laborales de consultora/cliente queda por definir. La duracion transcurrida no equivale al esfuerzo trabajado: el registro explicito de horas reales por persona se considera posterior.

### Idea futura fuera del alcance inicial

Se ha planteado explorar en el futuro un servicio comercial o de atencion abierto para solicitar presupuestos o propuestas de servicios fuera del alcance contratado. Esto requeriria estudiar como descubrir y contratar otros servicios de la consultora; es una idea, no parte del flujo inicial ni una decision aprobada.

### Preguntas abiertas del flujo

- Como se configura en detalle la aprobacion interna, cuando participa el responsable de responsable y que ocurre si una estimacion derivada a ese nivel no se aprueba.
- Como se asignan los permisos de aprobacion del cliente y cuando se deriva la aprobacion al responsable de responsable.
- Como se asignan las autorizaciones de servicio, los permisos de validacion y aprobacion, y el acceso de lectura/escritura a cada espacio de comunicacion.
- Que proceso sigue un ticket despues de quedar **Rechazado**.
- Como se resuelven desacuerdos si el dialogo no alcanza un acuerdo.
- Como tramitar cambios de alcance u horas solicitados durante la validacion: reclasificacion, ticket nuevo u otra alternativa.
- Que campos del formulario de creacion son obligatorios y como se comporta la seleccion del servicio cuando el solicitante solo tiene acceso a uno.
- Que calendarios laborales se usarian para calcular duraciones.

### Recorte propuesto de la primera fase (provisional)

Recorte B: desde la creacion del ticket hasta la aprobacion o rechazo del cliente.

- **Incluye:** creacion del ticket (formulario), cola y asignacion de valoracion por el PM, clasificacion y aclaracion, estimacion de alcance y horas, aprobacion interna segun jerarquia, aprobacion o rechazo del cliente (con motivo obligatorio), conversacion compartida y notas internas, visibilidad por rol y servicio, y registro de tiempos por etapa.
- **Excluye (iteraciones siguientes):** desarrollo, validacion, flujo tras rechazo, cambios de alcance, gobierno de asignaciones, calendarios laborales, esfuerzo real, servicio comercial.
- **Hipotesis que pone a prueba:** el cliente acepta aprobar alcance y horas como un unico paquete, y la valoracion con aprobacion interna cabe en el proceso real de la consultora.
- **Criterios de exito:** por definir (pendiente de validacion con la realidad).

El diseno conceptual de las pantallas para este recorte se documenta en [pantallas del recorte B](pantallas-recorte-b.md). Es una propuesta de discovery, no una especificacion de producto validada.

### Flujos por definir mas adelante (no prioritarios)

- **Gobierno del ticket y de la asignacion:** como se asigna la ejecucion, como se comunica o registra una reasignacion y quien decide en cada caso (acuerdo entre cliente y consultora o decision interna). Se definira como flujo propio si hace falta; no bloquea el ciclo inicial.
- **Resto de preguntas abiertas del ciclo** (estados y transiciones formales, rechazo, cambios de alcance en validacion, campos del formulario, calendarios laborales): se resuelven por iteracion, segun prioridad, en fases siguientes.
- **Validacion con la realidad** (contraste con tickets reales, comprador, criterios de exito): pendiente para fases siguientes; el modelo actual sigue siendo hipotesis.
- **Enfoque de trabajo:** incremental. Se disena y prueba una primera porcion (recorte fino) y se amplia con nuevos flujos segun prioridad; no se define todo de golpe.

## 15. Organizacion de la documentacion

- Este `spec.md` es el documento central de discovery: conserva el contexto del proyecto, observaciones, hipotesis, vocabulario de negocio, decisiones aprobadas, preguntas abiertas y enlaces a los flujos detallados. Su contenido no se considera automaticamente un conjunto de requisitos aprobados.
- Cada flujo de negocio relevante puede tener un documento propio con su descripcion y diagrama. El documento se enlaza desde este spec, que mantiene el resumen y el contexto transversal sin duplicar todo el detalle.
- La recomendacion de arquitectura aprobada para iniciar el MVP local se documenta en [proceso de decision del stack](decision-stack-inicial.md); no autoriza despliegue ni uso de datos reales.
- La implementacion local aprobada y sus limites se describen en el [plan del MVP local](plan-implementacion-mvp-local.md); la aprobacion no cubre frontend, identidad productiva ni alojamiento.
- No hace falta crear un archivo por cada idea o caso menor. Cuando haya suficientes flujos para justificarlo, se pueden organizar en una estructura de carpetas y distinguir con claridad los documentos de discovery de las especificaciones de producto validadas.
- Mantener una fuente de verdad por tema y marcar el estado de madurez de cada definicion para no convertir hipotesis en decisiones por accidente.

