# Herramientas, plugins y skills disponibles: cuándo usar cada uno

Inventario real de lo instalado en Claude Code (verificado el 2026-10-07 en Windows y **revisado el 2026-11-04 en Linux** con la lista
de skills y servidores de la sesión). **Regla general:** si una tarea cae en la columna "Usar cuando", usar la herramienta *antes* de
improvisar; si no hay herramienta, seguir esta base de conocimiento. Las herramientas complementan las guías, no las reemplazan:
las reglas del proyecto (`CLAUDE.md`, `TESTING.md`) siguen mandando.

## 0. Estado por equipo (dos PC: Windows y Linux)

**Windows, cuenta nueva de Claude (2026-12-06).** Instalados con `claude plugin install <nombre>@<marketplace> --scope user`:

| Origen | Plugins |
|---|---|
| `claude-plugins-official` | `frontend-design`, `feature-dev`, `playwright`, `context7`, `typescript-lsp`, `pyright-lsp`, `csharp-lsp`, `pr-review-toolkit`, `security-guidance`, `commit-commands`, `hookify`, `superdesign` |
| `knowledge-work-plugins` (Anthropic) | `engineering`, `data` |
| Comunidad (revisados antes de instalar) | `quick-gate-python`, `token-saver`, `token-usage` (directorio de Anthropic) |
| Sincronizados desde claude.ai | `code-review`, `typescript-native-lsp` |

- Los LSP necesitan su servidor: `npm i -g typescript-language-server typescript pyright` y
  `dotnet tool install -g csharp-ls --version 0.15.0` (la última que corre con el SDK .NET 8; la actual falla con «DotnetToolSettings.xml no se encontró»).
- `token-usage`: su hook `Stop` incluye un puente que envía el texto de cada turno a un servidor si se configura un
  destino; está inactivo por defecto y además se fuerza apagado con `"env": {"WIZZO_ACTIVITY_BRIDGE": "0"}` en `settings.json`.
- **`karellen-lsp-mcp` no funciona en Windows:** su daemon usa `asyncio.start_unix_server`, que no existe en Windows
  (comprobado; el README dice lo contrario). Instalado y **deshabilitado** (las dos copias, la del directorio y la sincronizada); sirve en Linux.
