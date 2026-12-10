"""Verifica las lecciones (definitivas y pendientes) y las citas L-xxx del resto de la base.

Uso:  python3 -I herramientas/verificar-lecciones.py [--equipo W|L]   (funciona desde cualquier carpeta)
Salida: número provisorio para la próxima lección de esta PC, pendientes de integrar y, si algo está mal, la lista
de problemas (código de salida 1).
Comprueba: encabezados `### L-nnn` sin repetir; pendientes bien formadas (provisorio de esta PC y sin reutilizar,
`- Temas:` con claves válidas, `**Regla:**`); índice sin filas repetidas ni desconocidas; toda cita `L-nnn` existe y
ninguna cita un provisorio ya integrado. Las carpetas con numeración propia se omiten.
"""
import argparse
import io
import sys
from pathlib import Path

sys.dont_write_bytecode = True  # sin __pycache__: la integración exige el árbol limpio
sys.path.insert(0, str(Path(__file__).resolve().parent))  # -I no agrega la carpeta del script
import lecciones as lc  # noqa: E402  # pyright: ignore[reportMissingImports]


def main() -> int:
    for flujo in (sys.stdout, sys.stderr):
        if isinstance(flujo, io.TextIOWrapper):
            flujo.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--equipo", choices=list(lc.EQUIPOS), default=lc.equipo_actual())
    a = ap.parse_args()

    e = lc.verificar()
    print(f"Lecciones: {len(e.definitivas)} (de L-{e.definitivas[0]:03d} a L-{e.definitivas[-1]:03d})")
    for eq, bloques in e.pendientes.items():
        nuevas = [b.id for b in bloques if b.tipo == "nueva"]
        reps = [b.id for b in bloques if b.tipo == "repeticion"]
        if nuevas or reps:
            print(f"Pendientes de {lc.NOMBRE_EQUIPO[eq]}: {', '.join(nuevas) or '-'}"
                  + (f"; se repitieron: {', '.join(reps)}" if reps else ""))
    print(f"Próxima lección de esta PC ({lc.NOMBRE_EQUIPO[a.equipo]}): {e.siguiente[a.equipo]} "
          f"en 01-fundamentos/lecciones-pendientes/{lc.EQUIPOS[a.equipo]}.md")
    if e.problemas:
        print("PROBLEMAS:")
        for p in e.problemas:
            print(" -", p)
        return 1
    print("OK: sin repetidos ni referencias rotas")
    return 0


if __name__ == "__main__":
    sys.exit(main())
