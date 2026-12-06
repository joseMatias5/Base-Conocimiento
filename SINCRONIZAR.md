# Fuente única y ubicación de la base

**Dos equipos (desde 2026-12-06):** el usuario trabaja en una PC con Windows y otra con Linux. La base es la misma en
las dos, en una carpeta distinta en cada una:

| Equipo | Ruta |
|---|---|
| Windows | `D:\BaseConocimiento\` |
| Linux | `/home/jose/Escritorio/Proyectos/Baseconocimiento/Base-Conocimiento/` |

Historia: nació en Windows (`D:\`, 2026-10-07), se mudó a Linux el 2026-11-04 y desde el 2026-12-06 se usa en los dos.
**Pendiente:** cómo se mantienen iguales las dos copias. Lo recomendado es un remoto Git privado: `pull` al empezar,
`commit` y `push` al cerrar en cada equipo. Hasta tenerlo, copiar a mano y no editar en los dos equipos a la vez.

- `~/.claude/CLAUDE.md` (global, uno por equipo) manda leer esta carpeta al iniciar o tocar un proyecto y registrar aquí
  las lecciones. **Es el único archivo que lleva la ruta absoluta de ese equipo.**
- Las plantillas (`04-plantillas/`, `09-diseno-visual/CLAUDE-diseno.md.plantilla`, `tokens.css`) se copian a otros
  proyectos: citan la base como **`BC/`** y la plantilla de `CLAUDE.md` da las dos rutas.
- Dentro de la base, los documentos se citan entre sí por **ruta relativa a la raíz** (`01-fundamentos/...`).
- Al cerrar un bloque de trabajo: lección nueva → `01-fundamentos/LECCIONES-APRENDIDAS.md` (y su fila en el índice por tema);
  si cambia una regla esencial → `01-fundamentos/REGLAS-ESENCIALES.md`; cambio de procedimiento →
  `01-fundamentos/GUIA-APP-ROBUSTA.md`; anotar en `CHANGELOG.md`.

## Si la base se mueve de carpeta o de equipo

1. Actualizar la ruta en el `~/.claude/CLAUDE.md` de ese equipo.
2. Actualizar la tabla de arriba y las dos rutas que da `04-plantillas/CLAUDE.md.plantilla` (y `PROMPT-INICIAL.md`):
   `grep -rn "BaseConocimiento\|Proyectos/Baseconocimiento" --include=*.md --include=*.plantilla --include=*.css .`
3. Anotar el cambio en este archivo y en `CHANGELOG.md`.

Por qué una carpeta visible y no `~/.claude`: es fácil de respaldar y de copiar a otro equipo, y contiene documentos largos
(código de referencia, grafos) que no conviene tener ocultos en la configuración de la herramienta. Respaldo: es un
repositorio Git; subirlo a un remoto privado.
