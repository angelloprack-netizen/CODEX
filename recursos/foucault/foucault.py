"""Construye y consulta el catálogo local. Requiere Python 3."""
import argparse
import csv
import json
import sqlite3
import unicodedata
from contextlib import closing
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TABLES = {
    'glosario': ('id INTEGER PRIMARY KEY', 'tipo TEXT', 'titulo_en TEXT',
                 'termino_es TEXT', 'autor_entrada TEXT', 'pagina_inicio INTEGER',
                 'pagina_fin INTEGER', 'definicion_es TEXT', 'nivel TEXT'),
    'bibliografia': ('sigla TEXT PRIMARY KEY', 'referencia_indice TEXT'),
    'complemento': ('termino TEXT PRIMARY KEY', 'definicion_es TEXT',
                    'orientacion_bibliografica TEXT'),
    'aplicaciones': ('termino TEXT PRIMARY KEY', 'formulacion_es TEXT',
                     'referencia TEXT'),
}

def normalizar(value):
    decomposed = unicodedata.normalize('NFKD', str(value or ''))
    return ''.join(c for c in decomposed if not unicodedata.combining(c)).casefold()

def crear(db):
    for name, fields in TABLES.items():
        columns = [field.split()[0] for field in fields]
        with (ROOT / f'{name}.csv').open(encoding='utf-8', newline='') as handle:
            reader = csv.DictReader(handle)
            if reader.fieldnames != columns:
                raise ValueError(f'Columnas inesperadas en {name}.csv')
            rows = [tuple(row[column] for column in columns) for row in reader]
        db.execute(f'CREATE TABLE IF NOT EXISTS {name} ({", ".join(fields)})')
        db.execute(f'DELETE FROM {name}')
        placeholders = ', '.join('?' for _ in columns)
        db.executemany(f'INSERT INTO {name} VALUES ({placeholders})', rows)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--db', type=Path, default=ROOT / 'foucault.sqlite3')
    commands = parser.add_subparsers(dest='command', required=True)
    commands.add_parser('crear', help='Importa los CSV a SQLite')
    search = commands.add_parser('buscar', help='Busca sin distinguir tildes')
    search.add_argument('consulta')
    search.add_argument('--tabla', choices=TABLES)
    listing = commands.add_parser('listar', help='Muestra una tabla como JSON')
    listing.add_argument('tabla', choices=TABLES)
    args = parser.parse_args()

    if args.command != 'crear' and not args.db.is_file():
        parser.error('Base ausente. Ejecuta crear.')
    with closing(sqlite3.connect(args.db)) as db:
        db.row_factory = sqlite3.Row
        if args.command == 'crear':
            with db:
                db.execute('BEGIN')
                crear(db)
            print('Base actualizada:', args.db)
            return
        selected = (args.tabla,) if args.tabla else TABLES
        result = {}
        for name in selected:
            rows = [dict(row) for row in db.execute(f'SELECT * FROM {name} ORDER BY rowid')]
            if args.command == 'buscar':
                query = normalizar(args.consulta)
                rows = [row for row in rows
                        if any(query in normalizar(value) for value in row.values())]
            result[name] = rows
        print(json.dumps(result, ensure_ascii=False, indent=2))

if __name__ == '__main__':
    main()
