# Entornos de trabajo: lo que cambia según el sistema operativo

La base es **general**: las reglas de `01-fundamentos/` a `09-diseno-visual/` valen en cualquier sistema. Esta carpeta junta
lo que depende del entorno (instalación de herramientas, rutas, shells, procesos, capturas), para que la receta de un sistema
no se pierda al pasar a otro.

| Archivo | Contenido | Estado |
|---|---|---|
| `linux.md` | Linux Mint 22.3 (desde 2026-11-04): Node con nvm, Playwright sin sudo, laboratorios re-ejecutados, diferencias encontradas | Validado en este equipo |
| `windows.md` | Windows (equipo anterior, 2026-10-06/07): bash sobre Windows, Edge headless, PostgreSQL embebido, CRLF | Validado en su momento; no se puede re-probar aquí |

## Reglas para código y documentos que deben funcionar en varios sistemas

Salen de los fallos de la mudanza (L-084):

1. **Nada de rutas ni extensiones fijas de un sistema** (`windows-x64`, `.exe`, `C:\`, `D:\`). Derivarlas de `process.platform`/`process.arch`
   (Node), `RuntimeInformation` (.NET), `sys.platform`/`pathlib` (Python), y unir rutas con `path.join`/`Path`.
2. **Procesos hijos sin shell** (`spawn(cmd, args)` sin `shell: true`): los argumentos llegan tal cual en todos los sistemas.
   Si hace falta shell (p. ej. `npm.cmd` en Windows), solo en ese sistema: `shell: process.platform === 'win32'`. Nunca meter comillas
   dentro de un argumento (`'"process.exit(1)"'`): con shell se quitan, sin shell llegan literales.
3. **Saltos de línea:** regex con `\r?\n` (L-058); `.gitattributes` decide la conversión, no el editor.
4. **Herramientas instaladas por usuario** (nvm, pyenv, `~/.dotnet`) solo existen para los procesos que cargan el perfil del shell:
   comprobar con `command -v` desde un shell no interactivo antes de depender de ellas (L-085).
5. **Documentos:** una receta de sistema se marca con el sistema ("**Windows:**", "**Linux:**") y se pone al lado su equivalente;
   no se reemplaza (la otra sigue sirviendo en ese sistema).
6. **Probar en el sistema real antes de culpar a la herramienta:** lo que en un sistema parece "limitación de la herramienta" puede
   ser un defecto propio (L-076, corrección del 2026-11-04).

## Al cambiar de equipo o de sistema

1. Ruta de la base en `~/.claude/CLAUDE.md` y en las plantillas (`SINCRONIZAR.md`).
2. Instalar runtimes (ver el archivo del sistema) y comprobar que los ve un proceso no interactivo.
3. Re-ejecutar los laboratorios (`08-laboratorios/`) dos veces: son la prueba de que las recetas siguen valiendo.
4. Anotar diferencias en el archivo del sistema, lecciones nuevas en `LECCIONES-APRENDIDAS.md` y el cambio en `CHANGELOG.md`.
