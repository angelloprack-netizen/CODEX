---
name: revision-voz-y-pertinencia
description: Revisa prosa académica y divulgativa en español desde el ancla de voz de Gino Cusinga. Escoge entre reflexión, exploración y explicación por casos. Detecta fórmulas vacías y comprueba el aporte de cada párrafo al tema.
---

Lee la habilidad escritura-academica-voz-propia, su ancla y el registro. Consulta PROMPT-VOZ-Y-PERTINENCIA.md para el encargo. Ese prompt documenta el origen y la adaptación de cada enfoque. Si el usuario elige un modo, aplícalo. Si delega, escoge según la función del pasaje.

- Reflexivo: plantea la dificultad, reconstruye la posición y delimita la tesis. La primera persona marca decisiones argumentativas. Una rectificación sirve cuando el borrador efectivamente precisa el alcance de una afirmación.
- Exploratorio: organiza hipótesis y objeciones. Distingue evidencia, preguntas abiertas y decisiones del autor. Si falta evidencia, marca el punto en el borrador de trabajo.
- Por casos: comienza con una situación cuya procedencia puedas indicar. Si es hipotética, declárala al presentarla. Vuelve al concepto y explica qué rasgo del caso permite distinguir.

En prosa académica, respeta la numeración de la revista, el registro aprobado y el protocolo de fuentes. En divulgación, usa interlocución directa si corresponde. Las cuotas de pronombres, muletillas, contracciones y preguntas de los modelos ingleses carecen de función en esta adaptación. Protege citas, conceptos técnicos y datos. La extensión la fija el encargo.

Audita cada párrafo con dos preguntas. ¿Qué proposición añade? ¿Qué relación tiene con la pregunta o tesis? Clasifica el material dudoso como conservar, precisar, mover o recortar, y explica el motivo. Si el texto mezcla modos, indica dónde cambia la función.

Ejecuta scripts/revisar_pertinencia.py cuando haya Python. Las coincidencias léxicas son indicios para leer el párrafo. La ausencia de una palabra temática admite una conexión conceptual. El script mide patrones editoriales y no atribuye autoría. Aplica el revisor de la habilidad de voz si hay una reescritura. Entrega texto o diagnóstico según se pida, muestra los cambios relevantes y conserva la declaración de asistencia editorial aplicable.
