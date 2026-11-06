# Graph Report - BaseConocimiento  (2026-10-07)

## Corpus Check
- 111 files · ~229,482 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 8 file(s) not represented in the graph (top: (none) 2, .plantilla 2, .css 2)

## Summary
- 743 nodes · 1135 edges · 53 communities (45 shown, 8 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 89 edges (avg confidence: 0.83)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Lab 2 C#: dominio de cobros
- Guía de app robusta y herramientas
- e2e y accesibilidad (código)
- Lab 2: configuración de arranque .NET
- Migraciones (código)
- CI, calidad y auditoría de pruebas
- Auditoría: cobro, estados y anulación
- Lab 2: proyectos .NET
- Configuración de mutación (Stryker)
- Plantillas y prompt inicial
- Lab 2: casos de uso de cobro
- Lecciones: seguridad, datos y proceso
- Auditoría: precios, sesión y permisos
- Arranque del servidor e2e
- Lab 4: servidor HTTP
- Auditoría: autenticación, mesas y SSE
- Límite de intentos (rate-limit)
- Lecciones: infraestructura y seguridad
- Sesión firmada (código)
- Diseño visual sin aspecto genérico
- Validación y errores de API (código)
- Lab 1: PostgreSQL embebido
- Lab 3: respaldo y pipeline
- Lecciones: dinero, credenciales y contratos
- Lecciones: concurrencia y transacciones
- Lab 3: dependencias
- Lab 3: respaldo lógico
- Guía de pruebas y TDD
- Autenticación y roles (código)
- Pruebas de integración SQLite
- Lab 4: arranque del servidor
- Matriz de permisos (api-guards)
- Dinero en centavos (código)
- Lab 4: interfaz web
- Elección de base y SQLite
- Auditoría: validación y período de caja
- Lecciones: dominio y estados
- Pruebas del proyecto y brechas
- Auditoría: dinero, propinas y costos
- Pruebas de migraciones
- Base simulada (fakeDb)
- Métricas y e2e del Lab 4
- API, errores y ABM
- Concurrencia en SQLite (auditoría)
- Lab 1: base y concurrencia
- Verificador de lecciones
- Migraciones automáticas (auditoría)
- Cola de transacciones (código)
- Máquina de estados (código)
- Lab 2: proyecto Dominio

## God Nodes (most connected - your core abstractions)
1. `Transacciones atómicas e integridad de datos` - 22 edges
2. `Base de conocimiento para desarrollar software robusto (README)` - 20 edges
3. `LEEME: referencia restaurante-san-andres` - 19 edges
4. `Auditoría técnica del backend: índice` - 19 edges
5. `PostgresFixture` - 17 edges
6. `Fase 2: Esqueleto con infraestructura` - 16 edges
7. `TESTING.md: guia de pruebas y TDD` - 13 edges
8. `CLAUDE.md del proyecto San Andrés` - 12 edges
9. `Diseño del esquema, migraciones, respaldos y rendimiento` - 11 edges
10. `Changelog de la base de conocimiento` - 11 edges

## Surprising Connections (you probably didn't know these)
- `OWASP Top 10 aplicado` --semantically_similar_to--> `Seguridad de datos (mínimo privilegio, TLS)`  [INFERRED] [semantically similar]
  02-arquitectura/03-diseno-de-api-y-seguridad.md → 03-base-de-datos/04-esquema-migraciones-respaldos.md
- `Observabilidad (logs, métricas, salud, auditoría)` --semantically_similar_to--> `Auditoría e historial`  [INFERRED] [semantically similar]
  02-arquitectura/03-diseno-de-api-y-seguridad.md → 03-base-de-datos/03-abm-robusto.md
- `Matriz de permisos` --semantically_similar_to--> `Matriz de permisos api-guards (253 tests, table-driven)`  [INFERRED] [semantically similar]
  04-plantillas/ADR-y-documento-de-cambio.md → 06-pruebas/02-pruebas-del-proyecto-y-brechas.md
- `Plan de mejora de pruebas (8 puntos) aplicado` --semantically_similar_to--> `Lab 4: frontend, e2e y seguridad (28 tests)`  [INFERRED] [semantically similar]
  06-pruebas/02-pruebas-del-proyecto-y-brechas.md → 08-laboratorios/README.md
- `Fase 0: Entender antes de escribir código` --references--> `Elección de la base de datos según el sistema`  [INFERRED]
  01-fundamentos/GUIA-APP-ROBUSTA.md → 03-base-de-datos/01-eleccion-de-base-de-datos.md

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Fases secuenciales de la guía de app robusta** — 01_fundamentos_guia_app_robusta_fase_0_entender, 01_fundamentos_guia_app_robusta_fase_1_modelo_dominio, 01_fundamentos_guia_app_robusta_fase_2_esqueleto, 01_fundamentos_guia_app_robusta_fase_3_funcionalidad, 01_fundamentos_guia_app_robusta_fase_4_pruebas, 01_fundamentos_guia_app_robusta_fase_5_calidad_seguridad, 01_fundamentos_guia_app_robusta_fase_6_entrega [EXTRACTED 1.00]
- **Patrones contra leer y después escribir** — 03_base_de_datos_02_transacciones_y_atomicidad_escritura_condicional, 03_base_de_datos_02_transacciones_y_atomicidad_concurrencia_optimista, 03_base_de_datos_02_transacciones_y_atomicidad_bloqueo_pesimista, 03_base_de_datos_02_transacciones_y_atomicidad_restricciones_base [EXTRACTED 1.00]
- **Recetas de backend que aplican la arquitectura en capas** — 02_arquitectura_02_backend_por_tecnologia_csharp_aspnet, 02_arquitectura_02_backend_por_tecnologia_typescript_node, 02_arquitectura_02_backend_por_tecnologia_python, 02_arquitectura_02_backend_por_tecnologia_java_spring, 02_arquitectura_02_backend_por_tecnologia_go [EXTRACTED 1.00]
- **Cobro seguro: atómico, idempotente y en fila** — 05_referencia_proyecto_san_andres_docs_auditoria_commit_01_cobro_at_05, 05_referencia_proyecto_san_andres_docs_auditoria_commit_13_estados_eventos_cobro_stock_at_33, 05_referencia_proyecto_san_andres_docs_auditoria_commit_14_sqlite_concurrencia_at_35 [INFERRED 0.85]
- **Defensa de autenticación: sesión firmada, PIN con límite, revalidación y CSRF** — 05_referencia_proyecto_san_andres_docs_auditoria_commit_03_autenticacion_at_01, 05_referencia_proyecto_san_andres_docs_auditoria_commit_03_autenticacion_at_07, 05_referencia_proyecto_san_andres_docs_auditoria_commit_11_seguridad_revision_pr1_at_21, 05_referencia_proyecto_san_andres_docs_auditoria_commit_11_seguridad_revision_pr1_at_24, 05_referencia_proyecto_san_andres_docs_auditoria_commit_11_seguridad_revision_pr1_at_27 [INFERRED 0.85]
- **Integridad del dinero: centavos, rango y propinas fuera del ingreso** — 05_referencia_proyecto_san_andres_docs_auditoria_commit_09_dinero_en_centavos_at_13, 05_referencia_proyecto_san_andres_docs_auditoria_commit_12_propinas_costos_rango_at_28, 05_referencia_proyecto_san_andres_docs_auditoria_commit_12_propinas_costos_rango_at_30 [INFERRED 0.75]
- **Cuatro laboratorios de validacion** — 08_laboratorios_readme_lab1_postgres_concurrencia, 08_laboratorios_readme_lab2_csharp_cobros, 08_laboratorios_readme_lab3_respaldo_ci, 08_laboratorios_readme_lab4_frontend_seguridad [EXTRACTED 1.00]
- **Plantillas de documentacion del proyecto** — 04_plantillas_adr_y_documento_de_cambio_adr, 04_plantillas_adr_y_documento_de_cambio_documento_de_cambio, 04_plantillas_adr_y_documento_de_cambio_leccion_aprendida, 04_plantillas_adr_y_documento_de_cambio_matriz_de_permisos [EXTRACTED 1.00]
- **Flujo de verificacion de una pantalla** — 09_diseno_visual_01_diseno_sin_aspecto_generico_bucle_captura_edge, 09_diseno_visual_01_diseno_sin_aspecto_generico_lista_de_verificacion, 09_diseno_visual_02_sistema_naranja_senal_contrastes_wcag [INFERRED 0.85]

## Communities (53 total, 8 thin omitted)

### Community 0 - "Lab 2 C#: dominio de cobros"
Cohesion: 0.06
Nodes (20): Program, Dinero, EstadoPedido, Abierto, Anulado, Cobrado, Estados, TransicionInvalidaException (+12 more)

### Community 1 - "Guía de app robusta y herramientas"
Cohesion: 0.07
Nodes (34): Guía para construir una app robusta, Cierre de bloque de trabajo (registrar lecciones), Fase 3: Funcionalidad una por una, Fase 4: Pruebas, Fase 5: Calidad y seguridad antes de entregar, Fase 6: Entrega, Mutation testing y fast-check, Herramientas, plugins y skills disponibles (+26 more)

### Community 2 - "e2e y accesibilidad (código)"
Cohesion: 0.07
Nodes (22): Conocidas, PANTALLAS_ADMIN, ingresarPin(), json(), MODULO_DE_ROL, PIN, RolDePrueba, sesionDe() (+14 more)

### Community 3 - "Lab 2: configuración de arranque .NET"
Cohesion: 0.08
Nodes (25): ASPNETCORE_ENVIRONMENT, applicationUrl, commandName, dotnetRunMessages, environmentVariables, launchBrowser, applicationUrl, commandName (+17 more)

### Community 4 - "Migraciones (código)"
Cohesion: 0.13
Nodes (19): columnas(), COLUMNAS_MONTO, comillas(), Conexion, conexionPrisma(), DDL_MOVIMIENTOS, DDL_MOVIMIENTOS_CON_DETALLE, DDL_RECETAS (+11 more)

### Community 5 - "CI, calidad y auditoría de pruebas"
Cohesion: 0.13
Nodes (22): ci.yml (GitHub Actions), Trabajo calidad (tipos, lint, cobertura, build), Trabajo e2e (Playwright), Trabajo mutación semanal (Stryker), Commit 15: calidad de las pruebas, AT-36 Violaciones de accesibilidad (axe), AT-37 Vulnerabilidades en dependencias (npm audit), Línea base de mutación 84,3 % (+14 more)

### Community 6 - "Auditoría: cobro, estados y anulación"
Cohesion: 0.13
Nodes (22): CLAUDE.md del proyecto San Andrés, División de trabajo backend / frontend, Stock con MovimientoStock, Estados de pedido (TRANSICIONES), Commit 1: cobro atómico e idempotente, AT-03 Doble registro de ventas, Commit 4: estados finales y anulación de ventas, Anulación por asiento inverso (+14 more)

### Community 7 - "Lab 2: proyectos .NET"
Cohesion: 0.12
Nodes (14): net8.0, net8.0, Microsoft.NET.Sdk, net8.0, Microsoft.NET.Sdk, net8.0, Microsoft.NET.Sdk, coverlet.collector (6.0.0) (+6 more)

### Community 8 - "Configuración de mutación (Stryker)"
Cohesion: 0.10
Nodes (19): cleanTempDir, concurrency, coverageAnalysis, htmlReporter, fileName, jsonReporter, fileName, mutate (+11 more)

### Community 9 - "Plantillas y prompt inicial"
Cohesion: 0.20
Nodes (17): Plantillas de documentacion (ADR, cambio, leccion, matriz), ADR (decision de arquitectura), Leccion aprendida (formato L-NNN), Prompt inicial para un proyecto nuevo, Variantes cortas del prompt (agregar funcionalidad, auditar, elegir BD), Changelog de la base de conocimiento, Cadena de ramas apiladas y merge commit, Base de conocimiento para desarrollar software robusto (README) (+9 more)

### Community 10 - "Lab 2: casos de uso de cobro"
Cohesion: 0.18
Nodes (8): CobrarPedido, ICobrosRepositorio, ResultadoCobro, Cobrado, NoExiste, Repetido, YaCobradoOAnulado, CobrosNpgsql

### Community 11 - "Lecciones: seguridad, datos y proceso"
Cohesion: 0.13
Nodes (8): Lecciones aprendidas (globales), Diseño del esquema, migraciones, respaldos y rendimiento, Índices, Migraciones (expandir y contraer), Modelado (3FN, copiar lo histórico), Pruebas de la capa de datos, Rendimiento y pool de conexiones, Respaldos y recuperación (3-2-1, RPO, RTO)

### Community 12 - "Auditoría: precios, sesión y permisos"
Cohesion: 0.13
Nodes (12): Reglas de tests del proyecto, Commit 2: precios y totales en el servidor, AT-04 El cliente decidía precio y total, Commit 3: sesión firmada, roles y PIN con hash, AT-01 Sesión forjable, AT-07 PIN en texto plano y sin límite, AT-15 Múltiples instancias de PrismaClient, Matriz de permisos por rol (+4 more)

### Community 13 - "Arranque del servidor e2e"
Cohesion: 0.13
Nodes (9): archivoDb, dirTmp, env, opciones, raiz, servidor, COMPUERTAS, ejecutar() (+1 more)

### Community 14 - "Lab 4: servidor HTTP"
Cohesion: 0.17
Nodes (14): CABECERAS, error(), ESTATICOS, excedeLimite(), intentos, leerCuerpo(), LIMITE, origenValido() (+6 more)

### Community 15 - "Auditoría: autenticación, mesas y SSE"
Cohesion: 0.14
Nodes (14): requireAuth(roles) en toda ruta, AT-02 API sin autenticación ni autorización, Commit 5: mesas, SSE sin fugas y uploads, AT-10 SSE con fuga de temporizadores, AT-11 Subida de imágenes sin validar contenido, AT-14 Reglas de negocio de mesas, Commit 11: seguridad (revisión PR #1), AT-22 check-admin-pin revelaba identidad (+6 more)

### Community 16 - "Límite de intentos (rate-limit)"
Cohesion: 0.14
Nodes (9): BLOQUEO_INICIAL_MS, BLOQUEO_MAXIMO_MS, enCurso, Entrada, g, MAX_FALLOS, OLVIDO_MS, reservarIntento() (+1 more)

### Community 17 - "Lecciones: infraestructura y seguridad"
Cohesion: 0.21
Nodes (8): Fase 2: Esqueleto con infraestructura, Test de matriz de permisos, Autenticación y autorización (denegada por defecto), Autorización por fila (IDOR), OWASP Top 10 aplicado, Baja lógica vs física, Consulta con paginación por cursor, Seguridad de datos (mínimo privilegio, TLS)

### Community 18 - "Sesión firmada (código)"
Cohesion: 0.23
Nodes (13): buf(), dec, enc, fromB64Url(), getSecret(), gs, hmacKey(), SESSION_COOKIE (+5 more)

### Community 19 - "Diseño visual sin aspecto genérico"
Cohesion: 0.20
Nodes (14): Accesibilidad WCAG con axe, Diseno visual sin aspecto generico con Claude Code, Bucle de verificacion visual con Edge headless, Cuatro causas de UI generica, Lista de verificacion de pantallas, Reglas de diseno operacionales y prohibiciones por nombre, Skill frontend-design, Superdesign (no instalado, opcional) (+6 more)

### Community 20 - "Validación y errores de API (código)"
Cohesion: 0.15
Nodes (4): ApiError, cantidadItem, MAX_CANTIDAD_ITEM, JSON_INVALIDO

### Community 21 - "Lab 1: PostgreSQL embebido"
Cohesion: 0.15
Nodes (12): dependencies, embedded-postgres, pg, vitest, pg, vitest, name, private (+4 more)

### Community 22 - "Lab 3: respaldo y pipeline"
Cohesion: 0.26
Nodes (13): Workflow de GitHub Actions ci.yml (Lab 3), Lab 3: Respaldo, restauracion y pipeline, Dockerfile.lab2-api (imagen no construida), Pipeline local npm run ci, Respaldo fisico en frio, Respaldo logico (JSON por tabla, manifiesto SHA-256, REPEATABLE READ), Laboratorios de validacion, embedded-postgres (PostgreSQL 18 embebido) (+5 more)

### Community 23 - "Lecciones: dinero, credenciales y contratos"
Cohesion: 0.18
Nodes (8): Convenciones REST y códigos HTTP, Relacional vs NoSQL: criterio, Idempotencia (Idempotency-Key), Outbox transaccional, Restricciones de la base como última defensa, Alta (crear), Esquema base de toda tabla de negocio, Tabla de decisión de tipos de datos

### Community 24 - "Lecciones: concurrencia y transacciones"
Cohesion: 0.27
Nodes (7): Transacciones atómicas e integridad de datos, ACID, Bloqueo pesimista (FOR UPDATE, SKIP LOCKED), Concurrencia optimista (versión de fila), Escritura condicional (UPDATE con condición), Niveles de aislamiento y anomalías, Reintentos de errores transitorios

### Community 25 - "Lab 3: dependencias"
Cohesion: 0.17
Nodes (11): dependencies, pg, vitest, pg, vitest, name, private, scripts (+3 more)

### Community 26 - "Lab 3: respaldo lógico"
Cohesion: 0.29
Nodes (6): copiarDirectorio(), ESQUEMA, respaldoLogico(), restaurarLogico(), sha(), TABLAS

### Community 27 - "Guía de pruebas y TDD"
Cohesion: 0.24
Nodes (11): Documento de cambio, TESTING.md: guia de pruebas y TDD, Antipatrones de pruebas, Checklist antes de dar una tarea por terminada, Ciclo Rojo-Verde-Refactor (TDD), Dobles de prueba (fakes preferidos sobre mocks), Escuelas Chicago vs Londres (enfoque hibrido), Principios F.I.R.S.T. (+3 more)

### Community 28 - "Autenticación y roles (código)"
Cohesion: 0.20
Nodes (6): AuthResult, requireAuth(), Rol, sesionVigente(), centavos, linea

### Community 29 - "Pruebas de integración SQLite"
Cohesion: 0.27
Nodes (7): anular(), cancelar(), ctx(), dir, json(), pagar(), raiz

### Community 30 - "Lab 4: arranque del servidor"
Cohesion: 0.27
Nodes (5): aqui, BIN, correr(), puertoLibre(), Servidor

### Community 31 - "Matriz de permisos (api-guards)"
Cohesion: 0.20
Nodes (7): ADMIN, Caso, CASOS, COCINA, ROLES, SALA, TODOS

### Community 32 - "Dinero en centavos (código)"
Cohesion: 0.22
Nodes (6): aPesos(), CAMPOS_MONTO, enPesos(), MAX_CENTAVOS_DB, MAX_MONTO_PESOS, Plano

### Community 33 - "Lab 4: interfaz web"
Cohesion: 0.36
Nodes (9): api(), cargar(), cobrar(), dibujar(), errorEl, estado, form, lista (+1 more)

### Community 34 - "Elección de base y SQLite"
Cohesion: 0.31
Nodes (6): Elección de la base de datos según el sistema, Camino de migración SQLite a PostgreSQL, Las 8 preguntas que deciden el motor, PostgreSQL (default multiusuario), SQLite (un escritor, WAL), Fila de escrituras para SQLite

### Community 36 - "Auditoría: validación y período de caja"
Cohesion: 0.22
Nodes (9): Commit 6: validación de catálogo y consultas, AT-08 Entrada sin validar (zod), Commit 7: período de Caja y limpieza, AT-16 Datos del comercio fijos en el ticket, AT-17 Residuos del repositorio (parcial), AT-19 'Hoy' incluía ventas de ayer, Commit 8: eliminar temp.tsx, AT-17 Residuos del repositorio (completo) (+1 more)

### Community 37 - "Lecciones: dominio y estados"
Cohesion: 0.29
Nodes (4): Fase 0: Entender antes de escribir código, Fase 1: Modelo de dominio, Operaciones reversibles (asientos inversos), Modificación (versión, deltas, estados)

### Community 38 - "Pruebas del proyecto y brechas"
Cohesion: 0.25
Nodes (6): Matriz de permisos, Pruebas del proyecto y brechas vs TESTING.md, Matriz de permisos api-guards (253 tests, table-driven), Proyecto restaurante-san-andres, Recetas de pruebas para datos (concurrencia, atomicidad, restricciones, migraciones), 05-referencia-proyecto-san-andres

### Community 39 - "Auditoría: dinero, propinas y costos"
Cohesion: 0.29
Nodes (6): AT-13 Dinero en Float, Commit 12: propinas, costos y rango, AT-28 Propinas contadas como ingreso, AT-29 Costos sin periodicidad, AT-30 Montos fuera del rango Int de 32 bits, money.ts (centavos)

### Community 41 - "Base simulada (fakeDb)"
Cohesion: 0.29
Nodes (5): createFakeDb(), api, matches(), Row, Seed

### Community 42 - "Métricas y e2e del Lab 4"
Cohesion: 0.25
Nodes (8): Metricas: cobertura, mutation testing, property-based, CI, Piramide de pruebas (70/20/10) y Testing Trophy, Plan de mejora de pruebas (8 puntos) aplicado, Lab 4: Frontend, accesibilidad y seguridad basica, e2e con Playwright en escritorio y movil, Lecciones L-069 a L-072 (errores reales del Lab 4), Seguridad basica (CSP, CSRF por Origin, XSS, 429), Lab 4: frontend, e2e y seguridad (28 tests)

### Community 43 - "API, errores y ABM"
Cohesion: 0.38
Nodes (6): Diseño de API, errores, autenticación y observabilidad, Forma única de error, Observabilidad (logs, métricas, salud, auditoría), ABM robusto (Alta, Baja, Modificación) y consulta, Auditoría e historial, Validación en capas (borde, dominio, base)

### Community 44 - "Concurrencia en SQLite (auditoría)"
Cohesion: 0.38
Nodes (6): transaccion() cola de escrituras SQLite, AT-05 Carreras en el cobro (check-then-act), AT-33 Reintento de cobro respondía error, Commit 14: concurrencia en SQLite, AT-35 Cobros simultáneos fallaban con 500, transaccion.ts (cola de escrituras)

### Community 47 - "Migraciones automáticas (auditoría)"
Cohesion: 0.40
Nodes (5): Migraciones automáticas (PASOS), Commit 9: dinero en centavos y migración, AT-20 Instalaciones sin migración de esquema, npm run test:integracion, migraciones.ts y migraciones.test.ts

### Community 48 - "Cola de transacciones (código)"
Cohesion: 0.40
Nodes (4): escritura(), g, TIMEOUT_TRANSACCION_MS, transaccion()

## Knowledge Gaps
- **201 isolated node(s):** `MAX_CANTIDAD_ITEM`, `cantidadItem`, `ROLES`, `ADMIN`, `SALA` (+196 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 286 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **8 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `LEEME: referencia restaurante-san-andres` connect `CI, calidad y auditoría de pruebas` to `Contratos de pantallas (pruebas)`, `Auditoría: validación y período de caja`, `Auditoría: cobro, estados y anulación`, `Auditoría: dinero, propinas y costos`, `Auditoría: precios, sesión y permisos`, `Concurrencia en SQLite (auditoría)`, `Auditoría: autenticación, mesas y SSE`, `Migraciones automáticas (auditoría)`, `Pruebas de integración SQLite`?**
  _High betweenness centrality (0.049) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `Transacciones atómicas e integridad de datos` (e.g. with `Fase 2: Esqueleto con infraestructura` and `Auditoría e historial`) actually correct?**
  _`Transacciones atómicas e integridad de datos` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `MAX_CANTIDAD_ITEM`, `cantidadItem`, `ROLES` to the rest of the system?**
  _201 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Lab 2 C#: dominio de cobros` be split into smaller, more focused modules?**
  _Cohesion score 0.05541346973572037 - nodes in this community are weakly interconnected._
- **Why does `Auditoría técnica del backend: índice` connect `Auditoría: cobro, estados y anulación` to `Auditoría: validación y período de caja`, `CI, calidad y auditoría de pruebas`, `Auditoría: dinero, propinas y costos`, `Auditoría: precios, sesión y permisos`, `Concurrencia en SQLite (auditoría)`, `Migraciones automáticas (auditoría)`, `Auditoría: autenticación, mesas y SSE`?**
  _High betweenness centrality (0.037) - this node is a cross-community bridge._
- **Should `Guía de app robusta y herramientas` be split into smaller, more focused modules?**
  _Cohesion score 0.07317073170731707 - nodes in this community are weakly interconnected._
- **Why does `embedded-postgres` connect `Lab 1: PostgreSQL embebido` to `Lab 1: base y concurrencia`?**
  _High betweenness centrality (0.011) - this node is a cross-community bridge._