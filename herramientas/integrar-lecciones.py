"""Integra las lecciones pendientes de ESTA PC: les da número definitivo y las pasa a LECCIONES-APRENDIDAS.md.

Uso (desde cualquier carpeta; la base tiene que estar sin cambios sin commitear):
    python3 -I herramientas/integrar-lecciones.py            trae el remoto, integra y hace commit (sin push)
    python3 -I herramientas/integrar-lecciones.py --push     ídem y sube; si otra PC subió antes, deshace su
                                                             integración, vuelve a traer y renumera (hasta 3 veces)
    ... --proyecto RUTA      corrige también las citas provisorias en los .md de ese proyecto (repetible; se aplica
                             recién cuando la integración quedó firme)
    ... --sin-git            no ejecuta git (pruebas)

Qué hace, en orden: `git pull --rebase` → verifica → por cada bloque de `lecciones-pendientes/<equipo>.md`:
una lección nueva (`### L-W<n> · título`) recibe el siguiente número libre y va al final de LECCIONES con sus temas
en el índice; una repetición (`### Se repitió L-nnn`) se agrega dentro de esa lección → corrige las citas
provisorias en toda la base → anota en RENUMERACIONES.md → vacía el archivo de pendientes → verifica → commit.
Antes de subir corre `escanear-unicode-invisible.py` (regla de procedencia).
"""
from __future__ import annotations

import argparse
import datetime as dt
import io
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True  # sin __pycache__: la integración exige el árbol limpio
sys.path.insert(0, str(Path(__file__).resolve().parent))  # -I no agrega la carpeta del script
import lecciones as lc  # noqa: E402  # pyright: ignore[reportMissingImports]

PREFIJO_COMMIT = "Integrar lecciones de "
CABECERA_RENUM = """# Renumeraciones de lecciones

Cada fila: un número provisorio (`L-W<n>` de Windows, `L-L<n>` de Linux) y el definitivo que recibió al integrarse.
La escribe solo `herramientas/integrar-lecciones.py`; sirve para corregir citas viejas en los proyectos
(`--proyecto RUTA`). Los provisorios no se reutilizan.

| Fecha | Equipo | Provisorio | Definitivo | Título |
|---|---|---|---|---|
"""


class ErrorIntegracion(Exception):
    pass


def git(raiz: Path, *args: str, check: bool = True) -> subprocess.CompletedProcess:
    r = subprocess.run(["git", "-C", str(raiz), *args], capture_output=True, text=True, encoding="utf-8")
    if check and r.returncode != 0:
        raise ErrorIntegracion(f"git {' '.join(args)} falló:\n{r.stdout}{r.stderr}".rstrip())
    return r


def integrar(raiz: Path, equipo: str, hoy: str) -> dict[str, str]:
    """Integra en el árbol de trabajo (sin git). Devuelve provisorio → definitivo."""
    fund = raiz / "01-fundamentos"
    lecc_p, renum_p = fund / lc.LECCIONES.name, fund / lc.RENUMERACIONES.name
    pend_p = lc.archivo_pendientes(equipo, fund / lc.PENDIENTES.name)

    previo = lc.verificar(raiz)
    if previo.problemas:
        raise ErrorIntegracion("La base tiene problemas; corregirlos antes de integrar:\n - "
                               + "\n - ".join(previo.problemas))
    if not pend_p.exists():
        return {}
    preambulo, bloques, _ = lc.leer_pendientes(pend_p.read_text(encoding="utf-8"))
    if not bloques:
        return {}

    texto = lecc_p.read_text(encoding="utf-8")
    siguiente = max(lc.numeros_definitivos(texto)) + 1
    mapa: dict[str, str] = {}
    titulos: dict[str, str] = {}
    for b in bloques:
        if b.tipo == "nueva":
            mapa[b.id] = f"L-{siguiente:03d}"
            titulos[b.id] = b.texto.splitlines()[0].split(" · ", 1)[1].strip()
            siguiente += 1

    ind = lc.leer_indice(texto)
    for b in bloques:
        if b.tipo == "repeticion":
            texto = lc.agregar_a_leccion(texto, b.id, lc.reemplazar_ids(lc.cuerpo_de_repeticion(b), mapa))
        else:
            texto = texto.rstrip("\n") + "\n\n" + lc.reemplazar_ids(b.texto, mapa).rstrip("\n") + "\n"
            for t in b.temas:
                ind.agregar(t, mapa[b.id])
    ind = _reubicar(lc.leer_indice(texto), ind)
    texto = lc.reemplazar_indice(texto, ind)
    lecc_p.write_text(texto, encoding="utf-8", newline="\n")

    # Citas provisorias en el resto de la base (CHANGELOG, guías...). Los pendientes se vacían abajo.
    for md in lc.archivos_md(raiz):
        if md in (lecc_p, renum_p, pend_p):
            continue
        viejo = md.read_text(encoding="utf-8")
        nuevo = lc.reemplazar_ids(viejo, mapa)
        if nuevo != viejo:
            md.write_text(nuevo, encoding="utf-8", newline="\n")

    renum = renum_p.read_text(encoding="utf-8") if renum_p.exists() else CABECERA_RENUM
    filas = "".join(f"| {hoy} | {lc.NOMBRE_EQUIPO[equipo]} | {p} | {d} | {titulos[p].replace('|', '/')} |\n"
                    for p, d in mapa.items())
    renum_p.write_text(renum.rstrip("\n") + "\n" + filas if filas else renum, encoding="utf-8", newline="\n")
    pend_p.write_text(preambulo.rstrip("\n") + "\n", encoding="utf-8", newline="\n")

    final = lc.verificar(raiz)
    if final.problemas:
        raise ErrorIntegracion("Después de integrar quedaron problemas (no se hizo commit):\n - "
                               + "\n - ".join(final.problemas))
    return mapa


