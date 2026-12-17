# Changelog de la base de conocimiento

## 2026-12-17 (Linux) — lección pendiente L-L5 y L-059 se repitió (Puente, cierre de la Fase 4)
- L-L5: recorrer una lista vacía «sale bien» sin hacer nada; si la lista viene del sistema, recibir la fuente como
  parámetro para probar el caso vacío (con tiempo pausado si hay reintento largo).
- L-059 se repitió: 23 huecos reales en la mutación de la Fase 4 de Puente (bordes, topes, `Display`).

## 2026-12-11 (Windows) — auditoría de prompts de plantillas y agentes
- La plantilla `CLAUDE.md.plantilla` §7 y `GUIA-APP-ROBUSTA.md` («Al cerrar cada bloque») todavía mandaban la lección
  generalizada directo a `LECCIONES-APRENDIDAS.md`: ahora van a `lecciones-pendientes/<esta PC>.md`, como dicen
  `REGLAS-ESENCIALES.md` y `actualizador-docs`.
- Plantilla: ruta absoluta de Windows → `BC/…`; el escáner de procedencia con `python` (Windows) / `python3` (Linux);
  «en 2–3 líneas» → «en pocas líneas» (también en `PROMPT-INICIAL.md`).
- Agentes: sin el «**obligatoriamente**» (ahora dicen el porqué) en `analizador-pruebas` y `revisor-seguridad-api`;
  `evaluador-agentes` propone los cambios sobre la fuente en `herramientas/agentes/`; `minero-especificaciones` sin la
  nota de procedencia en el título.

## 2026-12-11 (Windows) — prototipos de color antes del frontend
- Pedido del usuario: al empezar el frontend de un proyecto, preguntar si se quieren prototipos con distintas
  combinaciones de colores (por defecto tres) y elegir antes de fijar los tokens. Regla 10 en
  `09-diseno-visual/01-diseno-sin-aspecto-generico.md` §3 y una línea en `CLAUDE-diseno.md.plantilla`.

## 2026-12-11 (Linux) — lecciones pendientes L-180 a L-182 y L-054 se repitió (Puente, Fase 4c)
- L-180: cerrar un servidor no corta las conexiones abiertas (ventanas temporales, revocar acceso): `JoinSet` que
  muere con el servidor, y prueba con el mismo cliente.
- L-181: el núcleo falso de las e2e emite los eventos que el real emite como efecto de un comando.
- L-182: `title` no es el nombre accesible de un botón con texto; `aria-label` con qué es y su estado.
- L-054 se repitió (edición con `sed`/`python3`/heredoc). Números definitivos al integrar.

## 2026-12-09 (Windows) — los 15 agentes viajan con la base: `herramientas/agentes/` + `instalar-agentes.py`
- Los agentes estaban copiados a mano en `~/.claude/agents/` de cada PC: cada cambio había que repetirlo en la otra,
  y la copia del `auditor-calculos-financieros` tenía fija la ruta de Linux (en Windows no encontraba la base).
- Ahora la fuente son plantillas en `herramientas/agentes/` con marcadores (`{BC}`, `{AGENTES}`, `{PY}`,
  `{PENDIENTES}`, `{PROV}`). `instalar-agentes.py` las instala con las rutas de la PC, `--diferencias` informa qué
  falta y `--importar` devuelve a la base un agente editado en la PC. Se importaron los 15 de Windows; al
  instalarlos solo cambiaron, como se buscaba, la ruta del auditor y el paso 4 de `actualizador-docs`.
- `test_instalar_agentes.py`: 5 pruebas (ida y vuelta en las dos PC, barras invertidas, instalar/diferencias/importar);
  se rompió a propósito la conversión de barras y la prueba falló.
- Actualizados README y `HERRAMIENTAS-Y-PLUGINS.md` §2 y §5.

## 2026-12-09 (Windows) — lecciones sin conflictos entre PC: pendientes por PC + `integrar-lecciones.py`
- **Por qué:** dos veces las dos PC dieron los mismos números a lecciones distintas (L-140…L-143 y L-158…L-164) y
  escribieron en las mismas líneas (final del archivo, filas del índice, principio del CHANGELOG). Ramas por PC no lo
  resuelven, y la fusión por unión de git en LECCIONES se descartó: una prueba mostró que si los dos bloques
  agregados terminan con una línea igual (mismo «Origen»), git la deja una sola vez y la otra lección la pierde sin
  avisar.
- **Cómo queda:** cada PC escribe solo en `01-fundamentos/lecciones-pendientes/<windows|linux>.md` con número
  provisorio (`L-W<n>` / `L-L<n>`, sin reutilizar) y `- Temas:`. `herramientas/integrar-lecciones.py --push` trae el
  remoto, numera, pasa al final de LECCIONES y al índice, corrige citas (también en el proyecto con `--proyecto`),
  anota en `RENUMERACIONES.md`, escanea Unicode y sube; si otra PC subió en el medio, rehace la integración.
  `verificar-lecciones.py` reescrito sobre el módulo común `lecciones.py`; `test_lecciones.py` (11 pruebas, dos
  simulan las dos PC con un remoto git; se rompió a propósito el paso que rehace la integración y la prueba falló).
- `.gitattributes`: `CHANGELOG.md` y `RENUMERACIONES.md` con `merge=union` (entradas nuevas de las dos PC se
  conservan). `__pycache__/` al `.gitignore` (se había subido uno) y los scripts no escriben bytecode.
- Corregido: L-167 estaba en el grupo «Arduino» de la fila de entornos del índice; va en «Windows».
- Actualizados el encabezado de LECCIONES, README (Mantenimiento y herramientas), REGLAS-ESENCIALES y el agente
  `actualizador-docs`.

## 2026-12-09 (Windows) — seguridad: los 15 puntos de un video sobre apps hechas con IA
- Transcripto con `transcribir-video.py`. Faltaban 4: **asignación masiva** (§3), **funciones con IA / inyección de
  instrucciones** (§3.2 nueva), **respaldos que un intruso no puede borrar** (§3.1 y `03-base-de-datos/04` §5) y
  **detección de intrusos** (§5). El agente `revisor-seguridad-api` revisa los cuatro.

## 2026-12-09 (Windows) — `herramientas/transcribir-video.py` y L-172
- Script nuevo: baja un video (Instagram, YouTube…) con yt-dlp, extrae el audio con ffmpeg y lo transcribe en la PC
  con faster-whisper; `--cuadros N` guarda cuadros para leer el texto en pantalla. Pasa el audio ya decodificado
  porque PyAV 19 rompe faster-whisper 1.2.1. Probado con un reel de Instagram (no hizo falta iniciar sesión).
- **L-172:** `python -I` deja afuera los paquetes de usuario; para scripts con dependencias, `-P` o un entorno virtual.

## 2026-12-09 (Windows) — seguridad: §3.1 «Superficie expuesta» en `02-arquitectura/03`
- Contrastando con una lista de 20 fallos típicos de seguridad, faltaban o estaban a medias 7: claves en el frontend,
  límite de peticiones en toda la API, RLS cuando el cliente habla con la base, CORS, auditoría de dependencias que
  falla en CI, webhooks firmados (marca de tiempo y reenvíos) y base de datos sin puerto público. Cada uno con cómo
  comprobarlo; la tabla OWASP de §4 los referencia.
- El agente `revisor-seguridad-api` (`~/.claude/agents/`) revisa ahora esos 7 puntos.

## 2026-12-09 (Windows) — L-165 a L-171: lecciones de Gestion-CasaRepuestos renumeradas al integrar con el remoto
- **Renumeración (regla 3):** escritas en Windows como L-158…L-164 sin publicar, chocaban con las L-158…L-164
  publicadas desde Linux. Pasaron a **L-165…L-171** (mismo orden). Los documentos del proyecto Gestion-CasaRepuestos
  que las citen con el número viejo hay que actualizarlos.
