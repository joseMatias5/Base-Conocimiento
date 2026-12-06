"""Pruebas del escáner de Unicode invisible. Ejecutar: python3 -I -m unittest herramientas/test_escanear_unicode_invisible.py"""
import importlib.util
import tempfile
import unittest
from pathlib import Path

_spec = importlib.util.spec_from_file_location("esc", Path(__file__).with_name("escanear-unicode-invisible.py"))
esc = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(esc)

_MARCAS = {"{ZWSP}": chr(0x200B), "{RLO}": chr(0x202E), "{ZWJ}": chr(0x200D), "{NBSP}": chr(0xA0)}


def _u(texto):
    """Expande marcadores como {ZWSP} en caracteres reales (el archivo no contiene invisibles literales)."""
    for k, v in _MARCAS.items():
        texto = texto.replace(k, v)
    return texto


class Escaner(unittest.TestCase):
    def _archivo(self, d, nombre, contenido):
        p = Path(d) / nombre
        p.write_bytes(_u(contenido).encode("utf-8"))
        return p

    def test_texto_limpio_sale_0(self):
        with tempfile.TemporaryDirectory() as d:
            p = self._archivo(d, "a.py", "print('hola')\n# acentos: áéíóú ñ\n")
            self.assertEqual(esc.main([str(p)]), 0)

    def test_ancho_cero_se_detecta_con_posicion_y_sale_1(self):
        with tempfile.TemporaryDirectory() as d:
            p = self._archivo(d, "a.py", "x = 1\ny{ZWSP} = 2\n")
            hs = list(esc.escanear(p.read_text(encoding="utf-8")))
            self.assertEqual([(h[0], h[1], h[2]) for h in hs], [(2, 2, 0x200B)])
            self.assertEqual(esc.main([str(p)]), 1)

    def test_trojan_source_bidi_es_peligroso(self):
        with tempfile.TemporaryDirectory() as d:
            p = self._archivo(d, "a.js", "if (admin{RLO}) {}\n")
            self.assertEqual(esc.main([str(p)]), 1)

    def test_caracteres_etiqueta_son_peligrosos(self):
        self.assertEqual(esc.clasificar(0xE0041, 5)[0], "PELIGROSO")

    def test_bom_solo_se_permite_al_inicio(self):
        self.assertIsNone(esc.clasificar(0xFEFF, 0))
        self.assertEqual(esc.clasificar(0xFEFF, 10)[0], "PELIGROSO")

    def test_emoji_con_zwj_es_ambiguo_y_no_falla(self):
        with tempfile.TemporaryDirectory() as d:
            p = self._archivo(d, "a.md", "familia: \U0001F468{ZWJ}\U0001F469\n")
            self.assertEqual(esc.main([str(p)]), 0)

    def test_fix_quita_peligrosos_y_conserva_emoji(self):
        with tempfile.TemporaryDirectory() as d:
            p = self._archivo(d, "a.md", "a{ZWSP}b \U0001F468{ZWJ}\U0001F469\n")
            esc.main(["--fix", str(p)])
            self.assertEqual(p.read_text(encoding="utf-8"), _u("ab \U0001F468{ZWJ}\U0001F469\n"))
            self.assertEqual(esc.main([str(p)]), 0)

    def test_fix_strict_quita_tambien_ambiguos(self):
        with tempfile.TemporaryDirectory() as d:
            p = self._archivo(d, "a.md", "a{NBSP}b\n")
            esc.main(["--fix", "--strict", str(p)])
            self.assertEqual(p.read_text(encoding="utf-8"), "ab\n")

    def test_carpeta_ignora_node_modules_y_binarios(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "node_modules").mkdir()
            self._archivo(d, "node_modules/x.js", "a{ZWSP}")
            (Path(d) / "img.png").write_bytes(b"\x89PNG\xff\xfe")
            self.assertEqual(esc.main([d]), 0)


if __name__ == "__main__":
    unittest.main()
