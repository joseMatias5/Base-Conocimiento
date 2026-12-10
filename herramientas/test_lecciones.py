"""Pruebas de la numeración de lecciones (pendientes por PC + integración).

Ejecutar: python3 -I -m unittest herramientas/test_lecciones.py
Las de `PruebaDosPCs` crean un remoto git y dos clones en una carpeta temporal y simulan a Windows y Linux
escribiendo lecciones a la vez.
"""
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.dont_write_bytecode = True  # sin __pycache__: la integración exige el árbol limpio
sys.path.insert(0, str(AQUI))
import lecciones as lc  # noqa: E402  # pyright: ignore[reportMissingImports]

LECC = """# Lecciones

## Índice por tema

| Tema | Lecciones |
|---|---|
| Dinero y cálculos | L-001 |
| Concurrencia y transacciones |  |
| Seguridad | L-002 |
| Datos, esquema, respaldos y despliegue |  |
| PostgreSQL |  |
| SQLite |  |
| C# / .NET |  |
| Pruebas (unitarias, integración, flakiness) | L-002 |
| Frontend, e2e y HTTP |  |
| Diseño visual y accesibilidad |  |
| CI, pipeline y dependencias |  |
| Proceso, edición de archivos y equipo |  |
| Entornos y sistemas operativos (ver `10-entornos/`) | L-001 (Windows); L-002 (Linux) |

---

### L-001 · Uno
- **Regla:** a.
- Origen: x.

### L-002 · Dos
- **Regla:** b.
- Origen: y.
"""

CABECERA_PEND = "# Pendientes\n\nDebajo de esta línea, los bloques pendientes.\n\n"


def leccion(id_, titulo, temas, origen="Proyecto, 2026-12-09."):
    # El mismo «Origen» en las dos PC es justo el caso que rompía la fusión por unión de git.
    return f"### {id_} · {titulo}\n- **Error:** e.\n- **Regla:** r.\n- Temas: {temas}\n- Origen: {origen}\n\n"


def armar_base(raiz: Path) -> None:
    (raiz / "01-fundamentos" / "lecciones-pendientes").mkdir(parents=True)
    (raiz / "herramientas").mkdir()
    for f in ("lecciones.py", "integrar-lecciones.py", "verificar-lecciones.py", "escanear-unicode-invisible.py"):
        shutil.copy(AQUI / f, raiz / "herramientas" / f)
    (raiz / "01-fundamentos" / "LECCIONES-APRENDIDAS.md").write_text(LECC, encoding="utf-8")
    for eq in ("windows", "linux"):
        (raiz / "01-fundamentos" / "lecciones-pendientes" / f"{eq}.md").write_text(CABECERA_PEND, encoding="utf-8")
    (raiz / "CHANGELOG.md").write_text("# Changelog\n", encoding="utf-8")
    (raiz / ".gitattributes").write_text("CHANGELOG.md merge=union\n01-fundamentos/RENUMERACIONES.md merge=union\n")


def agregar(ruta: Path, texto: str) -> None:
    with open(ruta, "a", encoding="utf-8") as f:
        f.write(texto)


class PruebaFunciones(unittest.TestCase):
    def test_indice_ida_y_vuelta_identico(self):
        ind = lc.leer_indice(LECC)
        self.assertEqual(ind.problemas, [])
        self.assertEqual(LECC[ind.inicio:ind.fin], lc.renderizar_indice(ind))

    def test_filas_repetidas_se_detectan_y_se_unen(self):
        texto = LECC.replace("| Seguridad | L-002 |", "| Seguridad | L-002 |\n| Seguridad | L-001 |")
        ind = lc.leer_indice(texto)
        self.assertIn("la fila «Seguridad» del índice está repetida", ind.problemas)
        self.assertEqual(ind.filas["seguridad"], {"L-001", "L-002"})

    def test_temas_con_acento_y_grupo_de_entornos(self):
        ind = lc.leer_indice(LECC)
        self.assertTrue(ind.agregar("Diseño", "L-003"))
        self.assertTrue(ind.agregar("linux", "L-003"))
        self.assertFalse(ind.agregar("cocina", "L-003"))
        fila = [x for x in lc.renderizar_indice(ind).splitlines() if x.startswith("| Entornos")][0]
        self.assertIn("L-002, L-003 (Linux)", fila)

    def test_siguiente_provisorio_no_reutiliza_los_ya_integrados(self):
        renum = "| 2026-12-09 | Windows | L-W1 | L-173 | x |\n| 2026-12-09 | Windows | L-W2 | L-174 | y |\n"
        self.assertEqual(lc.siguiente_provisorio("W", CABECERA_PEND, renum), "L-W3")
        self.assertEqual(lc.siguiente_provisorio("L", CABECERA_PEND, renum), "L-L1")

    def test_reemplazo_respeta_limites_de_palabra(self):
        self.assertEqual(lc.reemplazar_ids("L-W1 y L-W12", {"L-W1": "L-173"}), "L-173 y L-W12")

    def test_agregar_a_leccion_no_pisa_la_siguiente(self):
        nuevo = lc.agregar_a_leccion(LECC, "L-001", "- **Se repitió (P, hoy):** otra vez.")
        self.assertIn("- Origen: x.\n- **Se repitió (P, hoy):** otra vez.\n\n### L-002", nuevo)


