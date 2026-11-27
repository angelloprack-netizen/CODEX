# De la tesis al artículo (reducción por palabras)

Usa este procedimiento cuando el autor pida convertir su tesis, o un texto largo, en un artículo con un límite de palabras ("baja mi tesis a 7000 palabras", "convierte mi tesis en artículo").

La mayor parte del trabajo es **recortar el texto del autor**, no reescribirlo. Así se conserva su voz y las decisiones quedan en sus manos.

## Alcance en ChatGPT y Codex

Activa esta guía cuando el autor solicite una conversión. Si adjunta la tesis como muestra de voz, usa el ancla y describe los rasgos comprobables. Las fases de reducción empiezan cuando pida convertir el texto.

Para un artículo teórico, ajusta el presupuesto al problema, la reconstrucción conceptual y la discusión de objeciones. La tabla de secciones empíricas sirve para investigaciones de ese tipo. Si el entorno no admite archivos Word, entrega la versión completa en el chat y representa las marcas con tachado, 🟨 y 🟦.

## Datos que necesitas antes de empezar

Si faltan, pregúntalos en un solo mensaje:

1. **Límite de palabras** y qué incluye: resumen, referencias, tablas, notas, anexos. Si el autor no lo sabe, revisa las normas de la revista; si no puedes verificarlas, márcalo como pendiente.
2. **Revista objetivo**, o "por definir".
3. **Foco del artículo:** una oración escrita por el autor sobre lo que el artículo debe demostrar. No la redactes tú; puedes ofrecer dos versiones para que elija, pero la decisión es suya.

## Reglas

1. **El original no se toca.** Trabaja en una copia llamada `Articulo_desde_tesis_v1.docx`, y en las siguientes rondas sube el número (v2, v3).
2. **Orden de prioridad para reducir:**
   a. Eliminar lo que no sirve al foco.
   b. Condensar con las propias oraciones del autor: unir dos oraciones, quitar redundancias, quitar ejemplos repetidos.
   c. Reescribir solo cuando lo anterior no alcance, con la voz del autor y aplicando las prohibiciones de estilo de SKILL.md.
3. **Marcas en la copia:**
   - tachado rojo: lo que se elimina;
   - amarillo: lo reescrito;
   - celeste: lo que el autor debe completar o decidir.
4. **Datos intocables:** no inventes ni modifiques datos, citas de participantes, páginas ni referencias. Una cita textual se conserva completa o se elimina completa.
5. **Coherencia de citas:**
   - cada cita del texto conserva su referencia, y cada referencia sigue citada en el texto;
   - informa qué referencias salen de la lista.
6. **Conteo:** cuenta las palabras con un script, nunca a ojo. Ejemplo con python-docx: suma `len(p.text.split())` por párrafo, separando por sección según los títulos, y aplica las exclusiones que fije la revista.

## Fases (detente al final de cada una para que el autor apruebe)

### Fase 1. Diagnóstico (sin tocar el texto)

- Tabla de palabras actuales por sección y subsección.
- Lo que es propio de una tesis y sobra en un artículo:
  - agradecimientos y dedicatorias;
  - antecedentes extensos;
  - contexto institucional detallado;
  - repeticiones entre capítulos;
  - citas largas de la teoría;
  - descripción paso a paso de los instrumentos.
- El aporte más original de la tesis, que el artículo debe salvar.

### Fase 2. Presupuesto y plan de corte

**Presupuesto por sección.** Esta es una referencia orientativa para un artículo cualitativo de unas 6800 palabras; ajústala a la revista y a la tesis:

| Sección | Palabras |
|---|---|
| Introducción | 700-900 |
| Marco teórico | 1200-1500 |
| Metodología | 800-1000 |
| Resultados | 2200-2600 |
| Discusión | 1200-1500 |
| Conclusiones | 350-500 |

**Plan de corte.** Para cada sección, una tabla con estas columnas: "Fragmento (primeras palabras)", "Acción" (eliminar / condensar / reescribir / mantener), "Palabras ahorradas" y "Motivo".

**Resultados que quedan fuera.** Una tesis no se resume en un artículo: se elige. Propón quedarte con una o dos categorías fuertes de resultados en vez de resumirlas todas. Señala las que podrían alimentar un segundo artículo.

### Fase 3. Aplicación en la copia

- Aplica solo el plan aprobado, sección por sección.
- Después de cada sección:
  - palabras antes y después;
  - tabla de reescrituras con "Texto original" y "Propuesta" lado a lado.
- Ejecuta `scripts/revisar_estilo.py` sobre los fragmentos reescritos y corrige o justifica cada alerta.

### Fase 4. Control final

- Conteo total y por sección frente al presupuesto.
- Hilo argumental: la pregunta de la introducción se responde en los resultados y se retoma en las conclusiones.
- Ninguna cita sin referencia ni referencia sin cita.
- Las limitaciones del estudio y la declaración de uso de IA siguen en el texto.
- Auditoría de SKILL.md (V1-V4, prohibiciones, voz).
- Lista de decisiones pendientes para el autor.

## Errores que debes evitar

- Resumir cada capítulo en proporción. El artículo necesita un argumento, no una versión reducida de la tesis.
- Recortar la metodología hasta que el estudio no se pueda evaluar: participantes, criterios de selección, técnica, análisis y ética deben quedar.
- Borrar las citas de los participantes para ahorrar palabras. Son la evidencia de los resultados; mejor quedarse con menos categorías.
- Reescribir párrafos enteros que el autor podría recortar él mismo.
