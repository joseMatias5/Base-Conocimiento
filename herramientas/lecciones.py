"""Funciones comunes de `verificar-lecciones.py` e `integrar-lecciones.py` (solo biblioteca estándar).

Modelo (ver el encabezado de `01-fundamentos/LECCIONES-APRENDIDAS.md`):
- Cada PC escribe sus lecciones nuevas SOLO en su archivo de pendientes (`lecciones-pendientes/windows.md` o
  `linux.md`) con un número provisorio que no se reutiliza nunca (`L-W1`, `L-W2`… / `L-L1`…). Así las dos PC nunca
  editan las mismas líneas y git no tiene nada que fusionar.
- Al subir, `integrar-lecciones.py` les da el número definitivo, las pasa a `LECCIONES-APRENDIDAS.md`, agrega sus
  temas al índice, corrige las citas y anota el cambio en `RENUMERACIONES.md`.
"""
from __future__ import annotations

import re
import sys
import unicodedata
from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
FUND = RAIZ / "01-fundamentos"
LECCIONES = FUND / "LECCIONES-APRENDIDAS.md"
RENUMERACIONES = FUND / "RENUMERACIONES.md"
PENDIENTES = FUND / "lecciones-pendientes"
EQUIPOS = {"W": "windows", "L": "linux"}
NOMBRE_EQUIPO = {"W": "Windows", "L": "Linux"}
# Carpetas con numeración propia o generadas: no se revisan sus citas.
OMITIR = ("node_modules", "bin", "obj", ".git", "05-referencia-proyecto-san-andres", "07-grafos", "graphify-out")

TEMAS = {
    "dinero": "Dinero y cálculos",
    "concurrencia": "Concurrencia y transacciones",
    "seguridad": "Seguridad",
    "datos": "Datos, esquema, respaldos y despliegue",
    "postgresql": "PostgreSQL",
    "sqlite": "SQLite",
    "dotnet": "C# / .NET",
    "pruebas": "Pruebas (unitarias, integración, flakiness)",
    "frontend": "Frontend, e2e y HTTP",
    "diseno": "Diseño visual y accesibilidad",
    "ci": "CI, pipeline y dependencias",
    "proceso": "Proceso, edición de archivos y equipo",
}
FILA_ENTORNOS = "Entornos y sistemas operativos (ver `10-entornos/`)"
GRUPOS_ENTORNOS = {"windows": "Windows", "linux": "Linux", "arduino": "Arduino / USB-serie"}
CLAVES_VALIDAS = sorted([*TEMAS, *GRUPOS_ENTORNOS])

RE_DEFINITIVA = re.compile(r"\bL-(\d{3})\b")
RE_PROVISORIA = re.compile(r"\bL-([WL])(\d+)\b")
RE_FIN_DE_BLOQUE = re.compile(r"(?m)^(### |## |---\s*$)")


def equipo_actual() -> str:
    return "W" if sys.platform.startswith("win") else "L"


def archivo_pendientes(equipo: str, carpeta: Path = PENDIENTES) -> Path:
    return carpeta / f"{EQUIPOS[equipo]}.md"


def clave(id_leccion: str) -> tuple[int, str, int]:
    """Orden: definitivas por número; después provisorias (W antes que L)."""
    m = RE_DEFINITIVA.fullmatch(id_leccion)
    if m:
        return (0, "", int(m.group(1)))
    m = RE_PROVISORIA.fullmatch(id_leccion)
    if m:
        return (1, m.group(1).replace("W", "0"), int(m.group(2)))
    return (2, id_leccion, 0)


def normalizar_tema(t: str) -> str:
    t = unicodedata.normalize("NFKD", t.strip().lower())
    return "".join(c for c in t if not unicodedata.combining(c))


# ---------------------------------------------------------------- lecciones definitivas

def numeros_definitivos(texto: str) -> list[int]:
    return [int(n) for n in re.findall(r"(?m)^### L-(\d{3})\b", texto)]


def rango_de_leccion(texto: str, id_leccion: str) -> tuple[int, int] | None:
    """(inicio, fin) del bloque `### L-xxx` hasta el próximo encabezado, sección o `---`."""
    m = re.search(rf"(?m)^### {re.escape(id_leccion)}\b.*$", texto)
    if not m:
        return None
    sig = RE_FIN_DE_BLOQUE.search(texto, m.end())
    return m.start(), (sig.start() if sig else len(texto))


def agregar_a_leccion(texto: str, id_leccion: str, agregado: str) -> str:
    """Agrega viñetas al final de una lección existente (para «Se repitió»)."""
    rango = rango_de_leccion(texto, id_leccion)
    if rango is None:
        raise ValueError(f"No existe la lección {id_leccion}")
    ini, fin = rango
    cuerpo = texto[ini:fin].rstrip()
    return texto[:ini] + cuerpo + "\n" + agregado.strip("\n") + "\n\n" + texto[fin:].lstrip("\n")


# ---------------------------------------------------------------- índice por tema

