"""Pruebas de instalar-agentes.py. Ejecutar: python3 -I herramientas/test_instalar_agentes.py"""
import contextlib
import importlib.util
import io
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

sys.dont_write_bytecode = True
_spec = importlib.util.spec_from_file_location("ia", Path(__file__).with_name("instalar-agentes.py"))
assert _spec is not None and _spec.loader is not None
ia = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ia)

PLANTILLA = """---
name: ejemplo
---
1. Lee `{BC}/06-pruebas/01-TESTING-guia-tdd.md` y `{BC}/`.
2. El agente a evaluar: `{AGENTES}/<nombre>.md`.
3. Lección en `{BC}/01-fundamentos/{PENDIENTES}` con número `{PROV}`; verificar con `{PY} -I {BC}/herramientas/verificar-lecciones.py`.
"""


class Prueba(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.raiz = self.tmp / "Base Conocimiento"          # con espacio, como puede pasar en una PC
        (self.raiz / "herramientas" / "agentes").mkdir(parents=True)
        (self.raiz / "herramientas" / "agentes" / "ejemplo.md").write_text(PLANTILLA, encoding="utf-8")
        self.destino = self.tmp / "home" / ".claude" / "agents"

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def correr(self, *args):
        salida = io.StringIO()
        with contextlib.redirect_stdout(salida):
            codigo = ia.main([*args, "--raiz", str(self.raiz), "--destino", str(self.destino)])
        return codigo, salida.getvalue()

    def test_ida_y_vuelta_en_las_dos_pc(self):
        for eq in ("W", "L"):
            val = ia.valores(self.raiz, self.destino, eq)
            render = ia.renderizar(PLANTILLA, val)
            self.assertNotIn("{", render.replace("{BC}", "x").split("---", 2)[2].replace("<nombre>", ""))
            self.assertEqual(ia.importar_texto(render, val, self.raiz, self.destino), PLANTILLA, eq)

    def test_render_por_equipo(self):
        w = ia.renderizar(PLANTILLA, ia.valores(self.raiz, self.destino, "W"))
        l_ = ia.renderizar(PLANTILLA, ia.valores(self.raiz, self.destino, "L"))
        self.assertIn("lecciones-pendientes/windows.md", w)
        self.assertIn("`L-W<n>`", w)
        self.assertIn("`python -I ", w)
        self.assertIn("lecciones-pendientes/linux.md", l_)
        self.assertIn("`python3 -I ", l_)
        self.assertIn(f"`{self.raiz.as_posix()}/06-pruebas/01-TESTING-guia-tdd.md`", w)

    def test_importar_convierte_barras_invertidas(self):
        val = ia.valores(self.raiz, self.destino, "W")
        editado = f"Lee `{self.raiz}\\03-base-de-datos\\` y `06-pruebas\\02-x.md`.\n".replace("/", "\\")
        editado = editado.replace(str(self.raiz).replace("/", "\\"), str(self.raiz))
        self.assertEqual(ia.importar_texto(editado, val, self.raiz, self.destino),
                         "Lee `{BC}/03-base-de-datos/` y `06-pruebas/02-x.md`.\n")

    def test_instalar_diferencias_y_solo_instalados(self):
        self.assertEqual(self.correr("--diferencias")[0], 1)          # falta instalar
        codigo, salida = self.correr()
        self.assertEqual(codigo, 0)
        self.assertIn("Instalado: ejemplo.md", salida)
        self.assertEqual(self.correr("--diferencias")[0], 0)
        instalado = self.destino / "ejemplo.md"
        instalado.write_text(instalado.read_text(encoding="utf-8") + "cambio local\n", encoding="utf-8")
        codigo, salida = self.correr("--diferencias")
        self.assertEqual(codigo, 1)
        self.assertIn("Distinto del de la base: ejemplo.md", salida)
        (self.destino / "propio.md").write_text("x", encoding="utf-8")
        self.assertIn("Solo instalado en esta PC (no está en la base): propio.md", self.correr("--diferencias")[1])

    def test_importar_trae_el_cambio_local_con_marcadores(self):
        self.correr()
        instalado = self.destino / "ejemplo.md"
        instalado.write_text(instalado.read_text(encoding="utf-8") + "4. Nuevo paso.\n", encoding="utf-8")
        self.assertEqual(self.correr("--importar", "ejemplo")[0], 0)
        plantilla = (self.raiz / "herramientas" / "agentes" / "ejemplo.md").read_text(encoding="utf-8")
        self.assertEqual(plantilla, PLANTILLA + "4. Nuevo paso.\n")


if __name__ == "__main__":
    unittest.main()