- **L-165:** una regla de ArchUnitNET sobre tipos externos (`DateTime.Now`, `System.Double`) pasaba sin evaluar nada;
  las reglas se prueban contra un proyecto de muestras con violaciones a propósito, como prueba permanente.
- **L-166:** `Math.Ceiling` tras dividir por (1 + IVA) sube un múltiplo entero por un residuo de 10⁻²⁸; los casos del
  borde se buscan con un barrido, no a ojo.
- **L-167:** PowerShell aplana un arreglo de un solo par (un script reemplazó cada «p» por «u» en dos archivos) y la 5.1
  lee un `.ps1` UTF-8 sin BOM como ANSI.
- **L-168** (Consorcio, bloque 74, lección C-045): una migración ya aplicada no se edita; el cambio va en una nueva.
- **L-169:** copiar el `.db` de una base en WAL deja afuera lo recién escrito; una prueba de aislamiento pasaba sin el
  filtro. Dos usuarios de la base abren el mismo archivo y la prueba afirma primero que el dueño sí ve el dato.
- **L-170:** `Barrier` bloqueante en una prueba de carrera asíncrona agota el pool; barrera asíncrona con contador y
  `TaskCompletionSource`.
- **L-171:** defensas redundantes (fila de escrituras + `BEGIN IMMEDIATE`, y el reintento propio de
  Microsoft.Data.Sqlite): se rompen de a una y juntas antes de afirmar qué prueba cubre a cuál.
- **L-151 se repitió:** restaurar con `shutil.move` desde una copia vieja dejó a MSBuild sin recompilar.
- En esta PC quedó solo el SDK .NET 10.0.404 (se desinstaló el 8.0.418). `csharp-ls` 0.15.0 se eligió por
  compatibilidad con el SDK 8: revisar si sigue funcionando.

## 2026-12-09 (Linux, proyecto Puente, Fase 4b-2) — L-164, ampliación de L-163 y L-054 «se repitió»
- L-164: un tope de tamaño (o de tiempo) se aplica en un lugar por el que pasan todos los caminos, también los
  errores. Índice: «Seguridad».
- L-163 ampliada: del lado del cliente, al revocar hay que descartar el cliente y sus conexiones abiertas.
- L-054 «se repitió»: una sección de documento agregada con `cat >>` y heredoc (sin daño).

## 2026-12-09 (Linux, proyecto Puente, Fase 4b-1, revisión de seguridad) — L-162, L-163 y L-054 «se repitió»
- L-162: un código corto de comparación (SAS) derivado solo de datos que el atacante elige se fuerza por prueba y
  error; usar aportes al azar de los dos lados con compromiso. Índice: «Seguridad».
- L-163: el permiso que puede revocarse en caliente se revisa en cada pedido, no solo al conectar; probarlo con la
  conexión reutilizada. Índice: «Seguridad».
- L-054 «se repitió»: llamadas de una prueba ajustadas con `sed -i` tras cambiar una firma (sin daño).

## 2026-12-09 (Linux, proyecto Puente, Fase 4b-1) — L-161
- L-161: antes de ofrecer o recomendar una dependencia, revisar su versión vigente (obsolescencias, changelog, valores
  por defecto); `ring` en rustls 0.23.48 estaba marcado obsoleto. Índice: «Dependencias» y «Proceso».

## 2026-12-09 (Linux, proyecto Puente, Fase 4a) — L-159, L-160 y L-054 «se repitió»
- L-159: un reloj lógico (HLC) en memoria no ve lo que entra por otro camino (la sincronización); derivarlo de lo
  persistido antes de cada escritura. Índice: «Concurrencia» y «Pruebas».
- L-160: romper a propósito con algo que no pierde datos (en un sistema idempotente, avanzar de menos) no mide la
  prueba; nombrar qué dato debería cambiar. Índice: «Pruebas».
- L-054 «se repitió»: reemplazos con Python y `sed` en vez de Edit (sin daño).

## 2026-12-08 (Linux, proyecto Puente, cierre de la Fase 3) — L-059 «se repitió»
- L-059 «se repitió»: la mutación dejó vivos el borde exacto de la paginación («una de más») y una variante de enum
  nunca leída de SQLite. Regla agregada: paginar con `límite` y `límite + 1` exactos; ida y vuelta de cada variante
  contra el motor real. Receta: `cargo mutants --in-diff` contra la etiqueta de la fase anterior.

## 2026-12-08 (Linux, proyecto Editor PDF, bloque 3) — L-158
- L-158: `page.mouse` en las coordenadas de `boundingBox()` de un elemento fuera de la ventana (diálogo más alto que la
  pantalla) hace que el evento caiga en `<html>`; `scrollIntoViewIfNeeded()` en el helper y registrar el `target` antes
  de culpar a la app. Índice: «Pruebas» y «Frontend».
- Receta probada: atajos con botones laterales del mouse en una app web/Electron. Se escucha `mousedown` y, si el
  botón está asignado, se hace `preventDefault` en `mousedown`, `mouseup` y `auxclick` para que no navegue ni pegue. En
  las e2e se usan eventos sintéticos con `button: 3/4`, porque Playwright solo maneja izquierdo, rueda y derecho.

## 2026-12-08 (Linux, proyecto Editor PDF) — L-157 y L-054 «se repitió»
- L-157: una prueba que cuenta marcas no prueba dónde caen; comparar la caja de la marca con la de lo señalado,
  medida por otro camino y con tolerancia en constante. Índice: «Pruebas» y «Frontend».
- L-054 «se repitió»: el README del proyecto se editó con un script de Python en vez de Edit (sin daño).

## 2026-12-08 (Linux, proyecto Puente) — L-154, L-155, L-156 y L-054 «se repitió»
- L-154: enfocar (o medir) un elemento en el mismo paso que cambia el estado que lo dibuja; esperar `tick()`. Índice:
  «Frontend».
- L-155: el puerto por defecto de Vite lo comparten todos los proyectos de la PC; puerto propio para las e2e y no matar
  el proceso ajeno. Índice: «Pruebas» y «Frontend».
- L-156: un falso inyectado con `addInitScript` que lanza no avisa; objeto de control al final y comprobación en el
  helper. Índice: «Pruebas» y «Frontend».
- L-054 «se repitió»: ediciones con Python y `sed -i` en vez de Edit (sin daño).
- Receta probada en `Puente` (Fase 3b): e2e de una app Tauri en Chromium reemplazando `window.__TAURI_INTERNALS__`
  (`invoke`, `transformCallback`, `metadata`) por un núcleo falso que registra el payload exacto de cada comando; y
  guardado automático que, al pedir cerrar la ventana (`onCloseRequested`, permiso `core:window:allow-destroy`), guarda
  lo pendiente antes de que se destruya el webview, con un tope para no trabarla.

## 2026-12-08 (Linux, proyecto Editor PDF) — L-152, L-153 y L-054 «se repitió»
- L-152: un error de redondeo (píxeles, centavos) solo aparece con un valor con decimal que redondee hacia el lado
  malo; la prueba de regresión tiene que fabricarlo en varias escalas y verse fallar sin el arreglo. Índice: «Pruebas»
  y «Frontend».
- L-153: lo que un contenedor desplazable recorta no cambia `scrollWidth`; los elementos flotantes se acomodan al ancho
  de su contenedor y la prueba mide su caja contra él. Índice: «Pruebas», «Frontend» y «Diseño visual».
- L-054 «se repitió»: archivo de pruebas editado con un heredoc de Python en vez de Edit (sin daño).

## 2026-12-08 (Linux, proyecto Puente) — L-151
- L-151: restaurar con `mv` tras una rotura a propósito conserva la fecha vieja y cargo no recompila; `touch` al
  restaurar. Índice: «Pruebas».
- Receta probada en `Puente` (Fase 3a): contrato IPC en el núcleo sin Tauri, probado con el JSON exacto de cada
  pantalla; permisos de Tauri 2 por comando con `AppManifest::commands`; FTS5 de contenido externo con `fila INTEGER
  PRIMARY KEY` (un `rowid` implícito puede renumerarse con `VACUUM`).