@dataclass
class Indice:
    inicio: int = 0
    fin: int = 0
    filas: dict[str, set[str]] = field(default_factory=lambda: {k: set() for k in TEMAS})
    entornos: dict[str, set[str]] = field(default_factory=lambda: {k: set() for k in GRUPOS_ENTORNOS})
    problemas: list[str] = field(default_factory=list)

    def agregar(self, tema: str, id_leccion: str) -> bool:
        t = normalizar_tema(tema)
        if t in self.filas:
            self.filas[t].add(id_leccion)
        elif t in self.entornos:
            self.entornos[t].add(id_leccion)
        else:
            return False
        return True

    def ids(self) -> set[str]:
        return set().union(*self.filas.values(), *self.entornos.values())


def leer_indice(texto: str) -> Indice:
    ind = Indice()
    m = re.search(r"(?m)^\| Tema \| Lecciones \|\s*$", texto)
    if not m:
        ind.problemas.append("no se encontró la tabla «| Tema | Lecciones |» del índice")
        return ind
    ind.inicio = m.start()
    pos, vistos = m.start(), set()
    nombre_a_clave = {v: k for k, v in TEMAS.items()}
    etiqueta_a_grupo = {v: k for k, v in GRUPOS_ENTORNOS.items()}
    for linea in texto[m.start():].splitlines(keepends=True):
        if not linea.startswith("|"):
            break
        pos += len(linea)
        celdas = [c.strip() for c in linea.strip().strip("|").split("|")]
        if len(celdas) < 2 or celdas[0] in ("Tema", "---") or set(celdas[0]) <= {"-"}:
            continue
        nombre, contenido = celdas[0], "|".join(celdas[1:])
        if nombre in vistos:
            ind.problemas.append(f"la fila «{nombre}» del índice está repetida")
        vistos.add(nombre)
        if nombre in nombre_a_clave:
            ind.filas[nombre_a_clave[nombre]].update(_ids_en(contenido))
        elif nombre == FILA_ENTORNOS:
            for parte in contenido.split(";"):
                g = re.fullmatch(r"\s*(.*?)\s*\(([^()]*)\)\s*", parte)
                if not g or g.group(2) not in etiqueta_a_grupo:
                    ind.problemas.append(f"grupo de entornos sin etiqueta conocida: «{parte.strip()}»")
                    continue
                ind.entornos[etiqueta_a_grupo[g.group(2)]].update(_ids_en(g.group(1)))
        else:
            ind.problemas.append(f"fila desconocida en el índice: «{nombre}»")
    ind.fin = pos
    return ind


def _ids_en(texto: str) -> set[str]:
    return {m.group(0) for m in re.finditer(r"\bL-(\d{3}|[WL]\d+)\b", texto)}


def _lista(ids: set[str]) -> str:
    return ", ".join(sorted(ids, key=clave))


def renderizar_indice(ind: Indice) -> str:
    lineas = ["| Tema | Lecciones |", "|---|---|"]
    lineas += [f"| {nombre} | {_lista(ind.filas[k])} |" for k, nombre in TEMAS.items()]
    grupos = [f"{_lista(ind.entornos[k])} ({etq})" for k, etq in GRUPOS_ENTORNOS.items() if ind.entornos[k]]
    lineas.append(f"| {FILA_ENTORNOS} | {'; '.join(grupos)} |")
    return "\n".join(lineas) + "\n"


def reemplazar_indice(texto: str, ind: Indice) -> str:
    return texto[:ind.inicio] + renderizar_indice(ind) + texto[ind.fin:]


# ---------------------------------------------------------------- pendientes

@dataclass
class Bloque:
    tipo: str            # "nueva" o "repeticion"
    id: str              # "L-W3" (nueva) o "L-054" (repetición)
    texto: str           # el bloque completo, desde «### »
    temas: list[str] = field(default_factory=list)


def leer_pendientes(texto: str) -> tuple[str, list[Bloque], list[str]]:
    """Devuelve (preámbulo, bloques, problemas). Los bloques empiezan en «### »."""
    partes = re.split(r"(?m)^(?=### )", texto)
    preambulo, bloques, problemas = partes[0], [], []
    for parte in partes[1:]:
        encabezado = parte.splitlines()[0]
        cuerpo = parte.rstrip() + "\n"
        m_nueva = re.match(r"### (L-[WL]\d+) · \S", encabezado)
        m_rep = re.match(r"### Se repitió (L-\d{3})\s*$", encabezado)
        if m_nueva:
            t = re.search(r"(?m)^- Temas:\s*(.+)$", parte)
            temas = [normalizar_tema(x) for x in t.group(1).split(",")] if t else []
            bloques.append(Bloque("nueva", m_nueva.group(1), cuerpo, temas))
        elif m_rep:
            bloques.append(Bloque("repeticion", m_rep.group(1), cuerpo))
        else:
            problemas.append(f"encabezado no reconocido en pendientes: «{encabezado}» "
                             "(se espera «### L-W1 · título» o «### Se repitió L-054»)")
    return preambulo, bloques, problemas


