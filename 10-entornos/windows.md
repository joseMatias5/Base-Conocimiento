# Windows: recetas y problemas del equipo anterior (2026-10-06/07)

Equipo anterior: Windows con bash (Git Bash) y PowerShell; base en `D:\BaseConocimiento\`. Estas recetas se validaron allí y
**se conservan** porque siguen valiendo para cualquier equipo Windows. No se pueden re-probar desde el equipo Linux actual.
Las lecciones originales están en `01-fundamentos/LECCIONES-APRENDIDAS.md`; aquí solo se juntan.

## 1. Shell y edición de archivos (L-054, L-058)

- En bash sobre Windows, los heredocs se comían barras invertidas y los `cat <<'EOF'` largos daban `unexpected EOF`.
  Regla: archivos de código y documentos con las herramientas Write/Edit, nunca con heredocs ni scripts de reemplazo.
- Evitar tildes en comandos de consola; borrar archivos con el lenguaje del script, no con `Remove-Item` sobre rutas construidas.
- Archivos con CRLF: los reemplazos con `\n` no coincidían; usar `\r?\n`. En Python, cadenas crudas (`r'...'`) para rutas o `pathlib`.

## 2. PostgreSQL embebido y procesos (L-062, L-064)

- Sin Docker ni PostgreSQL instalados: `embedded-postgres` de npm (paquete `@embedded-postgres/windows-x64`, binarios `.exe`).
- `stop()` puede lanzar `EBUSY` al borrar la carpeta temporal aunque el servidor ya se detuvo: capturar solo ese código y
  comprobar con `tasklist` que no quedan procesos `postgres.exe`.
- `pg_ctl start` con la salida redirigida colgaba la lectura (el servidor heredaba la tubería): usar `-l archivo` y esperas con tiempo límite.
- `spawnSync('npm', …)` necesita `shell: true` en Windows (`npm` es `npm.cmd`); en otros sistemas, sin shell (ver `README.md` §reglas).

## 3. Capturas de pantalla (L-076)

- El plugin `playwright` buscaba Chrome en `C:\Users\<usuario>\AppData\Local\Google\Chrome\Application\chrome.exe` y falló.
  Arreglo: `npx playwright install chrome` (o `chromium`).
- Alternativa probada, Edge headless desde PowerShell:
  ```powershell
  $e = "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
  & $e --headless=new --disable-gpu --window-size=1280,900 --screenshot="$env:TEMP\escritorio.png" "file:///D:/ruta/pagina.html"
  ```
- **Corrección (2026-11-04, desde Linux):** el "ancho mínimo ~500 px" que se atribuyó a Edge coincidía con el ancho mínimo
  real de `muestra.html` (492 px, por una columna `1fr` de grilla). Antes de culpar a la herramienta, medir
  `document.documentElement.scrollWidth` contra el ancho de la ventana. Ver `linux.md` §4.

## 4. Laboratorios

Los cuatro laboratorios se validaron primero en Windows (58 tests). El Lab 2 usa los binarios `windows-x64` del Lab 1 para su
PostgreSQL; al correrlo en otro sistema revisar `PostgresFixture.cs` (ver `linux.md` §3).