## 2026-12-07 (Linux, proyecto Puente) — L-150
- L-150: al mudar las pruebas a otra API, la vieja quedó pública y sin cubrir; lo vio `cargo mutants` en el cierre de
  fase. Índice: «Pruebas».

## 2026-12-07 (Linux, proyecto Puente) — L-149
- L-149: el modelo en memoria (o el *fake*) tiene que imponer las mismas restricciones que el esquema real, y los datos
  de prueba respetarlas desde el principio; caso inverso de L-041/L-138. Índice: «SQLite» y «Pruebas».
- Receta probada en `Puente`: una sola regla de aplicar, genérica sobre un puerto de almacenamiento, con los escenarios
  corriendo contra memoria y SQLite (macro que genera dos pruebas por escenario) y una propiedad de dos modelos (L-134).

## 2026-12-06 (Linux, proyecto Puente) — flujo de git, L-148 y L-085 «se repitió»
- L-148: `gh pr edit` de gh 2.45 (apt de Ubuntu/Mint) falla por los proyectos clásicos; instalar gh oficial o editar por
  `gh api -X PATCH`. Índice: «CI» y «Entornos» (Linux).
- L-085 «se repitió»: *hook* `pre-push` sin `~/.cargo/bin` en el PATH daba un motivo de rechazo falso.
- Receta probada en `Puente/docs/flujo-de-trabajo.md`: GitHub Flow para un desarrollador en dos PCs, *ruleset* por API
  (en repo privado del plan gratuito funcionó), check agregador `ci-ok`, CI en Linux + Windows, *hook* `pre-push` portable.

## 2026-12-06 (Linux, proyecto Puente) — L-146 y L-147
- L-146: en la sincronización entre réplicas, lo que se registra (conflictos incluidos) no puede depender del orden de
  llegada; propiedad de convergencia obligatoria antes de la UI de sincronización. Índice: «Concurrencia» y «Pruebas».
- L-147: un test de borde que arma el caso con la constante no detecta un cambio del valor acordado; fijarlo con un
  literal. `cargo mutants -- -q` no prueba nada. Índice: «Pruebas».
- Primera vez que la base registra un proyecto en Rust (Tauri 2): `Puente`, en `Proyectos/Puente/`.

