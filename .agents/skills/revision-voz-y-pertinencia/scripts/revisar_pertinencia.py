#!/usr/bin/env python3
"""Señala patrones editoriales y referencias temáticas para revisión manual."""
import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path

PATTERNS = {
    "muletilla": r"\b(?:a decir verdad|la cosa es que|siendo honestos|digamos que)\b",
    "énfasis sin justificación visible": r"\b(?:de vital importancia|sin lugar a dudas|marca un antes y un después)\b",
    "atribución por precisar": r"\b(?:los expertos coinciden|diversos estudios demuestran|se sabe que)\b",
    "fórmula contrastiva": r"\bno\b[^.!?\n]{0,100}\bsino\b",
    "metadiscurso": r"\b(?:cabe destacar|es importante señalar|a continuación se presenta)\b",
}
QUOTES = re.compile(r'«[^»]*»|“[^”]*”|"[^"\n]*"|‘[^’]*’')

def normalize(text):
    return "".join(char for char in unicodedata.normalize("NFKD", text.casefold())
                   if not unicodedata.combining(char))

def read_text(path):
    if not path:
        return sys.stdin.read()
    if path.suffix.lower() == ".docx":
        try:
            from docx import Document
        except ImportError as exc:
            raise ValueError("Para Word, instala python-docx o exporta a TXT.") from exc
        return "\n\n".join(p.text for p in Document(path).paragraphs)
    return path.read_text(encoding="utf-8")

def inspect(text, terms):
    terms = [term.strip() for term in terms if term.strip()]
    term_patterns = {term: re.compile(r"(?<!\w)" + re.escape(normalize(term)) + r"(?!\w)")
                     for term in terms}
    paragraphs = re.split(r"\n\s*\n", text.strip())
    report = []
    for number, block in enumerate(paragraphs, 1):
        lines = [line for line in block.splitlines()
                 if not line.lstrip().startswith(("#", ">"))]
        prose = " ".join(lines).strip()
        if not prose:
            continue
        prose = QUOTES.sub(" ", prose)
        alerts = [{"tipo": label, "fragmento": match.group()}
                  for label, pattern in PATTERNS.items()
                  for match in re.finditer(pattern, prose, re.IGNORECASE)]
        if prose.count("?") > 1:
            alerts.append({"tipo": "revisar función de las preguntas"})
        normalized = normalize(prose)
        matches = [term for term, pattern in term_patterns.items() if pattern.search(normalized)]
        if terms and not matches and len(prose.split()) >= 12:
            alerts.append({"tipo": "verificar conexión temática por lectura"})
        report.append({"parrafo": number, "terminos_encontrados": matches, "alertas": alerts})
    return report

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archivo", nargs="?", type=Path, help="TXT, Markdown o DOCX. Sin ruta, lee stdin.")
    parser.add_argument("--tema", action="append", default=[], help="Término o frase temática. Repetible.")
    args = parser.parse_args()
    try:
        report = inspect(read_text(args.archivo), args.tema)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps(report, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
