# Lecciones pendientes de integrar — Windows

**Solo escribe aquí la PC con Windows** (la otra tiene su propio archivo): así las dos PC nunca editan las mismas
líneas. Al subir, `python3 -I herramientas/integrar-lecciones.py --push` les da número definitivo, las pasa a
`LECCIONES-APRENDIDAS.md` y deja este archivo vacío otra vez.

- **Lección nueva:** `### L-W<n> · título`, con `<n>` el que da `python3 -I herramientas/verificar-lecciones.py`.
  Cuerpo como en LECCIONES (**Error** → **Regla** → **Cómo verificarlo** → Relacionada → Origen) más una línea
  `- Temas: clave, clave` (claves: ci, concurrencia, datos, diseno, dinero, dotnet, frontend, postgresql, pruebas,
  proceso, seguridad, sqlite; entornos: windows, linux, arduino). El proyecto puede citarla ya como `L-W<n>`:
  `integrar-lecciones.py --proyecto RUTA` corrige la cita.
- **Lección que se repitió:** `### Se repitió L-nnn` y debajo la viñeta `- **Se repitió (origen, fecha):** …`.

Debajo de esta línea, los bloques pendientes.

### Se repitió L-192

- **Se repitió (Gestión para casas de repuestos, rutas de Ventas, 2026-12-14):** el script de roturas volvió a usar
  `if (false)` (CS0162) y a dejar una variable sin usar (CS8602 al reescribir); además, quitar un atributo dejó
  `using` sobrantes (IDE0005, también error con `EnforceCodeStyleInBuild`). El script buscaba solo `error CS` y contó
  una rotura que no compilaba como «sin resumen». Hay que buscar `error [A-Z]+\d+` (CS e IDE) y escribir las roturas
  como condiciones que compilan (`valor == decimal.MinValue`) desde el primer intento, no después.

### L-W17 · Git Bash reescribe los argumentos que parecen rutas al llamar a un programa de Windows

- **Error:** un script de roturas en bash pasaba a `python -c` el texto a reemplazar como argumento:
  `MapPut("/configuracion", ...)`. Git Bash (MSYS) convierte los argumentos que empiezan con `/` en rutas de Windows y
  Python recibió `MapPut("C:/Program Files/Git/configuracion", ...)`: el reemplazo no encontró el texto. En la misma
  sesión, un script de Python pasado por heredoc a la entrada estándar no encontró un texto con «é» en un Markdown UTF-8,
  ni siquiera con `-X utf8` (causa no aislada); con la herramienta de edición anduvo a la primera.
- **Regla:** en Windows, el texto que contiene `/algo` o caracteres no ASCII no viaja como argumento ni por heredoc a un
  programa de Windows: va dentro de un archivo de script (`.py`) escrito con la herramienta de archivos, o se usa
  `MSYS_NO_PATHCONV=1` para ese comando. Cada reemplazo afirma que encontró el texto exactamente una vez.
- **Cómo verificarlo:** el script falla con el texto que buscaba (un `assert s.count(viejo) == 1, viejo`), y el
  mensaje muestra si llegó alterado (`C:/Program Files/Git/...`).
- Relacionada con L-192 (el script de roturas) y L-175 (finales de línea en Windows).
- Origen: Gestión para casas de repuestos, rutas de Ventas (2026-12-14).
- Temas: windows, pruebas, proceso