## 2026-12-06 (Linux) — Plugins igualados con Windows
- `HERRAMIENTAS-Y-PLUGINS.md` §0: estado de Linux. 8 plugins del marketplace oficial instalados (sin C#: pesado para este equipo), LSP de TypeScript y
  Pyright por npm, `karellen-lsp-mcp` arreglado (faltaba el ejecutable de PyPI; instalado en un venv), puente de
  `token-usage` apagado. Pendiente: los 14 agentes y `backend-audit-testing` solo están en Windows.

## 2026-12-06 (Linux) — Integración con el remoto: lecciones de Linux renumeradas
- **Renumeración (regla 3):** las lecciones escritas en Linux sin publicar (App para editar pdf, Fibra emulada)
  chocaban con L-134…L-139 publicadas desde Windows. Pasaron de L-134…L-139 a **L-140…L-145** (mismo orden);
  referencias corregidas en `LECCIONES-APRENDIDAS.md` (índice, L-076, L-144), `GUIA-APP-ROBUSTA.md` Fase 0 y este archivo.

## 2026-12-06 — Integración de los dos equipos (Windows + Linux) y plugins en la cuenta nueva
- **Renumeración (regla 3):** las lecciones escritas en Windows sin publicar chocaban con L-132 y L-133, publicadas desde
  Linux. Pasaron de L-132…L-137 a **L-134…L-139** (incluida L-139, Consorcio bloque 69, que no tenía entrada aquí);
  referencias corregidas en este archivo, en el índice y en `Gestion-bots/docs/lecciones-aprendidas.md`.
- **Dos equipos:** `SINCRONIZAR.md` y README dan la ruta de cada uno (`D:\BaseConocimiento\` y la de Linux). Las
  plantillas (`CLAUDE.md.plantilla`, `PROMPT-INICIAL.md`, `CLAUDE-diseno.md.plantilla`, `tokens.css`) citan la base como `BC/`.
- **Cuenta nueva de Claude en Windows:** plugins instalados del marketplace oficial (ver `HERRAMIENTAS-Y-PLUGINS.md` §0)
  y servidores de lenguaje (`typescript-language-server`, `pyright`, `csharp-ls` 0.15.0: la última compatible con el SDK .NET 8).
- L-054 «se repitió»: un reemplazo general pisó texto recién insertado que contenía el mismo patrón.

## 2026-12-06 (Enterprice-portafolio) — panel online en Cloudflare
- L-056 «se repitió»: build de OpenNext (Cloudflare) falló por una página con sesión que abría la base antes de leer la cookie; correr todos los destinos de build.
- L-076 «se repitió»: desborde dentro de un contenedor con scroll propio que la medición del documento no ve; Chromium de `ms-playwright` vía `playwright-core` cuando el plugin no encuentra Chrome.

## 2026-11-24 (App para editar pdf, instaladores) — L-145
- L-145: `pkill -f patrón` dentro de un comando que contiene el patrón mata a la propia consola (código 144); se repitió
  dos veces en la sesión. Usar el PID (`ps … | grep "[p]atrón"`, `$!`) o `timeout`. Índice: «Entornos» (Linux).
- Receta nueva, probada en Linux: instaladores Electron para Windows/Linux/Mac con electron-builder, cada uno armado en
  su sistema con GitHub Actions y **probado ya empaquetado** antes de publicar (`App para editar pdf/electron-builder.yml`,
  `.github/workflows/instaladores.yml`, `scripts/ejecutable-empaquetado.mjs`, ADR 0003).

## 2026-11-24 (App para editar pdf, guardar en el mismo archivo) — L-143 y L-144
- L-143: «Guardar sobre el mismo archivo» dependía de File System Access y el usuario usaba Firefox: siempre caía a la
  descarga, que Firefox abría en su visor. Se rehízo como app de escritorio (Electron). Regla: averiguar el navegador de
  la persona en la Fase 0 y decidir antes si la función central depende de una API que no tiene; descargas como
  `application/octet-stream`. `GUIA-APP-ROBUSTA.md` Fase 0 actualizada. Índice: «Frontend».
- L-144: «ajustar al ancho» calculado sin la barra vertical deja una barra horizontal; `scrollbar-gutter: stable`.
  Índices: «Frontend» y «Diseño visual».
- Primera app Electron de la base con seguridad verificada por e2e (sin rutas en la página, solo ids; sandbox; CSP en
  protocolo propio; escritura atómica): `App para editar pdf/escritorio/` y `tests/escritorio-e2e/` sirven de receta.

## 2026-11-24 (App para editar pdf) — L-141 y L-142
- L-141: `mix-blend-mode` en un elemento dentro de un SVG con `z-index` se mezcla solo con el SVG: el resaltado tapaba
  el texto y ninguna prueba del DOM lo vio. Mezcla en la capa entera + `isolation: isolate`; prueba que cuenta píxeles
  de una captura. Índices: «Frontend» y «Diseño visual».
- L-142: en emulación móvil `innerWidth` crece hasta el contenido, así que `scrollWidth − innerWidth` no detecta
  desbordes; medir contra `page.viewportSize().width`. Causas: grilla sin `minmax(0, 1fr)` y absolutos que escapan de
  botones no posicionados. Nota agregada en L-076. Índices: «Frontend» y «Diseño visual».
- Primer proyecto de la base 100 % frontend sin backend (pdf.js + pdf-lib, capas con puertos, pruebas de arquitectura
  con la API de TypeScript): `App para editar pdf/tests/unit/arquitectura.test.ts` sirve de plantilla para proyectos TS.
- L-102 «Se repitió»: muestras de color oscuras invisibles en tema oscuro (colores personalizables de la misma app);
  la regla se amplía a todo elemento cuyo color elige el usuario.

## 2026-11-22 (Gestion-bots) — L-138
- L-138: cerrar la sesión de la petición antes de encolar una tarea de fondo (FastAPI cierra `get_db` después de las tareas de fondo) y configurar la base de las pruebas con la misma función que la app (un WAL solo en la prueba escondió «database is locked»). Índice: «Concurrencia y transacciones» y «Pruebas».

## 2026-11-22 (Gestion-bots) — reescritura de historia verificada
- `HIGIENE-DE-PROCEDENCIA.md` §4: la receta con `git filter-repo` se ejecutó de punta a punta (18 trailers quitados, árbol idéntico). Se agregan los detalles prácticos: `python -m git_filter_repo`, clon de prueba con `--no-local`, `--force` en el repo real, comparar `HEAD^{tree}` y volver a agregar `origin`. Cierra el pendiente del 2026-11-21.

## 2026-11-21 — Higiene de procedencia
- `01-fundamentos/HIGIENE-DE-PROCEDENCIA.md` nuevo: atribución vacía (`attribution`: `commit`, `pr`, `sessionUrl`; `includeCoAuthoredBy` obsoleta), escáner de Unicode invisible, rastro del flujo en el repo, limpieza de proyectos ya desarrollados (incluida la reescritura de historia con `git filter-repo`, con sus consecuencias) y evaluación de `guillaumemeyer/watermarks-remover` (no adoptado).
- `herramientas/escanear-unicode-invisible.py` + `test_escanear_unicode_invisible.py` (9 pruebas en verde); la base misma: 0 caracteres peligrosos.
- Enlazado en README, `REGLAS-ESENCIALES.md`, `GUIA-APP-ROBUSTA.md` (Fase 0 y Fase 6) y `CLAUDE.md.plantilla` §7.
- Pendiente de verificar: la reescritura de historia con `git filter-repo` (la herramienta no estaba instalada; la expresión regular sí se probó).

## 2026-11-15 (Auditoría NicBazan/Diario) — L-136
- L-136: antes de sondear una API viva, comprobar el estado del seed, dar una IP por cliente cuando hay límite por IP y registrar la secuencia de pedidos en los recorridos de navegador. Índice: «Pruebas».

## 2026-11-12 (Fibra emulada) — L-140
- L-140: dos Arduinos clones con el mismo chip CH340 no se distinguen por `ttyUSB` ni por el ID USB; se identifican
  por el baudrate del bootloader y por un anuncio del firmware al arrancar. Incluye el grupo `dialout` en Linux.
  Índice: «Entornos y sistemas operativos».

## 2026-11-11 (TFI Redes) — L-134 y L-135
- L-134: en una simulación, contrastar contra una fórmula cerrada o contra una segunda implementación independiente; un desvío del mismo signo en todos los puntos que no baja al alargar las corridas es un error del modelo. Índice: «Pruebas».
- L-135: cliente TLS en PowerShell 5.1 con versiones explícitas (el valor por defecto puede ser TLS 1.0 en Server 2019), traducir enumerados sin nombre (`44550` = ECDHE) y probar cada rama dependiente del sistema forzándola. Índice: «Seguridad».


## 2026-11-10 (Consorcio, bloque 53) — L-133
- L-133: una salida temprana (`if capital <= 0: return`) que miraba solo una parte de la base del interés; al cambiar
  el orden de imputación, el recargo y los intereses impagos dejaron de generar interés. Lo encontró el agente
  `auditor-calculos-financieros` en su primera prueba. Índice: «Dinero y cálculos».

## 2026-11-10 (Consorcio, bloque 48) — L-131 y riesgos de la organización por módulos
- `02-arquitectura/04-revision-de-responsabilidades.md` §7 nuevo: tres riesgos a vigilar al organizar un backend en módulos con capas (estructura de más para el tamaño, módulos que usan el interior de otros, dos lugares para las reglas puras) y cómo medirlos. El checklist pasó a §8 con tres ítems más (referencia actualizada en `GUIA-APP-ROBUSTA.md`).
- L-131: un ADR o un documento que nombra archivos se desactualiza en silencio cuando la estructura cambia sin pasar por él; enmendar el ADR en el mismo commit y probar que los nombres citados existen. Índice: «Proceso».
- Integración con el remoto: las lecciones locales del Consorcio L-124 y L-125 (sin publicar) chocaban con L-124…L-128 de Inversiones; renumeradas a **L-129** y **L-130** (regla 3 de la numeración). L-130 corregida: citaba dos tests que ya no existen.

## 2026-11-10 — Agente `auditor-calculos-financieros`
- Nuevo agente de solo lectura en `herramientas/agentes/` (enlazado desde `~/.claude/agents/`): audita cálculos de
  expensas (prorrateo por mayor resto, FR, pronto pago/recargo, mora simple y compuesta, imputación CCyC 900–903,
  anatocismo art. 770), alquileres (régimen según fecha: Ley 27.551/ICL, 27.737, DNU 70/2023; fórmulas de ajuste por
  índice y por IPC encadenado) y errores de implementación (float, modos de redondeo, fechas UTC). Recalcula con
  `Decimal`/`Fraction` y separa errores de código de «riesgos de criterio o legales». Registrado en
  `HERRAMIENTAS-Y-PLUGINS.md` §5, con la nota de que los 14 agentes anteriores no están en el equipo Linux. §8: a
  pedido genera un PDF que explica cada cálculo con ejemplos trabajados (todo número sale del script de recálculo).
  Primera prueba sobre el motor de cálculo de Consorcio: 36/36 controles coinciden, 1 hallazgo alto y 1 bajo
  comprobados a mano, PDF de 14 páginas; prompt ajustado con sus notas (detalle en `HERRAMIENTAS-Y-PLUGINS.md` §5).

## 2026-11-10 (Consorcio, bloque 47) — L-132 (escrita como L-129)
- L-132: una regla de cálculo con variantes copiada en varios lugares; al cambiarla, el importe y el desglose se
  separaron (recargo redondeado al peso, desglose sin redondear). Regla: Estrategia + fábrica única y redondeo que
  devuelve el resultado con su paso. Índice: «Dinero y cálculos». Escrita como L-129 en este equipo; renumerada al
  integrar con el remoto, que ya tenía L-129…L-131 (regla 3 de la numeración). Referencias corregidas en la base;
  **en el repo Consorcio, revisar las citas a «L-129» que se refieran a esta lección.**

## 2026-11-07 (Inversiones) — L-124 a L-128
- L-124: revisar la capa HTTP de una dependencia antes de adoptarla (una librería de cotizaciones usaba `verify=False`; reemplazada por un cliente propio con TLS verificado). Índice: «Seguridad».
- L-125: el mensaje de recuperación de un script que mueve datos depende del paso y se prueba ejecutándolo; limpieza con `trap EXIT` + bandera (bugs del script de cifrado con gocryptfs). Índice: «Datos, esquema, respaldos y despliegue».
- L-126: al automatizar el inicio de sesión en un servicio, cerrar siempre la sesión y avisar antes al usuario (el broker lo bloqueó por demasiadas sesiones). Índice: «Seguridad».
- L-127: un test de rechazo debe fallar solo por el control que prueba; verificarlo por mutación (relacionada con L-117). Índice: «Pruebas».
- L-128: con una carpeta cifrada montada a demanda, cron y tareas automáticas empiezan con `mountpoint -q`. Índice: «Datos, esquema, respaldos y despliegue».
- Escritas primero como L-087…L-091 en este equipo; renumeradas al integrar con el remoto, que ya usaba L-087…L-123.

## 2026-11-07 (Consorcio, bloque 43) — `LECCIONES-APRENDIDAS.md` L-129 y L-130 (escritas como L-124 y L-125)
- L-129: un test que repara el estado después de la acción (volver a loguearse) tapó que cambiar la clave echaba al propio usuario.
- L-130: los imports dentro de funciones esconden ciclos de dependencias; medirlos, congelar los ciclos heredados con un umbral que no retrocede y declarar las dependencias de cada módulo.

## 2026-11-05 (Consorcio, bloques 37) — `LECCIONES-APRENDIDAS.md` L-118 y L-119
- L-118: al romper código a propósito (L-060), guardar el estado con `git stash` o `git diff > parche`, no con copias sueltas de archivos: si dos archivos tienen el mismo nombre, el segundo no se copia. Después de restaurar, `git diff --stat` debe coincidir con el de antes.
- L-119: un test de contrato que compara rutas y métodos contra el OpenAPI no detecta un cuerpo incompleto; el formulario debe probarse al menos una vez con un pedido real, o los tipos del cliente se generan desde el OpenAPI.


## 2026-11-04 (noche) — L-086
- Lección nueva L-086: los e2e con `next start` prueban el último build, no la rama actual (falla espuria al revisar `master` de restaurante-san-andres tras compilar otra rama). Agregada al índice por tema en «CI, pipeline y dependencias» y en «Frontend, e2e y HTTP».
- Revisado el pendiente de nvm de la entrada de la tarde: `~/.profile` sigue sin cargarlo, pero `node`/`npx` ya se ven desde un shell no interactivo porque Claude Code hereda el `PATH` de la terminal desde la que se lanza (`~/.bashrc` carga nvm). Si se abre Claude Code desde el menú o un acceso directo, no lo verá: ahí sigue haciendo falta cargarlo desde `~/.profile` (L-085).

## 2026-11-04 (tarde) — Apartado `10-entornos/` y laboratorios en Linux
- Nueva carpeta `10-entornos/`: `README.md` (reglas para código multiplataforma y qué hacer al cambiar de equipo), `linux.md` (lo descubierto aquí) y `windows.md` (recetas del equipo anterior reunidas; no se borró nada de los documentos originales).
- Node 26 LTS instalado con nvm (ya existía nvm con Node 22, invisible para Claude Code porque solo se carga en `.bashrc`). Chromium de Playwright instalado sin sudo. **Pendiente del usuario:** cargar nvm desde `~/.profile` (no se me permitió editarlo).
- Laboratorios re-ejecutados en Linux, dos corridas: Lab 1 12/12, Lab 3 5/5, Lab 4 28/28. Lab 2 sin ejecutar (falta .NET; `PostgresFixture.cs` tiene rutas de Windows fijas, documentado y sin cambiar porque no se puede probar).
- Arreglos: Lab 1 `pool.on('error')` (L-083); Lab 3 rutas `windows-x64`/`.exe` derivadas del sistema, `shell` solo en Windows y test del pipeline sin comillas internas (L-084).
- `muestra.html`: desbordaba en móvil (ancho mínimo 492 px por `grid-template-columns: 220px 1fr`) → `minmax(0, 1fr)`; medido antes (DESBORDA) y después (ok) a 390 y 1280 px, claro y oscuro. Confirmado con Playwright que el botón primario usa `#16181D` en ambos temas. **Corrige L-076** (el "ancho mínimo de Edge" era el de la página).
- Lecciones nuevas L-083 (pool sin manejador de error), L-084 (sistema fijo en el código), L-085 (herramientas invisibles para procesos no interactivos); corrección dentro de L-076; índice, reglas esenciales, README, laboratorios y herramientas actualizados.
- El ejemplo de `grep` de L-084 estaba mal en el primer borrador (solo encontraba `.exe`); se probó y corrigió (L-063).

## 2026-11-04 (revisión y mudanza a Linux)
- **Ubicación nueva:** `/home/jose/Escritorio/Proyectos/Baseconocimiento/Base-Conocimiento/`. Rutas `D:\` y `C:\` reemplazadas en plantillas, verificador, tokens y documentos vivos (quedan solo en este CHANGELOG y en `docs/auditoria/`, como historia). `SINCRONIZAR.md` reescrito con el procedimiento si la base se mueve.
- **Creado `~/.claude/CLAUDE.md` global** (no existía en este equipo): manda leer la base antes de trabajar sobre código.
- **Nuevo `01-fundamentos/REGLAS-ESENCIALES.md`:** una página con las reglas que no se negocian, sus lecciones y el documento fuente de cada una, más el orden de precedencia entre guías. Reemplaza a "releer LECCIONES completo" en la guía, la plantilla y el prompt inicial.
- **Índice por tema** al inicio de `LECCIONES-APRENDIDAS.md` (las lecciones de L-059 en adelante iban solo por fecha).
- **Corregido contraste en modo oscuro:** el botón primario usaba `--tinta` (clara en oscuro) sobre `#FF7A2F` = 2,1:1. Nuevo token `--sobre-acento: #16181D` fijo (5,0:1 claro, 6,8:1 oscuro); `muestra.html`, plantilla de diseño y `02-sistema-naranja-senal.md` actualizados. Todos los pares del modo oscuro medidos ≥ 6:1. `ejemplo-cocina/cocina.css` ya usaba `#16181d` fijo.
- Equivalentes Linux en L-054, L-062, L-076 y en la receta de captura (`09-diseno-visual/01` §4, Playwright CLI, *sin probar*: falta Node/npx en este equipo).
- README: 57 lecciones (L-001…L-082), aviso de que `07-grafos/` no incluye lo posterior al 2026-10-06, regla de "una fuente por regla" y de versiones.
- Nota de precedencia en `CLAUDE-arquitectura-base.md` (SOLID/patrones solo donde hay reglas de negocio) y en la plantilla.
- Versiones: .NET 8 queda sin soporte el 10/11/2026 → .NET 10 LTS; Spring Boot 3 → 4; Node "la LTS vigente". El Lab 2 sigue en .NET 8 (marcado como pendiente de migrar y revalidar).
- `HERRAMIENTAS-Y-PLUGINS.md`: estado en Linux (Playwright y karellen-lsp no conectan), Artifacts y Claude Docs agregados.
- `.gitattributes`: solo los HTML de `07-grafos/` como binarios (`muestra.html` vuelve a mostrar diferencias).
- No hecho: deduplicar físicamente las reglas repetidas entre plantilla, guía y documentos (se optó por declarar la fuente de cada una); regenerar los grafos; volver a correr los laboratorios en Linux.
## 2026-11-02 (Consorcio, auditoría con agentes) — `LECCIONES-APRENDIDAS.md` L-116 y L-117
- L-117: una prueba de carrera que sigue pasando sin la protección no prueba esa protección; se nombra el invariante, no el mecanismo.
- L-116: al auditar un repo clonado se listan todas las ramas antes de afirmar qué hay; el informe dice qué rama y commit revisó.
- Segunda prueba de agentes sobre código real (6 en paralelo sobre FastAPI + React): los 3 hallazgos comprobados a mano fueron ciertos; uno (interés perdido al anular tras emitir) se reprodujo con un test. Informe en `Consorcio/docs/auditoria-2026-11-02.md`.

## 2026-10-19 (Gestion-canchas, ejecutar para ver) — `LECCIONES-APRENDIDAS.md` L-114
- L-114: al entregar una app para verla se entregan también un usuario por rol y sus credenciales en un `.txt` de `docs/` ignorado por git. Regla añadida al `CLAUDE.md` global.

## 2026-10-19 (Gestion-canchas, revisión con agentes sobre código real) — `LECCIONES-APRENDIDAS.md` L-113, `HERRAMIENTAS-Y-PLUGINS.md` §5
- Primera prueba de 6 agentes propios sobre código real (no un caso sembrado): hallazgos con archivo y línea, los tres comprobados a mano fueron ciertos. Resultados, solapamiento y límites en HERRAMIENTAS-Y-PLUGINS §5; lista completa en `Gestion-canchas/docs/revision-con-agentes-2026-10-19.md`.
- L-113: «corregido» en una lección o changelog se comprueba contra el código. `revisor-lecciones` halló que L-111 daba por resuelta la pantalla de puntos y no lo estaba (anotado como repetición en L-111).
- Primer bloque de correcciones aplicado en el proyecto (frontend y defectos pequeños, con pruebas rojas primero). Pendientes: ocho agentes sin probar en código real y las correcciones de dinero y concurrencia.

## 2026-10-19 (agentes propios e ideas del repo ECC) — `01-fundamentos/HERRAMIENTAS-Y-PLUGINS.md` secciones 5 y 6
- Se crearon 6 agentes globales en `C:\Users\Jose\.claude\agents\` (`planificador`, `revisor-lecciones`, `revisor-seguridad-api`, `revisor-base-datos`, `guia-tdd`, `cazador-fallos-silenciosos`). Cada uno lee esta carpeta al ejecutarse; no se duplican reglas. **Aún no probados** en un proyecto real.
- Se evaluó el repo affaan-m/ECC (agentes, skills, hooks, memoria). No se instaló ni se copió código. Las ideas aprovechables quedaron anotadas como pendientes en la sección 6 de HERRAMIENTAS-Y-PLUGINS, con las cautelas de seguridad de su README. Limitación: solo se leyeron el README y la lista de nombres de agentes, no el código ni los prompts.
- Mismo día, segunda tanda: 8 agentes más (`revisor-lenguaje`, `resolvedor-build`, `analizador-pruebas`, `limpiador-refactor`, `actualizador-docs`, `ejecutor-e2e`, `minero-especificaciones`, `evaluador-agentes`), 14 en total. Se leyeron en crudo 6 agentes de ECC (sin clonar) y se adaptaron ideas: gravedad de huecos, formato requisito/invariante/escenario, falsos positivos de secretos, «ante la duda no elimines». Esos 6 no tienen envío de datos ni URLs; riesgos: `npx`/`npm` que descargan, `rm -rf` en el de builds, `Bash` amplio. El resto de los 71 agentes no se revisó.
- Prueba de 6 agentes (`revisor-lecciones`, `revisor-base-datos`, `revisor-lenguaje`, `revisor-seguridad-api`, `cazador-fallos-silenciosos`, `analizador-pruebas`) contra un caso aislado con 12 defectos sembrados (no se tocó `restaurante-san-andres`): detectaron 11 a 12 cada uno, sin falsos positivos relevantes y con mucho solapamiento. Ajustes a 4 prompts (documentos obligatorios, criterio de gravedad, enteros en centavos). Resultados y límites en HERRAMIENTAS-Y-PLUGINS sección 5.
- Pendiente: probar los 6 sobre código real del proyecto (defectos sutiles) y los otros 8 agentes (`planificador`, `guia-tdd`, `resolvedor-build`, `limpiador-refactor`, `actualizador-docs`, `ejecutor-e2e`, `minero-especificaciones`, `evaluador-agentes`). Los agentes nuevos requieren reiniciar la sesión para registrarse.

## 2026-10-19 (Gestion-canchas, ABM de reglas de racha) — sin lecciones nuevas
- ABM de reglas de racha (cuarta pestaña del catálogo). La lección L-111 se aplicó de forma preventiva (consumidores listados y prueba roja antes de escribir) y se anotó la tercera aparición del defecto. La validación de descuento pasó a un módulo compartido con prueba propia (L-112). Primera e2e de una racha de punta a punta (regla → alquileres completados → cupón). El ABM de catálogo ya está validado en cuatro entidades del mismo proyecto; sigue pendiente aportar la receta cuando se use en un segundo proyecto.

## 2026-10-19 (Gestion-canchas, ABM de premios) — `LECCIONES-APRENDIDAS.md` L-111 y L-112
- ABM de premios del frontend (misma estructura que canchas y elementos). L-111: al agregar baja lógica a una entidad se revisan todas las pantallas que la consumen (segunda vez que pasa: elementos y premios). L-112: «como máximo dos decimales» se valida sobre el texto, no con `valor * 100` (coma flotante). Aporte pendiente a esta carpeta: receta de ABM con baja lógica y conflicto de versión (ya validada en tres entidades del mismo proyecto; falta un segundo proyecto).

## 2026-10-19 (Gestion-canchas, pantalla de clientes) — `LECCIONES-APRENDIDAS.md` L-110
- Pantalla de clientes del frontend (listado con búsqueda, alta sin cuenta, edición con versión, baja solo del administrador). L-110: no describir lo que acepta un endpoint sin leer su validador o probarlo (se había dicho «alcanza con el nombre» y la API exige además email o teléfono). Hallazgo de backend registrado en el proyecto (editar el correo de un cliente con cuenta desincroniza ficha e ingreso).

## 2026-10-19 (Gestion-canchas, tema claro/oscuro) — `LECCIONES-APRENDIDAS.md` L-109
- Selector de tema claro / oscuro / dispositivo en el frontend (`data-tema` en `<html>`, `color-scheme`, script externo anti-parpadeo, bloque oscuro de tokens declarado dos veces con prueba de paridad). L-109: con selector manual nada puede depender solo de `prefers-color-scheme` (el logo con `<picture media>` fue el caso). Aporte pendiente a `09-diseno-visual/`: receta del selector de tema (no se copió por no haberse validado en un segundo proyecto).

## 2026-10-19 (Gestion-canchas, e2e del frontend) — `LECCIONES-APRENDIDAS.md` L-105 a L-108
- Primera prueba e2e en navegador (Playwright) contra la API y PostgreSQL reales: 10 escenarios (registro, reserva con elementos y cupón, doble reserva, cobros, completar, puntos, canje). Encontró tres defectos que 48 pruebas unitarias con servidor simulado no veían: importe mostrado como `$ 2.250,5` (L-105, y el test lo consagraba por usar `toContain`), cupón usado que seguía ofreciéndose por caché sin invalidar (L-106) y aviso de éxito perdido por `key={saldo}` que remontaba el formulario (L-107). L-108: `Start-Process -Wait` espera a los hijos y stderr aborta con `Stop` en scripts de orquestación. Receta: `Gestion-canchas/scripts/e2e.ps1` + `web/e2e/` (base descartable, API y front levantados por `playwright.config.ts`, escenario «turno ya empezado» armado por SQL). Aporte pendiente a esta carpeta: plantilla de e2e para proyectos nuevos (no se copió por no haberse validado en un segundo proyecto).

## 2026-10-17 (Gestion-canchas, frontend v1) — `LECCIONES-APRENDIDAS.md` L-102 a L-104
- Primer frontend real con la base de diseño: variante verde/blanco/negro de «Naranja señal» («Verde cancha»: mismos principios, acento verde medido AA), logo ZainSoft en portada, mobile first. Lecciones: logo sobre fondo oscuro (píldora blanca) y falsos positivos del PID en scripts de arranque. Después se construyeron cobros, puntos y premios, y el ABM de canchas y elementos (L-104: un campo numérico vacío no es 0). Detalle en `Gestion-canchas/docs/frontend.md`; lo no verificado y el plan en `Gestion-canchas/docs/frontend-pendientes.md`. Aporte pendiente a esta carpeta: la variante «Verde cancha» de los tokens (hoy solo vive en el proyecto) y la receta de ABM con conflicto de versión; no se copiaron por no haberse validado en más de un proyecto.

## 2026-10-16 (kit ZainSoft) — `09-diseno-visual/recursos-zainsoft/`
- Copiados del repo propio `Enterprice-portafolio` (commit `6c408ef`) los logos (claro, oscuro, icono, Open Graph, favicons), el pie de página, la cabecera, el botón de WhatsApp, íconos, validación de URLs y encabezados de seguridad, más los enlaces, datos de contacto, equipo y tokens de marca. El `README.md` del kit explica cómo reutilizarlos y que `Footer.tsx` hay que desacoplarlo del panel de admin. No se copiaron fotos del equipo ni capturas de clientes.


## 2026-10-16 (revisión de la carpeta + referencia se7en) — `09-diseno-visual/07-referencia-se7en-estudio-oscuro-editorial.md`
- Revisión de lo escrito por otras sesiones: README con conteo desactualizado (53 lecciones/L-078 → 76/L-101) y sin la fila del documento de portafolio; `Lecciones aprendida del portafolio.md` renombrado a `06-lecciones-portafolio.md` (convención numerada, sin espacios); la repetición de L-054 que estaba dentro de L-100 pasó a L-054 (regla de numeración); L-099 y L-100 completadas con «Cómo verificarlo». El verificador de lecciones queda en OK.
- Documento nuevo `07`: componentes, tokens, tipografía, interacciones y receta de una página de estilo estudio oscuro/editorial, analizada de se7en.com.ar a partir de su HTML/CSS/JS (no se pudo abrir en navegador: falta Chrome para Playwright; lo dependiente de JS en ejecución está marcado como deducido).


## 2026-10-16 (Gestion-canchas, refactorización de responsabilidades) — `02-arquitectura/04-revision-de-responsabilidades.md`, `LECCIONES-APRENDIDAS.md` L-097 a L-101
- Documento nuevo: la revisión de responsabilidades es una **compuerta propia**, distinta de las pruebas funcionales. «Los tests pasan» no es argumento para dejar o postergar un problema de diseño (L-101). Incluye 7 señales medibles, umbrales (≤ 3 parámetros, ≤ 10 colaboradores por servicio, ≤ 8 métodos por interfaz de lecturas, una clase por archivo), pruebas de arquitectura y recetas probadas.
- `GUIA-APP-ROBUSTA.md`: pruebas de arquitectura desde la Fase 2; revisión de responsabilidades en los criterios de terminado de las Fases 3 y 5. `README.md`: nueva fila en el mapa. `04-plantillas/CLAUDE.md.plantilla`: regla y checklist.
- Caso de origen: se había propuesto no dividir `Reserva` «porque los 279 tests ya la protegen»; la revisión con criterios encontró además un servicio con 6 agregados, una interfaz de 15 métodos y 11 firmas con más de 3 parámetros. Resultado: 9 pasos de refactorización con la suite como red de seguridad.
- L-097 a L-100 (mismo bloque): reloj único para validar tokens, `ILike` de Npgsql sin escape por defecto, EF no traduce `new Registro(entidad, …)` en consultas compuestas, `UseExceptionHandler` borra encabezados.

## 2026-10-15 (crm, Google Sheets real) — `LECCIONES-APRENDIDAS.md` L-096
- Primera prueba con una cuenta de servicio de Google real: la clave y la API de Sheets funcionan, pero la cuenta tiene 0 bytes de Drive y no puede crear hojas (`storageQuotaExceeded`). La receta cambia a «una persona crea la hoja y la comparte como Editor con la cuenta de servicio; la plataforma la vincula, verifica el acceso y escribe filas con `values.append`, `valueInputOption=RAW`». Alcance mínimo de la cuenta: solo `spreadsheets` (sin Drive).

## 2026-10-15 (crm, permisos de soporte) — `LECCIONES-APRENDIDAS.md` L-095
- La configuración de las cuentas de los clientes pasa a ser solo del superadmin (servicio de mantenimiento) y el catálogo depende de un plan por negocio (`autogestion_catalogo`). Receta probada: política en una dependencia con etiqueta que lee el test de la matriz, el rol se vuelve a leer de la base en cada petición (el cambio de plan es inmediato), el panel solo oculta/deshabilita y el servidor impone (403), y un e2e que llama a la API sin pasar por la pantalla.

## 2026-10-15 (crm, hoja de Google por canal y Docker) — `LECCIONES-APRENDIDAS.md` L-093 y L-094
- Primera ejecución real de Docker Compose en este equipo (Docker Desktop en `D:\Docker`, datos de WSL fuera de la carpeta de instalación: el instalador rechaza `--wsl-default-data-root` dentro de `--installation-dir`). Probado: arranque, migraciones, HTTPS local, respaldo verificado, reinicio sin pérdida de datos.
- Nueva receta probada con un Google simulado (no con el real): una hoja por canal, creada y compartida por una cuenta de servicio, con exportación de pedidos por outbox (`app/services/sheets_service.py`). Se usó `google-auth` + `requests` contra las APIs REST en vez del SDK completo, y escritura con `valueInputOption=RAW` para que Google no interprete fórmulas.

## 2026-10-15 (crm, CI) — `LECCIONES-APRENDIDAS.md` L-092
- El CI de GitHub se ejecutó por primera vez: estaba en rojo por el socket de PostgreSQL (L-092); corregido, quedó en verde (backend, panel, e2e e imágenes de Docker). El `docker compose up` sigue sin ejecutarse.

## 2026-10-15 (crm, motor + API + panel + despliegue) — `LECCIONES-APRENDIDAS.md` L-087 a L-091
- Del bloque de integración completa (motor conversacional multinegocio, API con sesiones, panel React, 524 pruebas de backend, 64 unitarias y 16 en navegador real): los registros de `httpx` filtran secretos en las URL (L-087), jsdom no detecta lo que rompe en un navegador real (L-088), el control de origen/CSRF detrás de un proxy HTTPS (L-089), el doble de prueba solo reemplaza la salida (L-090) y la validación de seguridad que solo avisa (L-091).
- Primera vez que se prueba en este equipo: Playwright con Edge (`channel: "msedge"`) contra un backend real; funcionó sin instalar navegadores. Docker/Caddy/CI quedaron escritos y **no ejecutados** (no hay Docker): ver L-068.
- Detalle del proyecto: `Lecciones del bot.md` en la raíz del repositorio del bot.

## 2026-10-15 (crm) — `01-fundamentos/LECCIONES-APRENDIDAS.md` L-120 a L-123
- Del bloque "CRM unificado, etapa 1" (esquema multinegocio en PostgreSQL con Alembic, configuración por canal, 130 tests): una carrera se reproduce con barrera y no con pausa (L-120), SQLite+SQLAlchemy con savepoints y claves foráneas (L-121), base de tests clonada de una plantilla migrada (L-122) y restricciones con nombre para que funcione el `downgrade` (L-123). Se agregó un "Se repitió" a L-054 (heredoc).
- Recetas ya probadas contra PostgreSQL 18.4 real en este bloque: claves foráneas compuestas `(negocio_id, id)` como aislamiento entre inquilinos (la base rechaza el dato aunque falle el filtro de la aplicación), índices únicos parciales, `config_version = config_version + 1` atómico frente a leer y escribir desde Python, secretos AES-GCM ligados a su contexto.

## 2026-10-09 (portafolio) — `09-diseno-visual/06-lecciones-portafolio.md`
- Lecciones de diseño de la sesión del portafolio Enterprise: mazo de cartas (carrusel apilado), «más chico» no es «más angosto», mobile first con ilustración reducida, no repetir elementos entre secciones, y cuándo no usar «Naranja señal».
- Deslizar con dedo real, lector de pantalla y axe quedan sin probar (anotado en el documento).

## 2026-10-09 (frontend-slides) — `09-diseno-visual/05-presentaciones-html-frontend-slides.md`
- Analizado el artículo de Webreactiva y contrastado con el repo `zarazhangrui/frontend-slides` (MIT; leídos `SKILL.md` y `viewport-base.css`). Veredicto: útil pero secundario; no instalado (skill de terceros con scripts).
- El artículo está desactualizado (el repo usa escenario fijo 1920×1080 escalado, exporta PDF y despliega a Vercel). Se documentan ideas transferibles: elegir con 3 variantes reales, anti-«AI slop» con variación forzada, `-clamp()` se ignora en silencio, no usar `display` para alternar vistas, no filtrar texto de proceso a la salida.
- No se probó generando un deck.

## 2026-10-09 (recursos frontend) — Dos documentos nuevos en `09-diseno-visual/`
- Analizados `yurimutti/recursos-frontend`, `vanessamarely/recursos-frontend` y `requestly/awesome-frontend-resources` (clonados y leídos completos).
- `03-recursos-visuales-curados.md`: íconos, tipografía, color/contraste, CSS, ilustraciones, imágenes, prototipado, inspiración, rendimiento y bibliotecas JS, con reglas de uso (licencia, un solo set de íconos, autoalojar fuentes, contraste) y qué evitar.
- `04-recursos-aprendizaje-frontend.md`: referencias canónicas, rutas, práctica, libros, canales en español, y valoración de cada repo.
- Enlaces probados con script (182): 403/401 = bloqueo a bots (vivos); se quitaron commercecream.com, acefrontend.com y free-css.com (no resuelven) y se corrigieron cssmatic y drawkit. Lo obsoleto marcado con ⚠ sale de conocimiento general. Algunos recursos "agregados" (Phosphor, Fontsource, Penpot, Picsum, etc.) no estaban en los repos y se identifican como tales.

## 2026-10-07 (orden de lecciones) — Numeración sin repetidos
- Choque de numeración entre sesiones (L-069 a L-071 usados dos veces; L-054 con "refuerzos" como entradas aparte): las de diseño visual pasaron a L-075 a L-077 (ya citadas así en los documentos), los dos refuerzos de L-054 se plegaron dentro de L-054 como "Se repitió" y de L-069 en adelante las lecciones quedaron en orden numérico.
- Nuevo `herramientas/verificar-lecciones.py`: siguiente número libre, repetidos y referencias `L-nnn` rotas (hoy: 53 lecciones, L-001 a L-078, sin problemas). Regla de numeración en el encabezado de `LECCIONES-APRENDIDAS.md` y en el README.

## 2026-10-07 (diseño visual) — Nueva carpeta `09-diseno-visual/`
- Investigación de los artículos de Superdesign y del skill `frontend-design` instalado → `01-diseno-sin-aspecto-generico.md`
  (causas, herramientas, reglas, bucle de captura, prompt modelo, lista de verificación).
- Sistema de marca personal «Naranja señal» (sobrio y técnico, acento naranja sobre blanco/gris, para apps de gestión):
  `02-sistema-naranja-senal.md`, `tokens.css`, `muestra.html` (verificada en claro/oscuro, escritorio/móvil con Edge headless),
  `CLAUDE-diseno.md.plantilla` para pegar en cada proyecto.
- Lecciones L-075 (contraste del color de marca) y L-076 (captura móvil headless). Playwright falló (falta Chrome): ver `HERRAMIENTAS-Y-PLUGINS.md`.
- Prueba real en la pantalla Cocina del restaurante (probada y luego revertida: el repo del restaurante es solo de lectura; el ejemplo quedó en `09-diseno-visual/ejemplo-cocina/`): documentada en `02-sistema-naranja-senal.md`; lección L-077 (renumeradas: L-069 a L-071 ya las usaba otra sesión).
- Superdesign no se instaló (opcional, de pago); el sistema está validado solo en la muestra, aún no en un proyecto real.

## 2026-10-07 (laboratorios) — Plugins documentados y Lab 1
- Nuevo `01-fundamentos/HERRAMIENTAS-Y-PLUGINS.md`: inventario de plugins/skills instalados y cuándo usar cada uno por fase; enlazado desde README, guía y prompt inicial.
- Nueva carpeta `08-laboratorios/` con cuatro laboratorios (58 tests propios verdes): Lab 1 PostgreSQL 18 real y concurrencia (12), Lab 2 C# / .NET 8 por capas (13),
  Lab 3 respaldo/restauración y pipeline local (5; GitHub Actions y Docker escritos pero NO ejecutados), Lab 4 frontend e2e + axe + seguridad básica (28).
- Lecciones nuevas L-060 a L-073. Corregido el ejemplo numérico del prompt inicial ($3.376,35, no $3.375,35; L-063).
- Documentos marcados "validado en laboratorio": `03-base-de-datos/02` y `02-arquitectura/02` (solo C#).

## 2026-10-07 (noche, 2) — Contraste y accesibilidad ampliada
- Agustín subió `frontend/contraste` (AT-36 cerrado: contraste AA en toda la app); verificado (890 tests, build, 18 e2e dos veces).
- `chore/cierre-at36`: axe cubre también Cocina y las 8 pantallas de `/admin` (36 e2e, dos corridas verdes). Hallazgo AT-38: `<select>`
  sin etiqueta (Caja, Historial) y zonas con scroll no enfocables en móvil. Ramas apiladas: seis.
- Lección de proceso: la revisión manual del frontend (0 violaciones de contraste) no protegía las demás reglas ni las demás
  pantallas; ampliar la prueba automática encontró problemas nuevos (misma idea de L-059: lo que no se mide automáticamente se pierde).

## 2026-10-07 (noche) — Integración del frontend y cadena de ramas
- Agustín subió `frontend/ajustes-api` sobre `chore/calidad-pruebas`; se verificó (tsc, eslint, 889 tests, build, 18 e2e) antes de aceptarla.
- `chore/ajustes-finales` (commit `9c66cc3`): `release/` ignorado en ESLint, un solo formateador de pesos (`src/utils/dinero.ts`),
  contrato de Inventario sin el caso pendiente, `src/utils` en la zona de frontend. 890 tests.
- Cadena apilada `fix/revision-pr1` → `chore/calidad-pruebas` → `frontend/ajustes-api` → `chore/ajustes-finales`; se mezcla con
  merge commit (no squash). Regla de git para equipos con ramas apiladas: comprobar cada PR con `git merge-tree` y mezclar toda la cadena en una sesión.

## 2026-10-07 (tarde) — Plan de pruebas aplicado al proyecto de referencia
- Rama `chore/calidad-pruebas`, commit `af22d6d`, subida a GitHub con la unión `2d248da` que incorpora el commit `f3b1535` de Agus: tests rápidos/integración, cobertura con umbral
  (95,2 % líneas), CI escrito (no ejecutado en GitHub), e2e Playwright en escritorio y móvil (18 verdes), axe, propiedades
  (`fast-check`), mutación (Stryker, línea base 84,3 %), contrato de pantallas (24 tests). Suite de Vitest: 837 verdes.
- Hallazgos: AT-36 (accesibilidad del frontend), AT-37 (25 vulnerabilidades de dependencias, sin tocar); el contrato dejó
  explícito el pendiente de Inventario.
- Lecciones: L-059 (un test que pasa a la primera hay que romperlo; bordes exactos) y refuerzo de L-054 (el shell se come barras invertidas).
- Guía Fase 4 ampliada; `06-pruebas/02` con el estado aplicado; `05-.../codigo/pruebas/` con el código de ejemplo.

## 2026-10-07 — Pruebas, grafos y fuente única
- `06-pruebas/`: TESTING.md descargado (sin modificar) + contraste con los 799 tests del proyecto (medidos con
  `npx vitest run`: 21 archivos, todos verdes, 68 s), tensiones resueltas, recetas de pruebas de datos y plan de mejora
  (cobertura, e2e, CI y mutation testing no existen aún en el proyecto).
- `02-arquitectura/CLAUDE-arquitectura-base.md` reemplazado por `CLAUDE_1.md` (diferencia: §7 apunta a TESTING.md).
- `07-grafos/`: informes y grafos de graphify copiados (proyecto y lecciones, foto del 2026-10-06).
- Fuente única: `D:\BaseConocimiento\`. El `CLAUDE.md` global manda leerla al iniciar proyectos; `~/.claude/conocimiento/`
  quedó con avisos de mudanza. `SINCRONIZAR.md` reescrito.

## 2026-10-07 — Creación
- Estructura inicial (`01` a `05`).
- Copiados: lecciones L-001…L-058, guía de 7 fases, CLAUDE.md de arquitectura descargado (sin modificar), documentación
  y código de referencia del proyecto restaurante-san-andres (commit `b282e3c`).
- Nuevos: elección de base de datos, transacciones y atomicidad, ABM robusto, esquema/migraciones/respaldos,
  arquitectura backend por tecnología (C#, TypeScript, Python, Java, Go), diseño de API y seguridad, plantillas.
- Pendiente: validar con pruebas reales las recetas de PostgreSQL/SQL Server/MySQL y de otros lenguajes (ver README, "Brechas").
