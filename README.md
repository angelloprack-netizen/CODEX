# Escritura académica con voz propia

**Codex:** la habilidad vive en .agents/skills/escritura-academica-voz-propia. Desde este repositorio, pide «Usa escritura-academica-voz-propia para revisar este manuscrito».

**ChatGPT:** adjunta SKILL.md y sus referencias a un proyecto o conversación. Para el artículo de filosofía, pega PROMPT-PRAXIS.md como encargo. Si puedes ejecutar Python, adjunta también el revisor. Para leer Word, el script usa python-docx. El modo texto y Markdown funciona con la biblioteca estándar.

El registro incluye las reglas aprobadas hasta la versión 1.2. Los ejemplos educativos de la guía sintáctica ilustran la forma de la frase y no constituyen datos de investigación.

## Agente coordinador

En Codex, desde un proyecto que contenga este repositorio, di «Usa agente-escritura-academica para revisar este texto». También puedes decir «Usa solo glosario-foucault para explicar contraconducta» o «Usa todos los skills para revisar mi artículo para Praxis Filosófica».

En ChatGPT, descarga el repositorio, descomprime el ZIP y adjunta las habilidades y referencias pertinentes a un proyecto. Pega el contenido de .agents/skills/agente-escritura-academica/SKILL.md en las instrucciones del proyecto para activar la coordinación por encargo. Los CSV del glosario sirven para consultar sin ejecutar el script.

La carpeta recursos/foucault incluye la base SQLite, los CSV y el script. El paquete usa el índice del Lexicon como referencia bibliográfica y contiene definiciones originales de trabajo.

## Revisión de voz y pertinencia

Pide «Usa revision-voz-y-pertinencia en modo reflexivo» o deja que el coordinador elija el modo. En ChatGPT, pega el prompt de PROMPT-VOZ-Y-PERTINENCIA.md con tu borrador y el ancla de voz.

El script revisa TXT y Markdown con Python 3, y Word si está instalado python-docx. Devuelve indicios editoriales en JSON y admite varios términos temáticos.

```bash
python3 .agents/skills/revision-voz-y-pertinencia/scripts/revisar_pertinencia.py borrador.md --tema dominación --tema contraconducta
```