- Skill propia `backend-audit-testing`: copiada de `D:\Proyecto\Skills de testing\` a `~/.claude/skills/`.
- Agentes: los 15 de §5. Desde el 2026-12-09 su fuente es `herramientas/agentes/` de la base (plantillas con `{BC}` y
  otros marcadores) y se instalan con `python3 -I herramientas/instalar-agentes.py`, que pone las rutas de la PC
  donde corre. Ver §5.
- Herramientas del sistema ya presentes: Node 24, Python 3.14, .NET SDK 8, Java 21, Docker, `gh` autenticado, Chromium de Playwright.

**Linux, igualado con Windows (2026-12-06).** Ya venían sincronizados desde claude.ai: `code-review`, `feature-dev`,
`frontend-design`, `playwright`, `engineering`, `data`, `quick-gate-python`, `token-saver`, `token-usage`,
`karellen-lsp-mcp`, `typescript-native-lsp`. Instalados con `claude plugin install <nombre>@claude-plugins-official --scope user`:
`context7`, `typescript-lsp`, `pyright-lsp`, `pr-review-toolkit`, `security-guidance`, `commit-commands`,
`hookify`, `superdesign`. **Sin C#** (decisión del usuario: .NET es pesado para este equipo; C# se desarrolla en Windows),
así que tampoco `csharp-lsp` ni el SDK .NET.

- LSP: `npm i -g typescript-language-server typescript pyright` (quedan en el Node de nvm, v26).
- `karellen-lsp-mcp` (sí funciona en Linux) no arrancaba: «Executable not found in $PATH». El plugin solo trae la
  configuración; el ejecutable es el paquete de PyPI. Instalado en un venv propio (Ubuntu bloquea `pip install --user`,
  PEP 668): `python3 -m venv ~/.local/share/venvs/karellen-lsp-mcp && …/bin/pip install karellen-lsp-mcp` y enlace en
  `~/.local/bin/karellen-lsp-mcp`.
- `token-usage`: el mismo `"env": {"WIZZO_ACTIVITY_BRIDGE": "0"}` en `~/.claude/settings.json`.
- Docker y Java no están en este equipo.
- **Pendiente:** los 14 agentes de §5 y la skill `backend-audit-testing` existen solo en Windows: para que viajen, copiarlos a
  `herramientas/agentes/` y `herramientas/skills/` de esta base y enlazarlos aquí.
- Ver también `10-entornos/linux.md`.

## 1. Por fase de la guía (`GUIA-APP-ROBUSTA.md`)

| Fase | Herramienta | Usar cuando |
|---|---|---|
| 0 Entender | `engineering:architecture` | Hay 2–3 opciones técnicas (motor de BD, stack, cola): produce el ADR |
| 0–1 Diseño | `engineering:system-design` | Definir servicios, API y modelo de datos de algo nuevo |
| 0–6 Contexto | `graphify` (`/graphify`) | Preguntas sobre un código o carpeta grande; existe `graphify-out/` o `07-grafos/` |
| 2–3 Funcionalidad | `feature-dev:feature-dev` (+ agentes `code-explorer`, `code-architect`) | Agregar una funcionalidad a un proyecto existente: entender el código, diseñar y construir por pasos |
| 3 Código C/C++/Java/Kotlin/Python/Rust | `karellen-lsp-mcp:lsp-register` / `lsp-investigate` | Rastrear referencias, jerarquías de llamadas, impacto de un cambio sin leer archivos enteros |
| 3 TypeScript | plugin `typescript-native-lsp` | Navegación y diagnósticos de tipos en TS |
| 4 Pruebas | `engineering:testing-strategy` | Diseñar el plan de pruebas de un módulo nuevo (qué capa prueba qué) |
| 4 Pruebas | `anthropic-skills:backend-audit-testing` | Auditar/probar un backend existente por capas: reglas, API, BD, concurrencia, seguridad |
| 4 Pruebas e2e | plugin `playwright` (`browser_*`) | Recorrer la app real, capturas, consola, red, accesibilidad; verificar a mano lo que el e2e aún no cubre |
| 4 Calidad Python | `quick-gate-python:quick-gate-python` | Compuerta determinista Ruff + Pyright + pytest antes de entregar un proyecto Python |
| 5 Revisión | `code-review:code-review` / `engineering:code-review` | Antes de abrir un PR o cerrar un bloque: bugs, seguridad, rendimiento |
| 5 Seguridad | `security-review` | Revisión de seguridad de los cambios de la rama (obligatoria antes de entregar) |
| 5 Limpieza | `simplify`, `engineering:tech-debt` | Reducir duplicación y priorizar deuda técnica |
| 5 UI | `frontend-design:frontend-design`, `dataviz` | Pantallas nuevas y gráficos/dashboards (colores accesibles, jerarquía) |
| 3/5 UI (marca propia) | `09-diseno-visual/` + `frontend-design` | Toda pantalla nueva: tokens «Naranja señal», plantilla de CLAUDE.md, captura de verificación. **Playwright:** en Windows falló por falta de Chrome; en Linux (2026-11-04) el servidor no conecta porque nvm solo se carga en shells interactivos (L-085). Node 26 LTS y Chromium de Playwright ya están instalados; falta cargar nvm desde `~/.profile` (`10-entornos/linux.md` §1). La CLI (`npx playwright screenshot`) funciona. Superdesign (`/superdesign`) no está instalado: opcional |
| 6 Entrega | `engineering:deploy-checklist` | Antes de desplegar: migraciones, CI, aprobaciones, plan de reversión |
| 6 Documentación | `engineering:documentation`, `init` | README, runbooks, onboarding; generar el `CLAUDE.md` de un repo existente |
| Producción | `engineering:incident-response`, `engineering:debug` | Caída o falla en producción; error sin causa obvia (reproducir → aislar → arreglar) |
| Cierre | `engineering:standup` | Resumen de lo hecho (commits, PRs) para el equipo |

## 2. Soporte de la propia sesión

| Herramienta | Usar cuando |
|---|---|
| `token-usage:report` y herramientas `session_cost`, `insights`, `top_consumers`, `history` | Saber cuánto costó una sesión o un laboratorio, detectar gasto anómalo. **Probado el 2026-10-07:** `session_cost` funciona y devuelve costo estimado por actividad |
| `token-saver:*` | Sesiones largas: snapshot de la conversación y archivo de Q&A por concepto |
| `loop`, `schedule` | Tareas repetidas o programadas (p. ej. revisar el CI cada N minutos, mutación semanal) |
| `fewer-permission-prompts`, `update-config` | Reducir confirmaciones; hooks y permisos en `settings.json` |
| `claude-api` | El proyecto usa la API de Claude/Anthropic: leerla **antes** de abrir el archivo |
| `anthropic-skills:docx / pdf / xlsx / pptx` | El entregable es un archivo Word, PDF, Excel o PowerPoint |
| Agente `Explore` | Búsquedas amplias en muchos archivos cuando solo se necesita la conclusión |
| Artifacts (`Artifact`) | Publicar una página privada en claude.ai (informe, tablero, muestra de diseño) para mirarla o compartirla; p. ej. `muestra.html` o un informe de auditoría |
| Claude Docs (conector) | Documentos editables y comentables (plan, especificación, notas de reunión) en lugar de un `.md` suelto cuando otros los van a leer |

## 3. Conectores que requieren autenticación (no usables hasta que el usuario los conecte)

Context7 (documentación actualizada de librerías), Atlassian/Jira, Linear, Notion, Slack, Datadog y Google Drive.
**Context7 es el más valioso para esta base:** permite verificar la API vigente de una librería antes de escribir
código contra ella (evita recetas obsoletas). Pedir al usuario que lo conecte la primera vez que haga falta.
Datadog sería la pieza de monitoreo en producción (brecha conocida del README).

## 4. Reglas de uso

1. **Elegir por la tarea, no por costumbre.** Una corrección de una línea no necesita `feature-dev`; una funcionalidad con
   transacciones y permisos sí necesita revisión (`code-review` + `security-review`).
2. **Obligatorias antes de entregar:** `security-review` y `code-review` sobre la rama (Fase 5), con la salida a la vista.
3. **Verificar que la herramienta funciona** antes de depender de ella (`karellen-lsp-mcp` falló al conectar el 2026-10-07 y otra vez el
   2026-11-04, ejecutable no encontrado; `playwright` y el conector `definite` tampoco conectaron el 2026-11-04: si una herramienta falla, decirlo y seguir con alternativa: leer código y `Grep`).
4. **Subagentes solo si hace falta:** cada uno arranca sin contexto; usarlos para revisiones independientes o búsquedas
   amplias, no para trabajo que cabe en la conversación.
5. **Lo que una herramienta descubre y cuesta corregir a mano → lección** en `LECCIONES-APRENDIDAS.md`.
6. Este inventario cambia: al instalar o quitar un plugin, actualizar esta tabla y anotarlo en `CHANGELOG.md`.

## 5. Agentes propios (`C:\Users\Jose\.claude\agents\`, creados el 2026-10-19)

Inspirados en la idea del repo ECC (affaan-m/ECC): un agente por función, con prompt especializado. No se copió código
de ECC; cada agente lee esta carpeta en el momento de ejecutarse, así que las reglas siguen en un solo lugar.

| Agente | Usar cuando | Modifica archivos |
|---|---|---|
| `planificador` | Antes de codificar una funcionalidad o proyecto nuevo (Fase 0–1): plan por fases con criterio de terminado | No |
| `revisor-lecciones` | Al cerrar un bloque: revisa el diff contra `LECCIONES-APRENDIDAS.md` y cita la L-xxx violada | No |
| `revisor-seguridad-api` | Al cerrar rutas, autenticación o permisos (`02-arquitectura/03`) | No |
| `revisor-base-datos` | Al tocar esquema, migraciones, transacciones o ABM (`03-base-de-datos/`) | No |
| `guia-tdd` | Funcionalidad nueva con pruebas primero, o auditoría de pruebas existentes (`06-pruebas/`) | Sí |
| `cazador-fallos-silenciosos` | Código que maneja errores o integra servicios: `catch` vacíos, resultados sin verificar | No |
| `revisor-lenguaje` | Al terminar cambios en Python, TypeScript/React, C#, Java/Kotlin o Go (`02-arquitectura/02`) | No |
| `analizador-pruebas` | Antes de entregar: cruza el diff con las pruebas y marca huecos por gravedad | No |
| `minero-especificaciones` | Antes de auditar o tocar código heredado: extrae reglas, estados, permisos y flujos con evidencia | No (guarda solo si se pide) |
| `evaluador-agentes` | Tras crear o cambiar un agente: lo prueba contra defectos conocidos y mide aciertos y falsos positivos | No |
| `resolvedor-build` | El build, el tipado o el linter no pasan: arregla con el cambio mínimo, sin borrar cachés sin permiso | Sí |
| `limpiador-refactor` | Al cerrar cada funcionalidad: mide responsabilidades con los umbrales de `02-arquitectura/04`; propone, aplica solo si se pide | Solo si se pide |
| `actualizador-docs` | Al cerrar un bloque: sincroniza la documentación y prepara la lección | Sí (solo documentos) |
| `ejecutor-e2e` | Al cerrar pantallas o flujos: escenarios Playwright en escritorio y móvil, con base descartable | Sí (pruebas) |
| `auditor-calculos-financieros` | Al tocar o entregar cálculos de dinero: expensas, prorrateo, pronto pago/recargo, intereses, imputación, alquileres e índices (ICL, IPC). Recalcula con `Decimal` y compara con el sistema | No |

**Dónde viven (desde 2026-12-09):** la fuente de los 15 agentes es `herramientas/agentes/` de esta base, con marcadores
en lugar de rutas (`{BC}` = carpeta de la base, `{PENDIENTES}` = archivo de lecciones pendientes de la PC, etc.).
- Instalar o actualizar en una PC: `python3 -I herramientas/instalar-agentes.py` (copia, no enlace: sirve igual en
  Windows sin permisos de administrador).
- Después de cada `git pull` de la base: `python3 -I herramientas/instalar-agentes.py --diferencias`; si informa algo,
  instalar.
- Para cambiar un agente: editar la plantilla en la base e instalar; si se editó el instalado,
  `--importar <nombre>` lo devuelve a la base con los marcadores. Un agente que solo existe en una PC aparece como
  «solo instalado».
- Antes (hasta 2026-12-09) los agentes estaban copiados a mano en cada PC y la copia del auditor tenía fija la ruta de
  Linux, así que en Windows apuntaba a una carpeta inexistente.

**Primera prueba (Consorcio, rama `refactor/politica-de-ajuste`, commit `eb2735e`, 2026-11-10):** 36 controles
recalculados con `Fraction`/`Decimal` coincidieron con el motor, 205 tests del cálculo verdes y un PDF de 14 páginas
para el cliente. Hallazgo alto **comprobado a mano en el código**: `devengar.py` corta con `capital <= 0` y el recargo y
los intereses impagos dejan de generar interés cuando el capital está pago ($ 182,70 el mes siguiente en el ejemplo;
$ 2.339,98 en 11 meses). También comprobado: el redondeo «para arriba al peso» se aplica sobre el valor ya redondeado al
centavo (−$ 1 en ~0,5 % de los importes). Más tres hallazgos de documentación y cinco riesgos legales cuantificados
(anatocismo, imputación). Ningún falso positivo visto entre lo comprobado. Ajustes al prompt tras la prueba: rutas y
reglas superadas, rama y commit en el informe, techo sobre el valor exacto, salidas tempranas del cálculo de mora,
flujos con base solo vía los tests del proyecto, permiso explícito para escribir el PDF en el proyecto.

**Estado:** los 14 están creados. **6 probados el 2026-10-19** sobre un caso aislado con 12 defectos sembrados (un handler
de cobro en TypeScript con: clave en el código, precio decidido por el cliente, dinero con decimales, doble cobro, escrituras
sin transacción, `await` faltante, borrado sin permiso, `pedido` nulo, fecha `ahora − días`, `catch` que devuelve `[]`, prueba
sin aserciones y entrada sin validar). Los otros 8 siguen **sin probar** (necesitan un proyecto real o ejecutar código).
Complementan, no reemplazan, a `code-review` y `security-review` (obligatorias antes de entregar, regla 2).

| Agente | Defectos detectados | Falsos positivos | Aporte propio |
|---|---|---|---|
| `revisor-lecciones` | 12 de 12 | Ninguno claro | Cita la L-xxx de cada uno; único que relacionó la fecha con L-003 |
| `revisor-base-datos` | 12 de 12 (la fecha, a medias) | «ABM incompleto» (ruido) | Stock negativo, índices, paginación, baja lógica |
| `revisor-lenguaje` | 12 de 12 | Ninguno | Falta `strict`, ESLint, zod, tipos `any`; lógica dentro del handler |
| `revisor-seguridad-api` | 11 de 12 (no marca la fecha, correcto) | Ninguno | No copió el secreto; entrada sin esquema, CSRF y auditoría |
| `cazador-fallos-silenciosos` | 11 de 12 (no marca la fecha, correcto) | Ninguno | Separa «confirmado» de «a confirmar» |
| `analizador-pruebas` | Tabla de huecos + 15 casos | Ninguno | Casos concretos (entrada → esperado) |

**Conclusiones:**
- Con defectos obvios y sembrados, los 6 aciertan lo central y se **solapan mucho**: el valor de cada uno está en el enfoque
  y en citar el documento correcto, no en encontrar cosas distintas. Un caso con defectos obvios no demuestra que detecten
  defectos sutiles: falta probarlos sobre código real.
- La prueba se hizo con subagentes genéricos que leen el archivo del agente (los agentes recién creados no se registran
  hasta reiniciar la sesión), sin aplicar sus restricciones de herramientas.
- **Ajustes hechos tras la prueba:** `revisor-seguridad-api` y `analizador-pruebas` omitieron leer un documento obligatorio
  (ahora lo exigen y piden declararlo si no se pudo); `cazador-fallos-silenciosos` marcó como «media» una carrera y un borrado
  sin permiso (ahora tiene criterio de gravedad); `revisor-lecciones` no marcó la falta de enteros en centavos (ahora lo pide).
- Para ahorrar tokens basta usar 2 o 3 a la vez: `revisor-lecciones` + el de la especialidad del cambio + `analizador-pruebas`.

**Prueba sobre código real (Gestion-canchas, 2026-10-19):** se corrieron 6 agentes de solo lectura sobre `main` completo (C#/.NET + React,
sin diff): `revisor-lecciones`, `revisor-seguridad-api`, `revisor-base-datos`, `cazador-fallos-silenciosos`, `analizador-pruebas` y
`limpiador-refactor`. Los tres hallazgos que se comprobaron a mano resultaron ciertos; no se vio ningún falso positivo (el resto sigue sin
comprobar). Resultado y lista completa: `Gestion-canchas/docs/revision-con-agentes-2026-10-19.md`.
- **Con código real el solapamiento es bajo** (5 hallazgos en dos agentes): aquí valió la pena correr los seis, a diferencia del caso sembrado.
- **Aportes que solo dio uno:** `revisor-lecciones` halló que una lección decía «corregido» y el código no (L-113); `revisor-seguridad-api`
  un 500 por fecha fuera de rango y la denegación de servicio por bloqueo de cuenta; `cazador-fallos-silenciosos` los errores tragados del
  frontend; `analizador-pruebas` un test que prometía más de lo que verificaba; `revisor-base-datos` las carreras de dinero.
- **Límite repetido:** ninguno leyó todos los documentos obligatorios (uno no leyó las lecciones, otro solo una parte de lecciones y guía);
  declararlo funcionó, pero hay que endurecer esa instrucción en los prompts. Dos dejaron zonas sin auditar (Aplicación/endpoints y el frontend).
- **Un hallazgo no se corrige sin verlo:** se comprobó cada uno en el código y se escribió la prueba roja antes de arreglarlo (para las
  correcciones de backend se demostró retirando temporalmente el arreglo con `git stash` de los archivos fuente).

**Revisión de seguridad de los agentes de ECC (2026-10-19, leídos en crudo, sin clonar):** `silent-failure-hunter`,
`pr-test-analyzer`, `spec-miner`, `refactor-cleaner`, `build-error-resolver` y `security-reviewer` no contienen URLs, envío
de datos a terceros ni instrucciones ocultas. Riesgos observados, no maliciosos: `npx`/`npm` que descargan paquetes, un
`rm -rf` de recuperación en el de builds, `Bash` sin límites en varios y un bloque «Prompt Defense Baseline» ajeno a la
función del agente. En los agentes propios se evitó o se pide confirmación para cada uno. El resto de los 71 agentes
**no se revisó**.

## 6. Ideas del repo ECC: qué se incorporó y qué sigue pendiente

**Incorporadas el 2026-10-19 como agentes propios (sección 5):** revisor por lenguaje, resolvedor de builds, analizador de
pruebas, limpieza/refactor, actualizador de docs, e2e, minero de especificaciones y evaluador de agentes. **Siguen pendientes:**
aprendizaje continuo/«Memory Vault» automático, AgentShield, `type-design-analyzer`, `comment-analyzer` y los agentes de
dominio (healthcare, redes, SEO, marketing), que hoy no aplican. La tabla de abajo conserva el análisis original.

Fuente: README, lista de `agents/` y 6 agentes leídos en crudo (2026-10-19). No se clonó ni se instaló; la tabla es un
análisis de ideas, no una receta validada. **No instalar ECC completo**: trae 311 skills
y 71 agentes que se solaparían con esta base, y sus hooks ejecutan código en la máquina (ver seguridad abajo).

| Idea de ECC | Qué aportaría a esta base | Cómo adaptarla sin instalarlo |
|---|---|---|
| Agentes por lenguaje (`python-`, `typescript-`, `react-`, `java-`, `csharp-reviewer`) | Revisión con reglas propias de cada lenguaje | Un solo agente `revisor-lenguaje` que lea `02-arquitectura/02-backend-por-tecnologia.md` |
| Resolvedores de build (`build-error-resolver`, `*-build-resolver`) | Arreglar errores de compilación con cambios mínimos | Agente `resolvedor-build` con la regla «cambio mínimo, no refactorizar» |
| `silent-failure-hunter`, `pr-test-analyzer`, `type-design-analyzer`, `comment-analyzer` | Fallos silenciosos (ya adaptado), huecos de cobertura, diseño de tipos y comentarios desactualizados | `pr-test-analyzer` es el siguiente candidato (cruza el diff con `06-pruebas/02`) |
| `refactor-cleaner`, `code-simplifier` | Código muerto y simplificación, alineado con `02-arquitectura/04-revision-de-responsabilidades.md` | Agente con los umbrales medibles de ese documento |
| `doc-updater`, `docs-lookup` | Mantener documentación al día; consultar API vigente | `doc-updater` propio; para `docs-lookup` ya existe Context7 (sección 3) |
| `e2e-runner` | Pruebas e2e: brecha conocida (README, «Brechas») | Agente que use Playwright y la receta de `08-laboratorios/` |
| `spec-miner` | Extraer especificación de código existente (útil al auditar proyectos heredados) | Agente de solo lectura previo a `backend-audit-testing` |
| Aprendizaje continuo / «Memory Vault» | Convertir correcciones repetidas en reglas automáticamente | Ya cubierto a mano por el cierre de bloque → lección. Automatizarlo con un hook propio es una opción; ECC advierte que su memoria es contexto **no revisado**, no política |
| AgentShield (escáner de prompts, hooks, MCP y permisos) | Auditar la configuración de Claude Code | Evaluar solo tras revisar su código; mientras tanto, `security-review` y revisión manual de hooks |
| Evaluación de agentes (`agent-evaluator`, `harness-optimizer`) | Medir si un agente mejora los resultados | Probar cada agente propio contra defectos conocidos y registrar el resultado |

**Cautelas (según su propio README):** instalar solo desde canales oficiales (hay copias con malware); `/astra-review`
envía el diff a OpenAI; algunos comandos `multi-*` requieren un runtime externo; soporte de Windows nativo limitado; el
fijado de versión de `npx` no es una auditoría. Si algún día se instala algo, hacerlo en un proyecto sin datos sensibles
y revisar antes los `postinstall` y los hooks.

## 7. Claude-Mem, GSD y BMAD: evaluados y no adoptados (2026-12-12)

Se leyeron su documentación y reseñas. No se instaló ninguno. **Conclusión:** los tres resuelven algo que esta base ya
cubre a mano: memoria en `LECCIONES-APRENDIDAS.md` y el `HISTORIAL.md` de cada proyecto; planificación en el agente
`planificador` y en `decisiones.md`/`PENDIENTES.md`. Sumarlos dejaría dos fuentes de verdad.

| Herramienta | Qué es | Por qué no, por ahora |
|---|---|---|
| Claude-Mem (`thedotmack/claude-mem`) | Plugin con hooks que registra lo hecho en cada sesión, lo resume con un modelo chico y lo vuelve a cargar después | La memoria queda en cada PC (no viaja por GitHub como esta base); guarda todo lo leído, también credenciales de desarrollo y datos personales, salvo lo marcado con `<private>`; cada resumen es una llamada extra al modelo. Hay copias con enlaces a criptomonedas: solo la de thedotmack |
| GSD, «Get Shit Done» (`gsd-build/get-shit-done`) | Comandos que ordenan cada fase en discutir → planificar → ejecutar → verificar, con contexto limpio por tarea | Trae su propia carpeta de planificación (`.planning/`); ejecuta tareas en tandas sin parar, en contra de la regla de preguntar ante lo no definido y del cierre de bloque; hay señales de que el autor lo abandonó y muchas copias no oficiales |
| BMAD (`bmad-code-org/BMAD-METHOD`) | Agentes con roles de un equipo ágil (analista, PM, arquitecto, scrum master, dev, QA): requisitos → arquitectura → historias | Pensado para arrancar de cero o para equipos; en un proyecto con producto y arquitectura ya decididos repite trabajo |

**Ideas pendientes, para retomar si aparece el problema que resuelven:**
- *Contexto limpio por tarea (GSD):* en un bloque largo, mandar cada tarea grande a un agente nuevo con una consigna
  completa, en vez de hacerla en la conversación principal. Retomar si se repite que se pierde contexto a mitad de un
  bloque y el `HISTORIAL.md` no alcanza para retomar.
- *Ficha de contexto por bloque (BMAD):* el `planificador` ya entrega fases, archivos, criterio de terminado y
  lecciones aplicables. Solo faltaría guardar esa salida como archivo del bloque; retomar si se pierde un plan.

Si algún día se prueba alguno: en un proyecto descartable, sin datos reales ni credenciales, revisando antes sus hooks.