def _reubicar(posiciones: lc.Indice, contenido: lc.Indice) -> lc.Indice:
    """El texto cambió de largo: conserva el contenido del índice con las posiciones recalculadas."""
    contenido.inicio, contenido.fin = posiciones.inicio, posiciones.fin
    return contenido


def deshacer_integraciones_sin_subir(raiz: Path) -> None:
    """Una integración que no llegó al remoto se rehace sobre lo nuevo: sus números pueden estar ya tomados.

    Solo se quitan commits de integración del tope que no están en el remoto; contienen únicamente lo que movió
    este script (se exige árbol limpio), y al quitarlos los bloques vuelven al archivo de pendientes.
    """
    git(raiz, "fetch", "-q")
    while True:
        asunto = git(raiz, "log", "-1", "--format=%s").stdout.strip()
        en_remoto = git(raiz, "merge-base", "--is-ancestor", "HEAD", "@{u}", check=False).returncode == 0
        if en_remoto or not asunto.startswith(PREFIJO_COMMIT):
            return
        print(f"Rehago la integración local que no se subió: «{asunto}»")
        git(raiz, "reset", "-q", "--hard", "HEAD~1")


def corregir_proyecto(ruta: Path, mapa: dict[str, str]) -> list[Path]:
    cambiados = []
    for md in lc.archivos_md(ruta):
        with open(md, encoding="utf-8", errors="ignore", newline="") as f:  # conserva CRLF/LF del proyecto
            viejo = f.read()
        nuevo = lc.reemplazar_ids(viejo, mapa)
        if nuevo != viejo:
            with open(md, "w", encoding="utf-8", newline="") as f:
                f.write(nuevo)
            cambiados.append(md)
    return cambiados


def mensaje_commit(equipo: str, mapa: dict[str, str], repeticiones: list[str]) -> str:
    partes = [f"{p} → {d}" for p, d in mapa.items()] + [f"{r} se repitió" for r in repeticiones]
    return f"{PREFIJO_COMMIT}{lc.NOMBRE_EQUIPO[equipo]}: " + ", ".join(partes)


def main() -> int:
    for flujo in (sys.stdout, sys.stderr):
        if isinstance(flujo, io.TextIOWrapper):
            flujo.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--equipo", choices=list(lc.EQUIPOS), default=lc.equipo_actual())
    ap.add_argument("--push", action="store_true")
    ap.add_argument("--sin-git", action="store_true")
    ap.add_argument("--proyecto", action="append", default=[], type=Path)
    ap.add_argument("--raiz", type=Path, default=lc.RAIZ, help=argparse.SUPPRESS)
    a = ap.parse_args()
    raiz, hoy = a.raiz.resolve(), dt.date.today().isoformat()
    pend_rel = f"01-fundamentos/{lc.PENDIENTES.name}/{lc.EQUIPOS[a.equipo]}.md"

    try:
        if a.sin_git:
            mapa = integrar(raiz, a.equipo, hoy)
        else:
            if git(raiz, "status", "--porcelain").stdout.strip():
                raise ErrorIntegracion("Hay cambios sin commitear en la base: commitearlos primero.")
            mapa = {}
            for intento in range(1, 4):
                deshacer_integraciones_sin_subir(raiz)
                git(raiz, "pull", "--rebase", "-q")
                pend = raiz / pend_rel
                reps = [b.id for b in lc.leer_pendientes(pend.read_text(encoding="utf-8"))[1]
                        if b.tipo == "repeticion"] if pend.exists() else []
                mapa = integrar(raiz, a.equipo, hoy)
                if mapa or reps:
                    git(raiz, "add", "-A")
                    git(raiz, "commit", "-q", "-m", mensaje_commit(a.equipo, mapa, reps))
                if not a.push:
                    break
                escaneo = subprocess.run([sys.executable, "-I", str(raiz / "herramientas" /
                                                                    "escanear-unicode-invisible.py"), str(raiz)],
                                         capture_output=True, text=True, encoding="utf-8")
                if escaneo.returncode != 0:
                    raise ErrorIntegracion("El escaneo de Unicode invisible encontró caracteres peligrosos; "
                                           "no se subió.\n" + escaneo.stdout[-2000:])
                if git(raiz, "push", "-q", check=False).returncode == 0:
                    break
                ultimo = git(raiz, "log", "-1", "--format=%s").stdout.strip()
                if not ultimo.startswith(PREFIJO_COMMIT):
                    raise ErrorIntegracion("El push fue rechazado y el último commit no es una integración: "
                                           "revisar a mano (git pull --rebase).")
                print(f"El remoto avanzó (intento {intento}): deshago la integración y vuelvo a numerar.")
                mapa = {}
            else:
                raise ErrorIntegracion("El push fue rechazado 3 veces; intentarlo de nuevo más tarde.")
    except ErrorIntegracion as e:
        print(e, file=sys.stderr)
        return 1

    if mapa:
        print("Integradas: " + ", ".join(f"{p} → {d}" for p, d in mapa.items()))
        historico = lc.leer_renumeraciones((raiz / "01-fundamentos" / lc.RENUMERACIONES.name)
                                           .read_text(encoding="utf-8"))
        if a.proyecto and not (a.push or a.sin_git):
            print("Las citas del proyecto se corrigen al subir (--push): hasta entonces el número puede cambiar.")
        else:
            for proyecto in a.proyecto:
                for md in corregir_proyecto(proyecto, historico):
                    print(f"  citas corregidas en {md}")
    else:
        print("No había lecciones nuevas de esta PC para integrar.")
    if not a.sin_git:
        print("Subido." if a.push else "Commit hecho; falta el push (decisión del usuario).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
