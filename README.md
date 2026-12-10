# Base de conocimiento para desarrollar software robusto

Creada el 2026-10-07 a partir del proyecto **restaurante-san-andres** (auditoría de backend, 15 commits, 34 lecciones),
la guía de arquitectura descargada (`CLAUDE.md` de Descargas, en el equipo Windows anterior) e investigación sobre arquitectura backend, bases de datos y transacciones.

**Cómo se usa:** en un proyecto nuevo, copiar `04-plantillas/CLAUDE.md.plantilla` a la raíz como `CLAUDE.md`, copiar
`06-pruebas/01-TESTING-guia-tdd.md` como `TESTING.md` y pegar el prompt de `04-plantillas/PROMPT-INICIAL.md`.
Claude lee esta carpeta (el `CLAUDE.md` global, `~/.claude/CLAUDE.md`, lo ordena al iniciar un proyecto) y sigue las fases.

**Ubicación (dos equipos):** `D:\BaseConocimiento\` en Windows y `/home/jose/Escritorio/Proyectos/Baseconocimiento/Base-Conocimiento/` en Linux. Dentro de la base todo se cita por ruta relativa; las plantillas la citan como `BC/`; la ruta absoluta de cada equipo vive en su `~/.claude/CLAUDE.md` (ver `SINCRONIZAR.md`).

## Mapa

| Carpeta / archivo | Contenido | Cuándo leerlo |
|---|---|---|
| `01-fundamentos/REGLAS-ESENCIALES.md` | Una página con las reglas que no se negocian, cada una con sus lecciones y su documento fuente; orden de precedencia entre guías | **Siempre**, antes de escribir código |
| `01-fundamentos/LECCIONES-APRENDIDAS.md` | 114 lecciones: errores reales → reglas (L-001…L-139; índice por tema, numeración y verificador en su encabezado) | **Siempre**, antes de escribir código |
| `01-fundamentos/HERRAMIENTAS-Y-PLUGINS.md` | Plugins y skills instalados (graphify, feature-dev, code-review, security-review, engineering:*, playwright, LSP, token-usage…) y cuándo usar cada uno por fase | Al iniciar un proyecto y antes de revisar o entregar |
| `01-fundamentos/HIGIENE-DE-PROCEDENCIA.md` | Que lo subido no lleve marcas de la herramienta: atribución visible (`attribution`), Unicode invisible (escáner), rastro en el repo, **cómo limpiar un proyecto ya desarrollado** (incluida la historia de git) y por qué no se adoptó `watermarks-remover` | Fase 0 de todo proyecto, antes de cada `push` y al heredar un proyecto |
| `01-fundamentos/GUIA-APP-ROBUSTA.md` | Procedimiento en 7 fases con criterio de terminado | Al iniciar un proyecto y al cerrar cada fase |
| `02-arquitectura/CLAUDE-arquitectura-base.md` | Clean/Hexagonal, SOLID, GRASP, GoF, responsive, antipatrones. Es `CLAUDE_1.md` de Descargas; contenido sin modificar salvo una nota de precedencia al inicio (ante conflicto mandan la plantilla y YAGNI) | Al diseñar módulos y UI |
| `02-arquitectura/02-backend-por-tecnologia.md` | Estructura, librerías y errores típicos en C#, TypeScript, Python, Java y Go; cómo elegir stack | Al elegir tecnología o estructurar el backend |
| `02-arquitectura/03-diseno-de-api-y-seguridad.md` | REST, errores, autenticación, OWASP, observabilidad | Al diseñar rutas y seguridad |
| `02-arquitectura/04-revision-de-responsabilidades.md` | **Compuerta de diseño aparte de las pruebas**: 7 señales de exceso de responsabilidad, umbrales medibles, pruebas de arquitectura, recetas y checklist (L-101) | Al cerrar cada funcionalidad, antes de entregar y ante cualquier duda de diseño |
| `03-base-de-datos/01-eleccion-de-base-de-datos.md` | Qué motor para qué sistema (SQLite, PostgreSQL, MySQL, SQL Server, MongoDB, Redis…) + ADR | Fase 0 de todo proyecto con datos |
| `03-base-de-datos/02-transacciones-y-atomicidad.md` | ACID, aislamiento, escritura condicional, versión de fila, bloqueos, Outbox, idempotencia, reintentos | Al escribir cualquier operación que modifique datos |
| `03-base-de-datos/03-abm-robusto.md` | Alta, consulta, modificación y baja completos; auditoría; equivalentes por tecnología | Al construir cada ABM |
| `03-base-de-datos/04-esquema-migraciones-respaldos.md` | Modelado, tipos, índices, migraciones, respaldos, rendimiento, pruebas de datos | Al diseñar el esquema y al desplegar |
| `04-plantillas/` | `CLAUDE.md.plantilla`, `PROMPT-INICIAL.md`, ADR, documento de cambio, lección, matriz de permisos | Al empezar un proyecto o un cambio |
| `05-referencia-proyecto-san-andres/` | Código real verificado (transacciones, dinero, migraciones, auth, tests de concurrencia y matriz de permisos), documentos de auditoría y su CLAUDE.md | Como ejemplo concreto a imitar |
| `06-pruebas/01-TESTING-guia-tdd.md` | TESTING.md descargado, sin modificar: TDD, pirámide, dobles, F.I.R.S.T., antipatrones, checklist | Al escribir o revisar pruebas (la norma) |
| `06-pruebas/02-pruebas-del-proyecto-y-brechas.md` | Contraste de la norma con los 799 tests del proyecto, tensiones resueltas, recetas de pruebas de datos, plan de mejora | Al decidir qué probar y cómo |
| `08-laboratorios/` | Laboratorios que validan con código real lo que estaba solo investigado (PostgreSQL y concurrencia, C#, respaldos y pipeline local, frontend e2e y seguridad básica; 58 tests) | Para saber qué recetas están ya probadas |
| `09-diseno-visual/` | Cómo evitar UI genérica con Claude Code, sistema de marca personal «Naranja señal» (`tokens.css`, `muestra.html`, plantilla de `CLAUDE.md` de diseño), **recursos visuales curados** (íconos, fuentes, color, imágenes, con licencias y enlaces obsoletos marcados: `03`) y **recursos de aprendizaje/referencia frontend** (`04`) y notas sobre presentaciones HTML con el skill `frontend-slides` (`05`) y lecciones del portafolio (carrusel de cartas, mobile first: `06`) y la referencia de componentes y estilo oscuro editorial analizada de se7en.com.ar (`07`) y el **kit de marca ZainSoft** (logos, pie de página, enlaces y datos: `recursos-zainsoft/`) | Antes de crear o cambiar cualquier pantalla; `03` al elegir íconos, fuentes o imágenes |
| `10-entornos/` | Lo que depende del sistema operativo: reglas para código multiplataforma, `linux.md` (lo descubierto en la mudanza: nvm, Playwright, laboratorios re-ejecutados, defectos que Windows escondía) y `windows.md` (recetas del equipo anterior, conservadas) | Al cambiar de equipo, instalar herramientas o escribir scripts que lanzan procesos |
| `herramientas/verificar-lecciones.py` | Número provisorio para la próxima lección de esta PC, pendientes sin integrar, y detección de repetidos, pendientes mal formadas y referencias rotas | Antes y después de agregar una lección |
| `herramientas/integrar-lecciones.py` (+ `lecciones.py`, `test_lecciones.py`, 11 pruebas con dos PC simuladas) | Da número definitivo a las lecciones pendientes de esta PC, las pasa a LECCIONES y al índice, corrige citas (`--proyecto RUTA`) y sube con `--push` | Al subir la base |
| `herramientas/escanear-unicode-invisible.py` (+ `test_…py`, 9 pruebas) | Detecta y quita Unicode invisible o bidireccional (higiene de procedencia y *Trojan Source*) | Antes de cada `push` y al heredar código |
| `herramientas/agentes/` + `instalar-agentes.py` (+ `test_…py`, 5 pruebas) | Fuente de los 15 agentes de Claude Code (plantillas con `{BC}` y otros marcadores); el script los instala en `~/.claude/agents/` con las rutas de la PC, informa diferencias (`--diferencias`) e importa un agente editado en la PC (`--importar`) | Después de cada `git pull` de la base y al cambiar un agente |
| `herramientas/transcribir-video.py` | Baja un video (Instagram, YouTube…) o toma un archivo, y transcribe el audio en la PC con faster-whisper; `--cuadros N` guarda cuadros para leer el texto en pantalla. Requisitos en su encabezado | Cuando el material a revisar es un video |
| `07-grafos/` | Informes y grafos de graphify (proyecto: 876 nodos; lecciones: 49 nodos), **foto del 2026-10-06: no incluye L-059 en adelante ni los documentos posteriores** | Para navegar el proyecto/lecciones por relaciones |

## Orden de lectura sugerido para un proyecto nuevo

1. `01-fundamentos/REGLAS-ESENCIALES.md` y las lecciones del tema → 2. `01-fundamentos/GUIA-APP-ROBUSTA.md` (Fase 0) →
3. `03-base-de-datos/01` (elegir motor, ADR) → 4. `02-arquitectura/02` (elegir stack y estructura) →
5. `04-plantillas/CLAUDE.md.plantilla` → 6. por funcionalidad: `03-base-de-datos/02` y `03`, `02-arquitectura/03`.

## Qué cubre y qué no (honestidad sobre los límites)

**Sólido (probado en el proyecto de referencia):** dinero y cálculos, concurrencia en SQLite, transacciones, estados,
reversibilidad, autenticación y permisos, migraciones, pruebas de regresión y de integración contra el motor real.

**Documentado desde investigación y conocimiento general, aún NO probado en un proyecto propio:** arquitectura en
C#/Python/Java/Go, PostgreSQL/SQL Server/MySQL (niveles de aislamiento, bloqueos `FOR UPDATE`, `SKIP LOCKED`), Outbox,
idempotencia por clave, multi-tenant, concurrencia optimista con versión de fila. Son recetas correctas pero deben
validarse con un test contra el motor real la primera vez que se usen, y la lección resultante se agrega aquí.

**Brechas conocidas:**
- Diseño visual: «Naranja señal» validado solo en la muestra y en la pantalla Cocina (ejemplo en `09-diseno-visual/ejemplo-cocina/`, nada integrado en el repo); faltan logotipo, paleta de gráficos y probarlo en más pantallas.
- Lecciones de frontend, accesibilidad y pruebas de punta a punta (Playwright): casi inexistentes. El proyecto de
  referencia ya mide cobertura (95 %), tiene e2e en escritorio y móvil, axe, propiedades, mutación (84 %) y un CI escrito; **el CI aún no se ejecutó en GitHub** y el e2e no recorre las pantallas de Comandas/Cocina/Caja con clics (detalle en `06-pruebas/02`).
- Despliegue en la nube, contenedores, CI/CD, monitoreo en producción.
- Cumplimiento legal (facturación electrónica, protección de datos, pagos reales): depende del país y del cliente.
- Una sola fuente de lecciones (un proyecto, un stack): puede haber sesgo hacia Next.js + Prisma + SQLite.

## Mantenimiento

- **Dos PC y varias sesiones escriben en esta base.** Una lección nueva **no** se escribe en `LECCIONES-APRENDIDAS.md`:
  va en `01-fundamentos/lecciones-pendientes/windows.md` o `linux.md` (solo el de esta PC), con el número provisorio
  que da `python3 -I herramientas/verificar-lecciones.py` (`L-W<n>` / `L-L<n>`) y una línea `- Temas:`. Al subir,
  `python3 -I herramientas/integrar-lecciones.py --push` le da el número definitivo. Reglas completas en el
  encabezado de `LECCIONES-APRENDIDAS.md`. Antes de editar un archivo compartido (README, CHANGELOG), leerlo de
  nuevo: puede haber cambiado en disco. `CHANGELOG.md` y `RENUMERACIONES.md` se fusionan por unión en git
  (`.gitattributes`): si las dos PC agregan una entrada arriba, se conservan las dos.

- Al cerrar cada bloque de trabajo: toda corrección "a mano" → lección en el archivo de pendientes de esta PC
  (formato Error → Regla → Cómo verificarlo → Origen → Temas) y la concreta en el `docs/lecciones-aprendidas.md` del proyecto.
- Si una lección cambia el procedimiento, actualizar `GUIA-APP-ROBUSTA.md`.
- **Fuente única:** esta carpeta (ver `SINCRONIZAR.md`; ahí está qué hacer si se mueve).
- **Una fuente por regla:** cada regla tiene un documento fuente (columna "Fuente" de `REGLAS-ESENCIALES.md`). La plantilla, la guía y la hoja de reglas la resumen; si se cambia una regla, se cambia primero en su fuente y después en los resúmenes (buscar el número de lección con `grep -rn "L-0NN"`).
- **Versiones:** al citar una versión de framework o runtime, poner "o la LTS vigente" y la fecha de soporte cuando importe; revisarlas al empezar cada proyecto (Context7 o la página oficial).
- **Grafos:** `07-grafos/` es una foto del 2026-10-06 y **no incluye** estos documentos nuevos. Para que el grafo
  cubra toda la base, ejecutar `/graphify` sobre esta carpeta (consume el modelo para extraer relaciones de los .md).
- Registrar en `CHANGELOG.md` cada cambio relevante de esta base.
