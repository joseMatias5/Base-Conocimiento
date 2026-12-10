"""Instala los agentes de la base (`herramientas/agentes/*.md`) en `~/.claude/agents/` con las rutas de ESTA PC.

Los agentes viven en `~/.claude/agents/` de cada PC y git no los sincroniza: la fuente es esta carpeta de la base,
escrita con marcadores que se reemplazan al instalar:
    {BC}          carpeta de la base en esta PC (con «/»: D:/BaseConocimiento o /home/.../Base-Conocimiento)
    {AGENTES}     carpeta de agentes instalados (~/.claude/agents)
    {PY}          python (Windows) o python3 (Linux)
    {PENDIENTES}  lecciones-pendientes/windows.md o lecciones-pendientes/linux.md
    {PROV}        número provisorio de lección de esta PC: L-W<n> o L-L<n>

Uso:
    python3 -I herramientas/instalar-agentes.py                  instala o actualiza los que cambiaron
    python3 -I herramientas/instalar-agentes.py --diferencias    solo informa (código 1 si hay diferencias)
    python3 -I herramientas/instalar-agentes.py --importar NOMBRE [NOMBRE...]
        trae a la base un agente editado en esta PC (vuelve a poner los marcadores); después, commit.
Para cambiar un agente: editar la plantilla de la base e instalar (o editar el instalado e --importar).
"""
from __future__ import annotations

import argparse
import io
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
PLANTILLAS = RAIZ / "herramientas" / "agentes"
DESTINO = Path.home() / ".claude" / "agents"


def valores(raiz: Path, destino: Path, equipo: str) -> dict[str, str]:
    win = equipo == "W"
    return {
        "{BC}": raiz.as_posix(),
        "{AGENTES}": destino.as_posix(),
        "{PY}": "python" if win else "python3",
        "{PENDIENTES}": "lecciones-pendientes/" + ("windows.md" if win else "linux.md"),
        "{PROV}": "L-W<n>" if win else "L-L<n>",
    }


def renderizar(plantilla: str, val: dict[str, str]) -> str:
    for k, v in val.items():
        plantilla = plantilla.replace(k, v)
    return plantilla


def _a_marcador(texto: str, ruta: Path, marcador: str) -> str:
    """Reemplaza la ruta en sus formas «/» y «\\» (y lo que sigue, con «\\» pasado a «/») por el marcador."""
    for forma in {ruta.as_posix(), str(ruta)}:
        patron = re.compile(re.escape(forma) + r"((?:[\\/][^\s`'\"()<>,;\\/]+)*)([\\/]?)", re.IGNORECASE)
        texto = patron.sub(lambda m: marcador + (m.group(1) + ("/" if m.group(2) else "")).replace("\\", "/"),
                           texto)
    return texto


def importar_texto(instalado: str, val: dict[str, str], raiz: Path, destino: Path) -> str:
    t = _a_marcador(instalado, raiz, "{BC}")
    t = _a_marcador(t, destino, "{AGENTES}")
    # Rutas relativas de la base escritas con «\» dentro de `código`: 06-pruebas\02-....md → 06-pruebas/02-....md
    t = re.sub(r"`(\d\d-[^`\s]*\\[^`\s]*)`", lambda m: "`" + m.group(1).replace("\\", "/") + "`", t)
    t = t.replace(val["{PENDIENTES}"], "{PENDIENTES}").replace(val["{PROV}"], "{PROV}")
    t = re.sub(rf"`{re.escape(val['{PY}'])} -([IP]) ", r"`{PY} -\1 ", t)
    return t


def estado(raiz: Path, destino: Path, equipo: str) -> tuple[dict[str, str], list[str], list[str], list[str]]:
    """(renderizados por nombre, nuevos, cambiados, solo_instalados)."""
    val = valores(raiz, destino, equipo)
    render = {p.name: renderizar(p.read_text(encoding="utf-8"), val)
              for p in sorted((raiz / "herramientas" / "agentes").glob("*.md"))}
    nuevos, cambiados = [], []
    for nombre, texto in render.items():
        inst = destino / nombre
        if not inst.exists():
            nuevos.append(nombre)
        elif inst.read_text(encoding="utf-8") != texto:
            cambiados.append(nombre)
    solo = sorted(p.name for p in destino.glob("*.md") if p.name not in render) if destino.exists() else []
    return render, nuevos, cambiados, solo


def main(argv: list[str] | None = None) -> int:
    for flujo in (sys.stdout, sys.stderr):
        if isinstance(flujo, io.TextIOWrapper):
            flujo.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--diferencias", action="store_true")
    ap.add_argument("--importar", nargs="+", metavar="NOMBRE")
    ap.add_argument("--equipo", choices=["W", "L"], default="W" if sys.platform.startswith("win") else "L")
    ap.add_argument("--raiz", type=Path, default=RAIZ, help=argparse.SUPPRESS)
    ap.add_argument("--destino", type=Path, default=DESTINO, help=argparse.SUPPRESS)
    a = ap.parse_args(argv)
    raiz, destino = a.raiz.resolve(), a.destino

    if a.importar:
        val = valores(raiz, destino, a.equipo)
        for nombre in a.importar:
            nombre = nombre if nombre.endswith(".md") else nombre + ".md"
            origen = destino / nombre
            if not origen.exists():
                print(f"No está instalado: {origen}", file=sys.stderr)
                return 1
            plantilla = importar_texto(origen.read_text(encoding="utf-8"), val, raiz, destino)
            (raiz / "herramientas" / "agentes" / nombre).write_text(plantilla, encoding="utf-8", newline="\n")
            print(f"Importado a la base: herramientas/agentes/{nombre}")
        return 0

    render, nuevos, cambiados, solo = estado(raiz, destino, a.equipo)
    for n in solo:
        print(f"Solo instalado en esta PC (no está en la base): {n} → --importar {n[:-3]} si debe compartirse")
    if a.diferencias:
        for n in nuevos:
            print(f"Falta instalar: {n}")
        for n in cambiados:
            print(f"Distinto del de la base: {n}")
        if not (nuevos or cambiados):
            print(f"Los {len(render)} agentes instalados coinciden con la base.")
        return 1 if (nuevos or cambiados) else 0

    destino.mkdir(parents=True, exist_ok=True)
    for n in nuevos + cambiados:
        (destino / n).write_text(render[n], encoding="utf-8", newline="\n")
        print(("Instalado: " if n in nuevos else "Actualizado: ") + n)
    print(f"{len(render)} agentes en la base; {len(nuevos) + len(cambiados)} instalados o actualizados.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
