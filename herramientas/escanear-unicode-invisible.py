#!/usr/bin/env python3
"""Detecta (y opcionalmente quita) caracteres Unicode invisibles o de control en archivos de texto.

Sirve para dos cosas: higiene de procedencia (marcas invisibles en texto pegado o generado, ver
01-fundamentos/HIGIENE-DE-PROCEDENCIA.md) y seguridad (ataque «Trojan Source»: controles bidireccionales
que cambian lo que el revisor ve respecto de lo que se ejecuta).

Solo biblioteca estándar. Uso:
    python3 -I herramientas/escanear-unicode-invisible.py RUTA [RUTA ...]          # informa; salida 1 si hay hallazgos
    python3 -I herramientas/escanear-unicode-invisible.py --fix RUTA               # quita los PELIGROSOS en el lugar
    python3 -I herramientas/escanear-unicode-invisible.py --fix --strict RUTA      # quita también los AMBIGUOS

Categorías:
  PELIGROSO  ancho cero, controles bidi, caracteres «etiqueta» U+E0000.., separadores de línea/párrafo Unicode,
             BOM fuera del inicio, guion blando, relleno invisible. Casi nunca son legítimos en código ni en prosa.
  AMBIGUO    ZWJ/ZWNJ (emoji compuestos, persa, hindi), selectores de variación, espacios especiales (NBSP...).
             Se informan; solo se quitan con --strict (puede alterar emoji o idiomas no latinos).
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

PELIGROSO: dict[int, str] = {
    0x200B: "ZERO WIDTH SPACE",
    0x200E: "LEFT-TO-RIGHT MARK",
    0x200F: "RIGHT-TO-LEFT MARK",
    0x2028: "LINE SEPARATOR",
    0x2029: "PARAGRAPH SEPARATOR",
    0x2060: "WORD JOINER",
    0x2061: "FUNCTION APPLICATION",
    0x2062: "INVISIBLE TIMES",
    0x2063: "INVISIBLE SEPARATOR",
    0x2064: "INVISIBLE PLUS",
    0x00AD: "SOFT HYPHEN",
    0x034F: "COMBINING GRAPHEME JOINER",
    0x061C: "ARABIC LETTER MARK",
    0x115F: "HANGUL CHOSEONG FILLER",
    0x1160: "HANGUL JUNGSEONG FILLER",
    0x3164: "HANGUL FILLER",
    0xFFA0: "HALFWIDTH HANGUL FILLER",
    0x180E: "MONGOLIAN VOWEL SEPARATOR",
}
for _cp in range(0x202A, 0x202F):
    PELIGROSO[_cp] = "BIDI EMBEDDING/OVERRIDE"
for _cp in range(0x2066, 0x206A):
    PELIGROSO[_cp] = "BIDI ISOLATE"

AMBIGUO: dict[int, str] = {
    0x200C: "ZERO WIDTH NON-JOINER",
    0x200D: "ZERO WIDTH JOINER",
    0x00A0: "NO-BREAK SPACE",
    0x202F: "NARROW NO-BREAK SPACE",
    0x205F: "MEDIUM MATHEMATICAL SPACE",
    0x3000: "IDEOGRAPHIC SPACE",
}
for _cp in range(0x2000, 0x200B):
    AMBIGUO[_cp] = "SPACE ESPECIAL (en/em/thin...)"
for _cp in range(0xFE00, 0xFE10):
    AMBIGUO[_cp] = "VARIATION SELECTOR"
for _cp in range(0xE0100, 0xE01F0):
    AMBIGUO[_cp] = "VARIATION SELECTOR SUPPLEMENT"

TEXTO = {
    ".py", ".js", ".ts", ".tsx", ".jsx", ".mjs", ".cjs", ".json", ".md", ".txt", ".html", ".htm", ".css", ".scss",
    ".yml", ".yaml", ".toml", ".ini", ".cfg", ".sql", ".sh", ".ps1", ".cs", ".java", ".kt", ".go", ".rs", ".rb",
    ".php", ".vue", ".svelte", ".xml", ".csv", ".env", ".example", ".plantilla", ".mdc", ".prisma", ".graphql",
}
IGNORAR_DIRS = {".git", "node_modules", ".venv", "venv", "__pycache__", "dist", "build", ".next", "coverage"}


def clasificar(cp: int, pos: int) -> tuple[str, str] | None:
    if cp == 0xFEFF:
        return ("PELIGROSO", "BOM/ZERO WIDTH NO-BREAK SPACE fuera del inicio") if pos > 0 else None
    if 0xE0000 <= cp <= 0xE007F:
        return ("PELIGROSO", "TAG CHARACTER (texto oculto)")
    if cp in PELIGROSO:
        return ("PELIGROSO", PELIGROSO[cp])
    if cp in AMBIGUO:
        return ("AMBIGUO", AMBIGUO[cp])
    return None


def archivos(rutas: list[str]):
    for r in rutas:
        p = Path(r)
        if p.is_file():
            yield p
        elif p.is_dir():
            for f in sorted(p.rglob("*")):
                if f.is_file() and not (set(f.relative_to(p).parts) & IGNORAR_DIRS) and f.suffix.lower() in TEXTO:
                    yield f


def escanear(texto: str):
    linea, col = 1, 0
    for i, ch in enumerate(texto):
        col += 1
        c = clasificar(ord(ch), i)
        if c:
            yield linea, col, ord(ch), c[0], c[1]
        if ch == "\n":
            linea, col = 1 + linea, 0


def limpiar(texto: str, strict: bool) -> str:
    salida = []
    for i, ch in enumerate(texto):
        c = clasificar(ord(ch), i)
        if c and (c[0] == "PELIGROSO" or strict):
            continue
        salida.append(ch)
    return "".join(salida)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("rutas", nargs="+")
    ap.add_argument("--fix", action="store_true", help="quita los PELIGROSOS en el lugar (usar con git limpio)")
    ap.add_argument("--strict", action="store_true", help="con --fix, quita también los AMBIGUOS")
    a = ap.parse_args(argv)

    hallazgos_peligrosos = hallazgos_ambiguos = 0
    for f in archivos(a.rutas):
        try:
            texto = f.read_bytes().decode("utf-8")
        except (UnicodeDecodeError, OSError):
            continue  # binario o ilegible: no es texto, se omite
        hs = list(escanear(texto))
        if not hs:
            continue
        for linea, col, cp, cat, nombre in hs:
            print(f"{f}:{linea}:{col}: {cat} U+{cp:04X} {nombre}")
            if cat == "PELIGROSO":
                hallazgos_peligrosos += 1
            else:
                hallazgos_ambiguos += 1
        if a.fix:
            nuevo = limpiar(texto, a.strict)
            if nuevo != texto:
                f.write_bytes(nuevo.encode("utf-8"))
                print(f"{f}: corregido")
    print(f"Resumen: {hallazgos_peligrosos} peligrosos, {hallazgos_ambiguos} ambiguos.")
    if a.fix:
        return 0
    return 1 if hallazgos_peligrosos else 0


if __name__ == "__main__":
    sys.exit(main())
