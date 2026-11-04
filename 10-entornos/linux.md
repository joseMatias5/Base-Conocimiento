# Linux: lo descubierto al mudar la base (2026-11-04)

Equipo: Linux Mint 22.3 (x86_64), bash. Sin Docker, sin PostgreSQL ni .NET instalados en el sistema.

## 1. Node y npm: nvm instalado pero invisible para Claude Code (L-085)

- **Qué pasó:** `node`, `npm` y `npx` "no existían" para Claude Code y el plugin `playwright` no conectaba
  (`Executable not found in $PATH: npx`). En realidad nvm ya estaba instalado (`~/.nvm`, Node 22), pero se carga desde
  `~/.bashrc`, que solo leen los shells **interactivos**. Los procesos que lanza Claude Code (comandos, servidores MCP) no lo ven.
- **Instalación hecha** (sin sudo):
  ```bash
  export NVM_DIR="$HOME/.nvm"; . "$NVM_DIR/nvm.sh"
  nvm install --lts            # instaló v26.13.0 (LTS "Lithium"); la 24 sigue siendo LTS
  nvm alias default 'lts/*'
  ```
- **Mientras no se arregle el perfil**, cada comando que necesite Node empieza con
  `export NVM_DIR="$HOME/.nvm"; . "$NVM_DIR/nvm.sh";` (así se corrieron los laboratorios).
- **Arreglo permanente (pendiente, lo hace el usuario):** que el perfil de inicio de sesión cargue nvm. Agregar al final de
  `~/.profile` y cerrar/abrir sesión:
  ```bash
  export NVM_DIR="$HOME/.nvm"
  [ -s "$NVM_DIR/nvm.sh" ] && . "$NVM_DIR/nvm.sh"
  ```
  Alternativa sin tocar el perfil: enlazar los binarios en una carpeta que ya esté en el PATH de la sesión
  (`ln -s ~/.nvm/versions/node/v26.13.0/bin/{node,npm,npx} ~/.local/bin/`), sabiendo que hay que rehacerlo al cambiar de versión.
- **Comprobar:** `bash -c 'command -v npx'` (shell no interactivo) debe devolver una ruta; y al reiniciar Claude Code, el
  servidor `playwright` debe conectar.
- npm 11 avisa `install-scripts ... not yet covered by allowScripts` para `@embedded-postgres/linux-x64` (postinstall que
  reconstruye enlaces). En este equipo el Lab 1 funcionó igual; si el binario fallara, revisar con `npm install-scripts ls`.

## 2. Playwright y capturas

- `npx playwright install chromium` funcionó **sin sudo ni `--with-deps`** en Mint 22.3 (las bibliotecas del sistema ya estaban).
  Descarga ~115 MB a `~/.cache/ms-playwright/`. Si faltaran bibliotecas: `sudo npx playwright install-deps chromium`.
- Captura desde la consola (probado):
  ```bash
  npx playwright screenshot --viewport-size=1280,900 --color-scheme=dark file://$PWD/pagina.html escritorio-oscuro.png
  npx playwright screenshot --viewport-size=390,844 file://$PWD/pagina.html movil.png
  ```
  Con Playwright el viewport de 390 px es real (no recorta) y `--color-scheme` elige claro u oscuro sin tocar el HTML.
- **Medir el desborde en vez de mirarlo:** en un script de Playwright,
  `document.documentElement.scrollWidth > innerWidth` → desborda. Así se encontró el desborde real de `muestra.html` (§4).

## 3. Laboratorios re-ejecutados en Linux

| Lab | Resultado | Cambios necesarios |
|---|---|---|
| 1 PostgreSQL concurrencia | 12/12, dos corridas, sin procesos huérfanos (`pgrep -fa postgres`) | Manejador `pool.on('error')`: sin él, al detener el servidor una conexión ociosa recibía `57P01` y vitest lo reportaba como excepción no capturada (L-083). En Windows no se había visto |
| 2 C# / .NET | **No ejecutado**: .NET no está instalado | Pendiente: instalar .NET 10 (`dotnet-install.sh --channel 10.0` en `~/.dotnet`, sin sudo), pasar los `.csproj` a `net10.0` y adaptar `PostgresFixture.cs`, que **tiene** fijos `windows-x64` e `initdb.exe`/`pg_ctl.exe` (líneas 22, 40, 41, 75; mismo arreglo que el Lab 3, con `RuntimeInformation`) |
| 3 Respaldo y pipeline | 5/5, dos corridas. `npm run ci`: Lab 1 OK, se detiene en "Lab 2 · C# build" (falta `dotnet`), que es el "falla rápido" esperado | `src/servidor.js` tenía fijos `windows-x64` y `.exe` → derivados de `process.platform`/`arch`. `src/ci.mjs` usaba `shell: true` siempre → solo en Windows. El test del pipeline pasaba `'"process.exit(3)"'` con comillas internas: sin shell, `node` evaluaba un texto y salía con 0 → argumentos sin comillas (L-084) |
| 4 Frontend e2e, axe, seguridad | 28/28, dos corridas | Ninguno |

Los cambios del Lab 3 deberían seguir funcionando en Windows (la rama `win32` conserva el comportamiento anterior), pero
**no se re-probaron en Windows**.

## 4. Diseño visual: dos defectos que Windows escondía

- **Modo oscuro:** el botón primario tenía texto claro sobre naranja (2,1:1). Corregido con el token `--sobre-acento`
  (`09-diseno-visual/tokens.css`); medido con Playwright: color de texto `rgb(22, 24, 29)` en claro y oscuro.
- **Móvil:** `muestra.html` medía **492 px** de ancho mínimo; a 390 px desbordaba (cifras partidas en dos líneas, tarjeta y
  tabla cortadas). Causa: `grid-template-columns: 220px 1fr`. Una pista `1fr` no se achica por debajo del contenido mínimo, y
  la tabla con `nowrap` lo fijaba, así que el `overflow-x: auto` del contenedor nunca actuaba. Arreglo: `minmax(0, 1fr)` y
  cifras con `nowrap` y tamaño menor en móvil. Medido antes (492 > 390, DESBORDA) y después (390 = 390) en claro y oscuro.
- Esto **corrige la conclusión de L-076:** el "ancho mínimo ~500 px de Edge headless" coincidía con el ancho mínimo de la
  propia página. Regla general: `minmax(0, 1fr)` (o `min-width: 0` en el hijo flex/grid) en toda columna que contenga tablas,
  código o texto `nowrap`.

## 5. Estado de herramientas de Claude Code en este equipo (2026-11-04)

- `playwright` (MCP): no conecta hasta que `npx` esté en el PATH de la sesión (§1).
- `karellen-lsp-mcp`: no conecta (`Executable not found in $PATH: stdio`).
- Conector `definite`: endpoint no encontrado.
- Sin Docker: para PostgreSQL real se usa `embedded-postgres` (Lab 1); Testcontainers no está disponible.

## 6. Pendientes en Linux

1. Cargar nvm desde el perfil de sesión (§1) y comprobar que el MCP `playwright` conecta.
2. Instalar .NET 10 en `~/.dotnet`, migrar el Lab 2 y correr `npm run ci` completo.
3. `08-laboratorios/lab3-respaldo-ci/.github/workflows/ci.yml` corre solo en Windows (su comentario lo dice: usa los binarios `windows-x64`). Con los labs ya portables, se puede pasar a una matriz `ubuntu-latest` + `windows-latest`.
4. Docker (opcional): permitiría Testcontainers, construir la imagen del Lab 3 y probar `pg_dump`/WAL.
