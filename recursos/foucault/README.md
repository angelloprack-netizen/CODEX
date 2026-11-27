# Glosario de Michel Foucault

Guía de consulta a partir del índice de Leonard Lawlor y John Nale (eds.), The Cambridge Foucault Lexicon, Cambridge University Press, 2014. Los rangos son orientativos y se infieren del inicio de la entrada siguiente. Las definiciones son notas analíticas originales en español. El nivel V2 del glosario califica únicamente los metadatos cotejados con el índice. Las definiciones y formulaciones complementarias requieren cotejo con el capítulo o el texto primario antes de atribuirlas a una fuente. Las referencias de bibliografía reproducen metadatos del listado de abreviaturas y pueden conservar erratas de OCR de la edición consultada.

El catálogo incluye 117 entradas del índice, un vocabulario complementario y formulaciones para trabajar el artículo sobre normatividad situada. La bibliografía registra ediciones y textos del repertorio del Lexicon. Constituye una base ampliable, con cobertura acotada a esa selección bibliográfica.

## Uso
- `python3 foucault.py crear` construye la base desde los CSV incluidos.
- `python3 foucault.py buscar "dominación"` consulta las tablas.
- `python3 foucault.py buscar "parresia" --tabla glosario` acota la búsqueda.
- `python3 foucault.py listar bibliografia` devuelve los registros bibliográficos.
- Edita los CSV para ampliar el catálogo y ejecuta `crear` para volver a importarlos.

El script usa la biblioteca estándar de Python. Los CSV pueden abrirse en una hoja de cálculo. SQLite y los CSV se entregan con los mismos datos.
