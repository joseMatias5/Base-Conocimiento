# Reglas esenciales (leer siempre, antes de escribir código)

Una página con lo que no se negocia. El detalle y el porqué están en las lecciones citadas (`LECCIONES-APRENDIDAS.md`)
y en el documento que es **fuente** de cada tema (columna derecha). Si esta hoja y la fuente difieren, manda la fuente
y se corrige esta hoja.

**Precedencia:** `CLAUDE.md` del proyecto > `04-plantillas/CLAUDE.md.plantilla` (criterio de la base) >
`02-arquitectura/CLAUDE-arquitectura-base.md` (guía general descargada). Ante conflicto entre patrones y simplicidad,
gana la simplicidad (YAGNI): las capas completas y los patrones GoF solo donde hay reglas de negocio.

## Proceso

| Regla | Lecciones | Fuente |
|---|---|---|
| Preguntar en una tanda (máx. 4) solo lo que cambia el diseño; lo demás, default razonable anotado | L-055 | `GUIA-APP-ROBUSTA.md` Fase 0 |
| Leer el código real justo antes de editarlo; verificar un comportamiento antes de afirmarlo o documentarlo | L-050, L-057 | `GUIA-APP-ROBUSTA.md` |
| Archivos de código y documentos se editan con Edit/Write, no con heredocs ni scripts que reescriben texto | L-054, L-058 | lecciones |
| Cerrar cada bloque con tests, build, linter y tipos **mostrando la salida**; listar lo pendiente y lo no verificado | L-056, L-068 | plantilla §7 |
| Nada fijo de un sistema operativo (rutas, `.exe`, shell); "validado" dice en qué sistema; comprobar herramientas desde un shell no interactivo | L-084, L-085 | `10-entornos/README.md` |
| Toda corrección "a mano" → lección nueva en `lecciones-pendientes/<esta PC>.md` (número provisorio con `herramientas/verificar-lecciones.py`; el definitivo lo da `integrar-lecciones.py` al subir) | — | `README.md` Mantenimiento |
| Nada que delate la herramienta en lo que se sube: atribución vacía en `settings.json`, sin Unicode invisible (escáner antes de cada `push`), decidir qué se hace con `CLAUDE.md`/`.claude/` | — | `HIGIENE-DE-PROCEDENCIA.md` |

## Datos y dinero

| Regla | Lecciones | Fuente |
|---|---|---|
| Dinero en enteros de la unidad mínima (o `NUMERIC`), nunca `float`; conversión solo en los bordes | L-001 | `03-base-de-datos/04` §2 |
| Precios, totales y stock se calculan en el servidor; lo que manda el cliente no es verdad | L-002 | `02-arquitectura/03` §4 |
| Fechas en UTC; períodos `[inicio, fin)` en hora local | L-003 | `03-base-de-datos/03` §2 |
| Una operación de negocio = una transacción, abierta en la capa de aplicación con un helper único | L-011 | `03-base-de-datos/02` §2 |
| Estados con máquina explícita; la transición se reclama con escritura condicional al inicio (`count == 0` → 409) | L-010, L-012 | `03-base-de-datos/02` §4 |
| Lo contable se corrige con asiento inverso; saldos y stock con delta + motivo + movimiento con origen | L-004 | `03-base-de-datos/02` §5 |
| `NOT NULL`, `UNIQUE`, `CHECK`, `FK` en la base: el código no es la única defensa | — | `03-base-de-datos/02` §4.4 |
| Efectos externos y eventos en tiempo real solo después del `COMMIT` (o Outbox) | — | `03-base-de-datos/02` §7 |
| SQLite = un escritor: escrituras en fila; PostgreSQL `SERIALIZABLE`: reintentar `40001`/`40P01` enteras | L-013, L-061 | `03-base-de-datos/02` §6, §8 |
| Migraciones versionadas, transaccionales, idempotentes, con respaldo previo y test contra el motor real | L-030 | `03-base-de-datos/04` §4 |
| Un respaldo no existe hasta que se restauró y se comparó | L-067 | `03-base-de-datos/04` §5 |

## Seguridad y API

| Regla | Lecciones | Fuente |
|---|---|---|
| Sesión firmada, `httpOnly`, revocable: usuario activo y rol leídos de la base en cada petición | L-020, L-021 | `02-arquitectura/03` §3 |
| Autorización negada por defecto + test de matriz de permisos que falla con rutas sin clasificar; autorización por fila | L-025 | `02-arquitectura/03` §3 |
| CSRF por `Origin`/`Sec-Fetch-Site` (también en el login); no confiar en `X-Forwarded-For` | L-022, L-024 | `02-arquitectura/03` §3 |
| Secretos: falla cerrado en producción, aleatorios en desarrollo; hashes lentos con sal | L-023, L-026 | `02-arquitectura/03` §3 |
| Entrada validada con esquemas en el borde → 400 legible, nunca 500; forma única de error `{ error }` | L-031 | `02-arquitectura/03` §2 |
| Antes de endurecer una validación, probar el payload EXACTO de cada pantalla | L-031, L-052 | `06-pruebas/02` §4.6 |
| Cambios de contrato listados en "Cambios visibles para el frontend" y avisados antes de mezclar | L-052 | `04-plantillas/ADR-y-documento-de-cambio.md` |

## Pruebas

| Regla | Lecciones | Fuente |
|---|---|---|
| Ningún test toca la base del desarrollador; lo que depende del motor se prueba contra el motor real | L-040, L-041 | `06-pruebas/02` |
| Cada arreglo con test `REGRESIÓN:` que falla primero; un test de carrera se prueba también **sin** el arreglo | L-043, L-059, L-060, L-079 | `06-pruebas/01` |
| Bordes exactos como ejemplos explícitos; mutación sobre la lógica de negocio | L-059 | `06-pruebas/02` §5 |
| Suite dos veces seguidas; tiempos límite propios; sin recorrer el reloj paso a paso | L-042, L-078, L-082 | `06-pruebas/02` |
| Aserciones sobre códigos de error (SQLSTATE, código de la app), no sobre mensajes | L-066 | lecciones |
| Todo pool de conexiones con manejador de `'error'` | L-083 | lecciones |

## Interfaz

| Regla | Lecciones | Fuente |
|---|---|---|
| La pantalla muestra `data.error`, estado de carga, deshabilita el botón al enviar; el error no se borra con una recarga de fondo | L-069 | `GUIA-APP-ROBUSTA.md` Fase 3 |
| Tokens de `09-diseno-visual/`; contraste medido en claro **y** oscuro; un solo acento por zona | L-075, L-077 | `09-diseno-visual/02` |
| Captura en escritorio y móvil antes de dar una pantalla por buena; medir el desborde (`scrollWidth`); columnas de grilla con `minmax(0, 1fr)` | L-076 | `09-diseno-visual/01` §4, `10-entornos/linux.md` §4 |