class PruebaIntegrarSinGit(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        armar_base(self.tmp)
        self.pend_w = self.tmp / "01-fundamentos" / "lecciones-pendientes" / "windows.md"
        self.lecc = self.tmp / "01-fundamentos" / "LECCIONES-APRENDIDAS.md"

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def integrar(self):
        return subprocess.run([sys.executable, "-I", str(self.tmp / "herramientas" / "integrar-lecciones.py"),
                               "--sin-git", "--equipo", "W", "--raiz", str(self.tmp)],
                              capture_output=True, text=True, encoding="utf-8")

    def test_integra_numera_indexa_y_vacia(self):
        agregar(self.pend_w, leccion("L-W1", "Primera", "seguridad, windows")
                + leccion("L-W2", "Segunda", "pruebas") + "### Se repitió L-001\n- **Se repitió (P, hoy):** x.\n")
        agregar(self.tmp / "CHANGELOG.md", "- L-W1 y L-W2 nuevas.\n")
        r = self.integrar()
        self.assertEqual(r.returncode, 0, r.stderr)
        texto = self.lecc.read_text(encoding="utf-8")
        self.assertIn("### L-003 · Primera", texto)
        self.assertIn("### L-004 · Segunda", texto)
        self.assertIn("| Seguridad | L-002, L-003 |", texto)
        self.assertIn("L-001, L-003 (Windows)", texto)
        self.assertIn("- Origen: x.\n- **Se repitió (P, hoy):** x.", texto)
        self.assertIn("- L-003 y L-004 nuevas.", (self.tmp / "CHANGELOG.md").read_text(encoding="utf-8"))
        self.assertNotIn("### ", self.pend_w.read_text(encoding="utf-8"))
        renum = (self.tmp / "01-fundamentos" / "RENUMERACIONES.md").read_text(encoding="utf-8")
        self.assertIn("| Windows | L-W1 | L-003 | Primera |", renum)
        # El siguiente provisorio no vuelve a ser L-W1 aunque el archivo de pendientes quedó vacío.
        self.assertEqual(lc.siguiente_provisorio("W", self.pend_w.read_text(encoding="utf-8"), renum), "L-W3")

    def test_no_integra_si_falta_temas(self):
        agregar(self.pend_w, "### L-W1 · Sin temas\n- **Regla:** r.\n")
        r = self.integrar()
        self.assertEqual(r.returncode, 1)
        self.assertIn("no tiene «- Temas:»", r.stderr)
        self.assertIn("### L-W1", self.pend_w.read_text(encoding="utf-8"))  # no tocó nada

    def test_verificador_marca_cita_a_provisorio_ya_integrado(self):
        agregar(self.pend_w, leccion("L-W1", "Primera", "seguridad"))
        self.assertEqual(self.integrar().returncode, 0)
        (self.tmp / "otra.md").write_text("ver L-W1\n", encoding="utf-8")
        probs = lc.verificar(self.tmp).problemas
        self.assertIn("otra.md cita L-W1, que ya se integró como L-003", probs)


@unittest.skipUnless(shutil.which("git"), "requiere git")
class PruebaDosPCs(unittest.TestCase):
    """Windows y Linux escriben lecciones a la vez, con un «Origen» idéntico, e integran una después de la otra."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.git(self.tmp, "init", "-q", "--bare", "-b", "main", "remoto.git")
        semilla = self.tmp / "semilla"
        semilla.mkdir()
        armar_base(semilla)
        self.git(semilla, "init", "-q", "-b", "main")
        self.config(semilla)
        self.git(semilla, "add", "-A")
        self.git(semilla, "commit", "-q", "-m", "base")
        self.git(semilla, "push", "-q", str(self.tmp / "remoto.git"), "main")
        for pc in ("win", "lin"):
            self.git(self.tmp, "clone", "-q", "remoto.git", pc)
            self.config(self.tmp / pc)

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    @staticmethod
    def git(donde, *args):
        return subprocess.run(["git", "-C", str(donde), *args], check=True, capture_output=True, text=True)

    def config(self, donde):
        self.git(donde, "config", "user.email", "prueba@ejemplo.invalid")
        self.git(donde, "config", "user.name", "prueba")
        self.git(donde, "config", "core.autocrlf", "false")

    def escribir_y_commitear(self, pc, eq, bloque, changelog):
        raiz = self.tmp / pc
        agregar(raiz / "01-fundamentos" / "lecciones-pendientes" / f"{eq}.md", bloque)
        texto = (raiz / "CHANGELOG.md").read_text(encoding="utf-8")
        (raiz / "CHANGELOG.md").write_text(texto.replace("# Changelog\n", f"# Changelog\n\n{changelog}\n"),
                                           encoding="utf-8")
        self.git(raiz, "add", "-A")
        self.git(raiz, "commit", "-q", "-m", f"lección en {pc}")

    def integrar_y_subir(self, pc, eq):
        return subprocess.run([sys.executable, "-I", str(self.tmp / pc / "herramientas" / "integrar-lecciones.py"),
                               "--push", "--equipo", eq, "--raiz", str(self.tmp / pc)],
                              capture_output=True, text=True, encoding="utf-8")

    def test_las_dos_pc_conservan_sus_lecciones_sin_conflicto(self):
        self.escribir_y_commitear("win", "windows", leccion("L-W1", "De Windows", "seguridad"), "## W: L-W1")
        self.escribir_y_commitear("lin", "linux", leccion("L-L1", "De Linux", "seguridad"), "## L: L-L1")

        r1 = self.integrar_y_subir("win", "W")
        self.assertEqual(r1.returncode, 0, r1.stdout + r1.stderr)
        r2 = self.integrar_y_subir("lin", "L")
        self.assertEqual(r2.returncode, 0, r2.stdout + r2.stderr)

        self.git(self.tmp / "win", "pull", "-q", "--rebase")
        for pc in ("win", "lin"):
            raiz = self.tmp / pc
            texto = (raiz / "01-fundamentos" / "LECCIONES-APRENDIDAS.md").read_text(encoding="utf-8")
            self.assertIn("### L-003 · De Windows", texto)
            self.assertIn("### L-004 · De Linux", texto)
            self.assertEqual(texto.count("- Origen: Proyecto, 2026-12-09."), 2, "se perdió un «Origen»")
            self.assertIn("| Seguridad | L-002, L-003, L-004 |", texto)
            log = (raiz / "CHANGELOG.md").read_text(encoding="utf-8")
            self.assertIn("## W: L-003", log)
            self.assertIn("## L: L-004", log)
            self.assertEqual(lc.verificar(raiz).problemas, [])

    def test_si_la_otra_pc_sube_en_el_medio_renumera(self):
        """Linux integró pero no subió; Windows sube primero; Linux reintenta con el número siguiente."""
        self.escribir_y_commitear("win", "windows", leccion("L-W1", "De Windows", "pruebas"), "## W")
        self.escribir_y_commitear("lin", "linux", leccion("L-L1", "De Linux", "pruebas"), "## L")
        r = subprocess.run([sys.executable, "-I", str(self.tmp / "lin" / "herramientas" / "integrar-lecciones.py"),
                            "--equipo", "L", "--raiz", str(self.tmp / "lin")],
                           capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("L-L1 → L-003", r.stdout)  # sin push: se adjudicó L-003 localmente

        self.assertEqual(self.integrar_y_subir("win", "W").returncode, 0)  # Windows se queda con L-003
        r2 = self.integrar_y_subir("lin", "L")
        self.assertEqual(r2.returncode, 0, r2.stdout + r2.stderr)
        self.assertIn("Rehago la integración local que no se subió", r2.stdout)
        self.assertIn("L-L1 → L-004", r2.stdout)
        texto = (self.tmp / "lin" / "01-fundamentos" / "LECCIONES-APRENDIDAS.md").read_text(encoding="utf-8")
        self.assertIn("### L-003 · De Windows", texto)
        self.assertIn("### L-004 · De Linux", texto)
        self.assertEqual(lc.verificar(self.tmp / "lin").problemas, [])


if __name__ == "__main__":
    unittest.main()