def cuerpo_de_repeticion(bloque: Bloque) -> str:
    """Las viñetas debajo de «### Se repitió L-xxx»."""
    return "\n".join(bloque.texto.splitlines()[1:]).strip("\n")


def leer_renumeraciones(texto: str) -> dict[str, str]:
    """provisorio → definitivo, de las filas de RENUMERACIONES.md."""
    return {m.group(1): m.group(2)
            for m in re.finditer(r"(?m)^\|[^|\n]*\|[^|\n]*\|\s*(L-[WL]\d+)\s*\|\s*(L-\d{3})\s*\|", texto)}


def siguiente_provisorio(equipo: str, texto_pendientes: str, texto_renumeraciones: str) -> str:
    usados = [int(n) for n in re.findall(rf"\bL-{equipo}(\d+)\b", texto_pendientes + "\n" + texto_renumeraciones)]
    return f"L-{equipo}{max(usados, default=0) + 1}"


def reemplazar_ids(texto: str, mapa: dict[str, str]) -> str:
    return RE_PROVISORIA.sub(lambda m: mapa.get(m.group(0), m.group(0)), texto)


def archivos_md(raiz: Path) -> list[Path]:
    return [p for p in raiz.rglob("*.md") if not any(x in OMITIR for x in p.relative_to(raiz).parts)]


# ---------------------------------------------------------------- verificación

@dataclass
class Estado:
    definitivas: list[int]
    pendientes: dict[str, list[Bloque]]
    siguiente: dict[str, str]
    problemas: list[str]


def verificar(raiz: Path = RAIZ) -> Estado:
    fund = raiz / "01-fundamentos"
    lecc_path, renum_path, pend_dir = fund / LECCIONES.name, fund / RENUMERACIONES.name, fund / PENDIENTES.name
    texto = lecc_path.read_text(encoding="utf-8")
    renum = renum_path.read_text(encoding="utf-8") if renum_path.exists() else ""
    mapa_hist = leer_renumeraciones(renum)
    problemas: list[str] = []

    numeros = numeros_definitivos(texto)
    for n in sorted({n for n in numeros if numeros.count(n) > 1}):
        problemas.append(f"L-{n:03d} aparece {numeros.count(n)} veces como encabezado")
    existentes = {f"L-{n:03d}" for n in numeros}

    pendientes: dict[str, list[Bloque]] = {}
    siguiente: dict[str, str] = {}
    provisorias: set[str] = set()
    for eq in EQUIPOS:
        ruta = archivo_pendientes(eq, pend_dir)
        tp = ruta.read_text(encoding="utf-8") if ruta.exists() else ""
        _, bloques, probs = leer_pendientes(tp)
        problemas += [f"{ruta.name}: {p}" for p in probs]
        pendientes[eq] = bloques
        siguiente[eq] = siguiente_provisorio(eq, tp, renum)
        for b in bloques:
            if b.tipo == "repeticion":
                if b.id not in existentes:
                    problemas.append(f"{ruta.name}: «Se repitió {b.id}», pero esa lección no existe")
                continue
            if not b.id.startswith(f"L-{eq}"):
                problemas.append(f"{ruta.name}: {b.id} no corresponde a esta PC (usar L-{eq}…)")
            if b.id in provisorias or b.id in mapa_hist:
                problemas.append(f"{ruta.name}: {b.id} ya se usó (los provisorios no se reutilizan)")
            provisorias.add(b.id)
            if not b.temas:
                problemas.append(f"{ruta.name}: {b.id} no tiene «- Temas:» (claves: {', '.join(CLAVES_VALIDAS)})")
            for t in b.temas:
                if t not in CLAVES_VALIDAS:
                    problemas.append(f"{ruta.name}: {b.id} tiene el tema desconocido «{t}»")
            if "**Regla:**" not in b.texto:
                problemas.append(f"{ruta.name}: {b.id} no tiene «**Regla:**»")

    ind = leer_indice(texto)
    problemas += ind.problemas
    for i in sorted(ind.ids() - existentes, key=clave):
        problemas.append(f"el índice cita {i}, que no es una lección definitiva")

    for md in archivos_md(raiz):
        if md in (lecc_path, renum_path):
            continue
        rel = md.relative_to(raiz).as_posix()
        contenido = md.read_text(encoding="utf-8", errors="ignore")
        for m in RE_DEFINITIVA.finditer(contenido):
            if m.group(0) not in existentes:
                problemas.append(f"{rel} cita {m.group(0)}, que no existe")
        for m in RE_PROVISORIA.finditer(contenido):
            i = m.group(0)
            if i in mapa_hist:
                problemas.append(f"{rel} cita {i}, que ya se integró como {mapa_hist[i]}")
            elif i not in provisorias and not md.is_relative_to(pend_dir):
                problemas.append(f"{rel} cita {i}, que no está en ningún archivo de pendientes")
    for m in RE_DEFINITIVA.finditer(texto):
        if m.group(0) not in existentes:
            problemas.append(f"{lecc_path.name} cita {m.group(0)}, que no existe")

    return Estado(sorted(set(numeros)), pendientes, siguiente, list(dict.fromkeys(problemas)))
