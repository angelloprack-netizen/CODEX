#!/usr/bin/env python3
"""Revisor de estilo según las reglas del autor.

Uso:
    python3 revisar_estilo.py archivo.txt|.md|.docx
    cat texto.txt | python3 revisar_estilo.py

Marca patrones prohibidos y la monotonía en la longitud de las oraciones.
Es una ayuda para revisar: cada alerta la decide el autor.
"""
import re
import statistics
import sys


def leer(ruta):
    if ruta is None:
        return sys.stdin.read()
    if ruta.lower().endswith(".docx"):
        from docx import Document
        return "\n".join(p.text for p in Document(ruta).paragraphs)
    with open(ruta, encoding="utf-8") as f:
        return f.read()


METADISCURSO = [
    r"cabe (señalar|destacar|mencionar|resaltar)",
    r"es (importante|necesario|preciso) (señalar|destacar|mencionar|resaltar|subrayar)",
    r"en (este|el presente) (apartado|artículo|trabajo|acápite|capítulo),? (se )?(verá|veremos|analiza|presenta|aborda)",
    r"a continuación,? (se )?(presenta|expone|describe|veremos)",
    r"como se mencionó anteriormente",
]
INFLADOS = r"\b(fundamental(es)?|crucial(es)?|clave|significativ[oa]s?|fascinante(s)?|indudablemente|sin lugar a dudas)\b"


def oraciones(parrafo):
    # Protege las abreviaturas y los paréntesis de cita antes de cortar.
    t = re.sub(r"\b(et al|pp?|núm|vol|cap|ed|eds|op|cit)\.", lambda m: m.group(0).replace(".", "§"), parrafo)
    partes = re.split(r"(?<=[.!?…])\s+(?=[¿¡«\"“A-ZÁÉÍÓÚÑ0-9(])", t)
    return [p.replace("§", ".").strip() for p in partes if p.strip()]


def sin_parentesis(s):
    return re.sub(r"\([^)]*\)", "", s)


def revisar(texto):
    alertas = []
    parrafos = [p.strip() for p in re.split(r"\n\s*\n|\n", texto) if p.strip()]
    todas = []
    for i, par in enumerate(parrafos, 1):
        if par.startswith("#") or len(par.split()) < 6:
            continue
        ors = oraciones(par)
        for j, o in enumerate(ors, 1):
            loc = f"P{i}.O{j}"
            limpio = sin_parentesis(o)
            low = limpio.lower()
            if re.search(r"\bno\b[^.;]{0,120}?\bsino\b", low):
                alertas.append((loc, "«no… sino»", o))
            if re.search(r"\bno (solo|sólo|solamente|únicamente)\b", low):
                alertas.append((loc, "«no solo…»", o))
            if re.search(r"\bpor (ello|eso)\b", low):
                alertas.append((loc, "«Por ello/Por eso»", o))
            if ":" in limpio:
                tras = limpio.rsplit(":", 1)[1]
                if 0 < len(tras.split()) <= 12 and not re.search(r"https?$", limpio.split(":")[0]):
                    alertas.append((loc, "posible remate con dos puntos", o))
            if "—" in o or " – " in o:
                alertas.append((loc, "guion largo", o))
            for pat in METADISCURSO:
                if re.search(pat, low):
                    alertas.append((loc, "metadiscurso", o))
                    break
            m = re.search(INFLADOS, low)
            if m:
                alertas.append((loc, f"adjetivo inflado «{m.group(0)}» (¿hay dato?)", o))
            if re.search(r"(?:\b[\wáéíóúñ]+(?: [\wáéíóúñ]+){0,3}), (?:[\wáéíóúñ]+(?: [\wáéíóúñ]+){0,3}),? (?:y|e|o|u) [\wáéíóúñ]+", low):
                alertas.append((loc, "posible enumeración de tres (revisar)", o))
            if re.match(r"^(se (observa|evidencia|aprecia|constata|puede))", low):
                alertas.append((loc, "sujeto impersonal (¿quién es el actor?)", o))
            if re.search(r"\b\w+ndo\b", low) and re.search(r",\s*\w+ndo (luego|después|posteriormente)", low):
                alertas.append((loc, "gerundio de posterioridad", o))
            if o.endswith("?") and j < len(ors) and ors[j].endswith("?"):
                alertas.append((loc, "preguntas retóricas seguidas", o))
            n = len(limpio.split())
            if n > 45:
                alertas.append((loc, f"oración muy larga ({n} palabras)", o))
            todas.append((loc, n))
        # Monotonía: tres oraciones seguidas con longitudes dentro de ±4 palabras.
        lens = [len(sin_parentesis(o).split()) for o in ors]
        for k in range(len(lens) - 2):
            trio = lens[k:k + 3]
            if max(trio) - min(trio) <= 4:
                alertas.append((f"P{i}.O{k+1}-O{k+3}", f"longitudes parecidas {trio}", ""))
                break
        # Cierre aforístico: última oración breve y sentenciosa.
        if len(ors) >= 3:
            ult = sin_parentesis(ors[-1])
            if len(ult.split()) <= 10 and not re.search(r"\(\w", ors[-1]):
                alertas.append((f"P{i}.cierre", "cierre breve: ¿aforístico?", ors[-1]))
    return alertas, todas


def main():
    ruta = sys.argv[1] if len(sys.argv) > 1 else None
    texto = leer(ruta)
    alertas, todas = revisar(texto)
    print("REVISIÓN DE ESTILO")
    print("=" * 60)
    if todas:
        ns = [n for _, n in todas]
        print(f"Oraciones: {len(ns)} · media {statistics.mean(ns):.1f} palabras · "
              f"mín {min(ns)} · máx {max(ns)} · desviación {statistics.pstdev(ns):.1f}")
        if statistics.pstdev(ns) < 5 and len(ns) > 4:
            print("Aviso: la longitud de las oraciones varía poco.")
    print(f"Alertas: {len(alertas)}\n")
    for loc, tipo, o in alertas:
        print(f"[{loc}] {tipo}")
        if o:
            print(f"    → {o[:200]}")
    print("\nCada alerta es una señal para revisar, no un error seguro.")


if __name__ == "__main__":
    main()