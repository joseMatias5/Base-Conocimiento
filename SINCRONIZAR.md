# Fuente única y ubicación de la base

**Ubicación vigente (desde 2026-11-04, equipo Linux):** `/home/jose/Escritorio/Proyectos/Baseconocimiento/Base-Conocimiento/`.
Es la única fuente; no hay copias que sincronizar. Antes estuvo en `D:\BaseConocimiento\` (Windows, 2026-10-07); las
menciones a esa ruta que quedan en `CHANGELOG.md` y en `05-referencia-proyecto-san-andres/docs/auditoria/` son historia.

- `~/.claude/CLAUDE.md` (global) manda leer esta carpeta al iniciar o tocar un proyecto y registrar aquí las lecciones.
  **Es el único archivo fuera de la base que contiene su ruta absoluta.** Las plantillas (`04-plantillas/`,
  `09-diseno-visual/CLAUDE-diseno.md.plantilla`) también la llevan porque se copian a otros proyectos.
- Dentro de la base, los documentos se citan entre sí por **ruta relativa a la raíz** (`01-fundamentos/...`).
- Al cerrar un bloque de trabajo: lección nueva → `01-fundamentos/LECCIONES-APRENDIDAS.md` (y su fila en el índice por tema);
  si cambia una regla esencial → `01-fundamentos/REGLAS-ESENCIALES.md`; cambio de procedimiento →
  `01-fundamentos/GUIA-APP-ROBUSTA.md`; anotar en `CHANGELOG.md`.

## Si la base se mueve de carpeta o de equipo

1. Actualizar la ruta en `~/.claude/CLAUDE.md`.
2. Buscar la ruta vieja y reemplazarla en las plantillas:
   `grep -rn "Proyectos/Baseconocimiento" --include=*.md --include=*.plantilla --include=*.css .`
3. Anotar el cambio en este archivo y en `CHANGELOG.md`.

Por qué una carpeta visible y no `~/.claude`: es fácil de respaldar y de copiar a otro equipo, y contiene documentos largos
(código de referencia, grafos) que no conviene tener ocultos en la configuración de la herramienta. Respaldo: es un
repositorio Git; subirlo a un remoto privado.
