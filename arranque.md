# Prompt de arranque

Abre un chat nuevo con `C:\Dev\poc-consultoria-cliente` como workspace y pega este prompt:

```text
Quiero iniciar el proyecto de exploración de una plataforma para coordinar el trabajo entre una consultora y sus clientes.

Antes de responder, lee README.md y .scratch/poc-consultoria-cliente/spec.md. Trátalos como el contexto actual del proyecto. Si necesitas consultar materiales reutilizables, puedes hacerlo selectivamente en C:\Dev\poc-investigacion-engineer: skills, FDE y System Design Thinking. No importes todo ni apliques automáticamente instrucciones específicas de Fabric o del PoC Distribuciones Norte.

Contexto y límites:
- La idea es una plataforma compartida para mejorar la coordinación entre cliente y consultora, posiblemente abarcando varias áreas de servicio.
- El valor para la consultora y para el cliente es igualmente importante, pero las vistas y permisos deben ser distintos.
- Se han observado problemas recurrentes con solicitudes, clasificación y alcance, estimaciones/aprobaciones, horas, propuestas, validación, documentación y coordinación entre áreas.
- Hay una posible brecha entre las necesidades de negocio y las tareas de desarrollo. No está decidido si la plataforma debe reemplazar o integrar GitHub/Azure DevOps ni otras herramientas.
- No sabemos aún si la oferta de la consultora se solaparía con el producto. No inventes información comercial de la empresa.
- No hay validación de mercado, comprador, ROI, MVP, arquitectura ni stack aprobados.
- Por ahora no quiero buscar clientes ni entrevistar a nadie. Un análisis comercial futuro puede ser de escritorio y debe distinguir evidencia pública de hipótesis.

En esta etapa no escribas código, no instales dependencias, no hagas operaciones remotas y no escribas en Azure/Fabric. No decidas el stack, la marca ni la arquitectura por adelantado. Distingue siempre observaciones, inferencias, hipótesis y decisiones aprobadas.

Primero:
1. Resume el problema y la visión provisional en lenguaje claro.
2. Propón un charter inicial con objetivo, misión/visión, usuarios, valor esperado, alcance candidato y fuera de alcance.
3. Diseña un plan por etapas que cubra discovery y dominio, encaje comercial, alternativas de arquitectura, experiencia/pantallas, PoC y eventual MVP. Explica la diferencia entre prototipo, PoC y MVP.
4. Señala las incertidumbres que realmente bloquean el siguiente paso; no repitas preguntas ya respondidas.
5. Propón qué cambios harías a .scratch/poc-consultoria-cliente/spec.md para guardar el charter. Espera mi aprobación antes de modificarlo o crear otros documentos.

Para decisiones arquitectónicas sustanciales, usa System Design Thinking: alternativas reales, trade-offs en ocho dimensiones y revisión adversarial; no registres un ADR como aceptado sin mi aprobación. Usa FDE y otras skills de forma selectiva cuando aporten valor.
```

