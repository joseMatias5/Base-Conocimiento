# Lecciones aprendidas (globales)

Correcciones que hubo que hacer "a mano" en desarrollos reales, convertidas en reglas para no repetirlas.
Se leen ANTES de desarrollar y se actualizan AL TERMINAR cada bloque de trabajo (ver `README.md`).

Formato de cada lección: **Error** (qué pasó) → **Regla** (qué hacer siempre) → **Cómo verificarlo**.
Origen: proyecto y referencia, para poder ver el caso concreto.

**Numeración (dos PC y varias sesiones escriben; leer antes de agregar). Desde el 2026-12-09 este archivo no se
edita a mano para agregar lecciones:**
1. Cada PC escribe **solo en su archivo de pendientes**: `lecciones-pendientes/windows.md` o `lecciones-pendientes/linux.md`.
   Así las dos PC nunca tocan las mismas líneas y git no tiene nada que fusionar.
2. Lección nueva: `### L-W<n> · título` (Windows) o `### L-L<n> · título` (Linux), con el `<n>` que muestra
   `python3 -I herramientas/verificar-lecciones.py`. Mismo formato que aquí más una línea `- Temas: clave, clave`
   (el índice se arma con ella). El proyecto puede citarla ya con ese número provisorio.
3. Una lección que **se repite** no recibe número: en los pendientes, `### Se repitió L-nnn` y debajo la viñeta
   `- **Se repitió (origen, fecha):** …`, que la integración agrega dentro de la original (ejemplo: L-054).
4. Al subir: `python3 -I herramientas/integrar-lecciones.py --push [--proyecto RUTA]`. Trae el remoto, da el
   siguiente número libre a cada pendiente de esta PC, la agrega al final de este archivo y al índice, corrige las
   citas provisorias (en la base y en el proyecto), anota el cambio en `RENUMERACIONES.md` y sube. Si otra PC subió
   en el medio, rehace la integración con los números siguientes. Gana el número quien sube primero.
5. Los números definitivos **no se reutilizan ni se renumeran**; los provisorios tampoco se reutilizan.
6. Las lecciones de L-069 en adelante van en orden cronológico al final del archivo; las anteriores están agrupadas
   por tema (A–F). Las lecciones sin integrar de esta PC se leen en su archivo de pendientes.

**Resumen de una página:** `REGLAS-ESENCIALES.md` (leer siempre). Este archivo se consulta por tema.

## Índice por tema

| Tema | Lecciones |
|---|---|
| Dinero y cálculos | L-001, L-002, L-003, L-004, L-063, L-105, L-112, L-132, L-133, L-166 |
| Concurrencia y transacciones | L-010, L-011, L-012, L-013, L-060, L-061, L-079, L-097, L-117, L-120, L-138, L-146, L-159, L-170, L-171, L-184 |
| Seguridad | L-020, L-021, L-022, L-023, L-024, L-025, L-026, L-027, L-080, L-087, L-089, L-091, L-094, L-095, L-124, L-126, L-135, L-162, L-163, L-164, L-173, L-180, L-196, L-209, L-210, L-211, L-214, L-218 |
| Datos, esquema, respaldos y despliegue | L-030, L-031, L-032, L-067, L-074, L-081, L-098, L-099, L-115, L-123, L-125, L-128, L-168, L-176, L-194, L-195, L-197, L-215 |
| PostgreSQL | L-060, L-061, L-062, L-066, L-067, L-083, L-092, L-122, L-176 |
| SQLite | L-013, L-030, L-074, L-121, L-138, L-149, L-169, L-171, L-176, L-186, L-194, L-195 |
| C# / .NET | L-064, L-065, L-097, L-098, L-099, L-100, L-165, L-166, L-170, L-171, L-173, L-174, L-188, L-189, L-192, L-194, L-195, L-196, L-197, L-198, L-199, L-202, L-210, L-211, L-214, L-215, L-216, L-218, L-219 |
| Pruebas (unitarias, integración, flakiness) | L-040, L-041, L-042, L-043, L-044, L-059, L-060, L-066, L-074, L-078, L-079, L-082, L-083, L-088, L-090, L-117, L-119, L-120, L-122, L-127, L-129, L-134, L-136, L-138, L-146, L-147, L-149, L-150, L-151, L-152, L-153, L-155, L-156, L-157, L-158, L-159, L-160, L-165, L-166, L-169, L-170, L-171, L-173, L-174, L-176, L-178, L-179, L-180, L-181, L-183, L-184, L-186, L-187, L-188, L-189, L-190, L-192, L-193, L-194, L-195, L-196, L-199, L-200, L-201, L-202, L-204, L-205, L-206, L-207, L-208, L-213, L-217, L-219, L-220 |
| Frontend, e2e y HTTP | L-031, L-069, L-070, L-071, L-072, L-078, L-086, L-088, L-104, L-105, L-106, L-107, L-109, L-111, L-141, L-142, L-143, L-144, L-152, L-153, L-154, L-155, L-156, L-157, L-158, L-181, L-182 |
| Diseño visual y accesibilidad | L-075, L-076, L-077, L-078, L-102, L-109, L-141, L-142, L-144, L-153, L-178, L-182, L-189, L-209 |
| CI, pipeline y dependencias | L-068, L-073, L-074, L-080, L-082, L-084, L-086, L-092, L-103, L-108, L-148, L-161, L-172, L-191 |
| Proceso, edición de archivos y equipo | L-050, L-051, L-052, L-053, L-054, L-055, L-056, L-057, L-058, L-081, L-093, L-094, L-095, L-096, L-101, L-110, L-113, L-114, L-116, L-118, L-130, L-131, L-161, L-167, L-174, L-175, L-177, L-179, L-185, L-188, L-190, L-191, L-193, L-198, L-201, L-203, L-206, L-207, L-208, L-212 |
| Entornos y sistemas operativos (ver `10-entornos/`) | L-054, L-062, L-076, L-167, L-175, L-179, L-183, L-193, L-204, L-206, L-207 (Windows); L-083, L-084, L-085, L-092, L-108, L-145, L-148 (Linux); L-140 (Arduino / USB-serie) |

---

## A. Dinero y cálculos de negocio

### L-001 · Dinero en punto flotante
- **Error:** montos guardados como `Float`; sumas con error binario (0.1 + 0.2 = 0.30000000000000004) y arqueos que no cierran. Se parcheó con redondeos y después hubo que migrar toda la base.
- **Regla:** dinero SIEMPRE en enteros de la unidad mínima (centavos) desde el día 1. La API puede hablar en pesos; la conversión va en un único módulo (`aCentavos` / `aPesos`) aplicado solo en los bordes (entrada validada y salida serializada, incluidos los eventos en tiempo real).
- **Verificar:** test de ida y vuelta (19,99 → 1999 → 19,99; 1,005 → 101); ningún `Float` en columnas de dinero.
- Origen: restaurante-san-andres, AT-13 (commit 9).

### L-002 · El cliente decide precios o totales
- **Error:** la API aceptaba el precio y el total que mandaba el navegador.
- **Regla:** todo valor de negocio (precio, total, descuento, stock) se calcula en el servidor desde la fuente de verdad. Lo que manda el cliente se ignora o se valida, nunca se usa como verdad.
- **Verificar:** test que manda `precio: 0` y comprueba que se cobra el precio real.
- Origen: restaurante-san-andres, AT-04.

### L-003 · Períodos de fechas corridos un día
- **Error:** "Hoy" calculado como `ahora − days` incluía las ventas de ayer.
- **Regla:** definir los períodos como intervalos semiabiertos `[inicio, fin)` desde las 00:00 locales, y escribir el criterio en un comentario. Un mismo criterio en todos los reportes.
- **Verificar:** test con una venta ayer a las 23:59 y otra hoy a las 00:01.
- Origen: restaurante-san-andres, AT-19.

### L-004 · Operaciones que deben ser reversibles
- **Error:** un cobro no se podía corregir sin reabrir el pedido (y reabrir permitía cobrar dos veces); el stock no se podía devolver porque nunca se registró qué se descontó.
- **Regla:** las operaciones contables se corrigen con asientos inversos, nunca editando o borrando. Todo movimiento automático (stock, saldo) se registra con su origen, para poder revertir exactamente ese movimiento.
- **Verificar:** test "anular devuelve exactamente lo descontado aunque la configuración haya cambiado después".
- Origen: restaurante-san-andres, AT-18 y AT-12.

## B. Concurrencia e integridad

### L-010 · Leer y después escribir (check-then-act)
- **Error:** dos cobros simultáneos leían "pendiente" y ambos registraban la venta.
- **Regla:** la transición de estado se reclama con UNA escritura condicional al inicio de la transacción (`updateMany where estado in [...]` → si `count === 0`, rechazar). Todo lo demás, dentro de la misma transacción.
- **Verificar:** test con dos peticiones en paralelo: exactamente una gana.
- Origen: restaurante-san-andres, AT-05.

### L-011 · Operaciones de varios pasos sin transacción
- **Regla:** crear pedido + ocupar mesa, cobrar + liberar mesa + descontar stock, etc. van en una sola transacción. Un fallo a mitad de camino debe dejar todo como estaba (test con fallo inyectado).
- Origen: restaurante-san-andres, AT-06.

### L-012 · Estados finales que se pueden reabrir
- **Regla:** modelar la máquina de estados explícitamente (estados finales y transiciones permitidas) y rechazar todo lo demás con 400. Probar cada transición prohibida.
- Origen: restaurante-san-andres, AT-18.

### L-013 · Base de un solo escritor (SQLite) con transacciones en paralelo
- **Error:** con varias transacciones interactivas a la vez, cada una esperó el bloqueo de las otras hasta superar el límite de Prisma (5 s): 5 cobros simultáneos dieron [500, 500, 500, 200, 500]. La base simulada de los tests serializaba por diseño y nunca lo mostró.
- **Regla:** con SQLite (un escritor), poner las transacciones de escritura en fila dentro del proceso desde el esqueleto (`transaccion()`), y probar la concurrencia contra el motor real.
- **Verificar:** test de integración con N operaciones en paralelo sobre la base real: todas 200 y una sola escritura donde corresponde.
- Origen: restaurante-san-andres, AT-35 (commit 14).

## C. Seguridad

### L-020 · Sesión que se puede fabricar
- **Regla:** sesión firmada (HMAC) o del servidor, cookie `httpOnly` + `SameSite`, con vencimiento. Nunca JSON plano legible y editable.
- Origen: restaurante-san-andres, AT-01.

### L-021 · Sesión no revocable
- **Error:** un usuario desactivado seguía operando hasta que vencía la cookie (12 h).
- **Regla:** en cada petición, verificar que el usuario siga activo y tomar el rol de la base, no del token. Lo mismo en el canal de tiempo real (revalidar periódicamente y cortar).
- Origen: restaurante-san-andres, AT-24 y AT-25.

### L-022 · Confiar en `X-Forwarded-For`
- **Error:** el límite de intentos usaba esa IP; el cliente la inventaba en cada intento y lo evadía. Next solo completa el encabezado si el cliente NO lo mandó.
- **Regla:** no confiar en encabezados que el cliente controla salvo detrás de un proxy de confianza configurado explícitamente (`TRUST_PROXY`). Límite de intentos con bloqueo escalonado.
- **Verificar:** test que inventa una IP distinta en cada intento y sigue bloqueado.
- Origen: restaurante-san-andres, AT-21.

### L-023 · Secretos por defecto en el repositorio
- **Regla:** sin secreto configurado → en producción fallar cerrado; en desarrollo usar uno aleatorio por proceso. Nunca un texto fijo en el código.
- Origen: restaurante-san-andres, AT-26.

### L-024 · CSRF con SameSite=Lax "alcanza"
- **Error:** para una IP, "mismo sitio" incluye cualquier puerto; y un formulario `text/plain` puede armar JSON válido.
- **Regla:** además de la cookie, rechazar peticiones con `Sec-Fetch-Site` cross/same-site u `Origin` de otro host, también en el login.
- Origen: restaurante-san-andres, AT-27.

### L-025 · Endpoints que devuelven de más o quedan públicos
- **Regla:** matriz de permisos de TODA la API en un test que falla si aparece una ruta nueva sin clasificar. Las respuestas no exponen identidades, hashes ni datos que la pantalla no necesita.
- Origen: restaurante-san-andres, AT-02, AT-22, AT-23.

### L-026 · Credenciales débiles o en texto plano
- **Regla:** PIN/contraseñas con hash lento y sal (scrypt/argon2), comparación en tiempo constante, migración automática de valores viejos al primer login.
- Origen: restaurante-san-andres, AT-07.

### L-027 · Subida de archivos
- **Regla:** validar por contenido (magic bytes), límite de tamaño antes de leer todo el cuerpo, nombre generado por el servidor, `nosniff`.
- Origen: restaurante-san-andres, AT-11.

## D. Datos, esquema y despliegue

### L-030 · Sin migraciones para instalaciones existentes
- **Error:** la app de escritorio copiaba la base plantilla solo la primera vez; ningún cambio de esquema llegaba a quien ya la usaba.
- **Regla:** desde el primer release, un mecanismo de migraciones que se aplica solo al arrancar, transaccional, idempotente (detecta el estado real), con copia de seguridad previa y test contra la base real (SQLite real, no simulada) que compare con el esquema esperado.
- Origen: restaurante-san-andres, AT-20.

### L-031 · Validación de entrada que rompe el frontend
- **Error:** un esquema nuevo rechazó el emoji que el formulario manda por defecto; la pantalla no mostraba el error y "no pasaba nada".
- **Regla:** antes de endurecer una validación, leer el payload EXACTO que manda cada pantalla y agregar un test con ese payload. Las pantallas siempre muestran `data.error`.
- Origen: restaurante-san-andres, commit 6 (corrección posterior).

### L-032 · Seeds y scripts que nadie ejecuta
- **Error:** el seed usaba campos inexistentes y fallaba al final; `tsx` no chequea tipos.
- **Regla:** los scripts de datos se tipan (`tsc --noEmit` los incluye) o se ejecutan en CI contra una base descartable.
- Origen: restaurante-san-andres, commit 9.

## E. Tests

### L-040 · Tests que tocan la base real sin querer
- **Error:** tres archivos de test no simulaban la base y consultaban la `dev.db` del desarrollador; pasaban "por casualidad" porque existía el usuario 1.
- **Regla:** todo test que importa rutas o lógica con acceso a datos simula la base explícitamente, o usa una base temporal creada en el test. Chequeo automático: listar los tests que importan rutas sin mock.
- Origen: restaurante-san-andres, commit 11.

### L-041 · La base simulada diverge del ORM real
- **Error:** el mock ignoraba `select` dentro de `include`; un test fallaba por el mock, no por el código.
- **Regla:** el mock imita lo mínimo pero fielmente; y al menos un test de integración por flujo crítico corre contra el motor real (concurrencia, transacciones, migraciones).
- Origen: restaurante-san-andres, commits 9 y 10.

### L-042 · Tests intermitentes por carga
- **Regla:** tests pesados (hash de contraseñas, base real, CLIs) con tiempo límite propio; correr la suite dos veces seguidas antes de dar algo por terminado.
- Origen: restaurante-san-andres, commit 9.

### L-043 · Cada arreglo con su test de regresión
- **Regla:** el test reproduce primero el error (nombre `REGRESIÓN: ...`), después se arregla. Probar también los caminos de error (rollback, 4xx sin filtrar detalles, sin efectos secundarios como eventos emitidos).
- Origen: todos los commits de restaurante-san-andres.

### L-044 · `vi.resetModules()` duplica el estado de los módulos
- **Error:** un test recargó los módulos para leer una variable de entorno nueva; las rutas quedaron con otra instancia del helper de sesión (otro registro de cookies y otro secreto aleatorio) y todo daba 401.
- **Regla:** después de `vi.resetModules()`, importar dinámicamente TODO lo que comparte estado con el código bajo prueba (helpers de sesión, singletons), no usar los imports estáticos del principio.
- Origen: restaurante-san-andres, commit 14.

### L-059 · Un test que pasa a la primera no prueba nada hasta que se lo rompe
- **Error:** las pruebas basadas en propiedades (valores al azar) del módulo de dinero pasaron todas a la primera, pero
  el mutation testing mostró dos defectos que no detectaban: el valor EXACTO del límite (`<=` vs `<`: el generador al azar casi
  nunca cae justo en el borde) y la comprobación de tipo (sin ella, un `null` se convertía en `0` y se perdía el dato).
- **Regla:** las propiedades cubren la forma general; los **bordes exactos** (mínimo, máximo, máximo+1, 0, vacío, nulo)
  se escriben como ejemplos explícitos. Sobre el código de negocio (dinero, estados, permisos) correr mutation testing
  (Stryker, PIT, mutmut) de forma periódica y, antes de confiar en un test nuevo, romper el código a propósito y comprobar que falle.
- **Cómo verificarlo:** `npm run test:mutacion` (puntaje por archivo; los mutantes sobrevivientes se convierten en casos nuevos).
- Origen: restaurante-san-andres, commit 15 (`money.ts` pasó de 95 % a 100 % de mutantes eliminados).
- **Se repitió (Puente, cierre de la Fase 3, 2026-12-08, Linux):** `cargo mutants --in-diff` sobre lo nuevo de la fase
  dejó 2 vivos de 130. (1) Paginación «pido una de más»: `fichas.len() > limite` → `>=` no rompía nada porque el
  recorrido por páginas usaba 230 fichas de a 7 (nunca cae justo en el borde). (2) Lectura de un enum guardado como
  texto: borrar el caso `"descartado"` no rompía nada porque ninguna prueba leía de SQLite un pendiente descartado.
  Regla agregada: la paginación se prueba con **exactamente** `límite` y `límite + 1` elementos; todo mapeo enum ↔
  texto de la base se prueba ida y vuelta con **cada** variante contra el motor real. Correr la mutación con
  `--in-diff` contra la etiqueta de la fase anterior mantiene el tiempo bajo (28 min con `-j 1` en una notebook de 3,4 GB).

## F. Proceso de trabajo

### L-050 · Afirmar sin verificar
- **Regla:** antes de documentar un comportamiento ("si falla, el servidor no arranca"), provocarlo y mirarlo. Antes de asumir cómo se comporta un framework, leer su código o su documentación instalada (`node_modules/<paquete>/dist/docs`).
- Origen: restaurante-san-andres, commits 9 y 11.

### L-051 · Trabajo en paralelo que choca
- **Error:** el frontend agregó eventos en archivos que el backend estaba reescribiendo; los commits locales no estaban subidos.
- **Regla:** dividir por carpetas desde el inicio; subir seguido; antes de unir, simular la unión (`git merge-tree`) y resolver sobre la versión revisada; agregar tests a lo que trajo la otra rama.
- Origen: restaurante-san-andres, merge `a531548`.

### L-052 · Cambios de contrato sin coordinar
- **Regla:** todo cambio en lo que recibe o devuelve la API se lista en "Cambios visibles para el frontend" y se avisa antes de mezclar. Si se puede, mantener el contrato y convertir en el borde.
- Origen: restaurante-san-andres, todos los documentos de auditoría.

### L-053 · Diffs ruidosos
- **Regla:** no correr formateadores sobre archivos enteros (`prisma format`, `prettier`) dentro de un cambio funcional; si hace falta, en un commit aparte.
- Origen: restaurante-san-andres, commit 9.

### L-054 · Entorno Windows + bash
- **En Linux (2026-11-04):** la parte de Windows (`Remove-Item`, tildes en consola, CRLF) no aplica; la regla de fondo sí: archivos con barras invertidas, comillas o regex se escriben con Write/Edit, no con heredocs.
- **Regla:** para editar archivos con muchas comillas o barras, escribir un script a un archivo y ejecutarlo (no heredocs con escapes); evitar texto con tildes en comandos de consola; borrar archivos con el lenguaje del script, no con `Remove-Item` sobre rutas construidas.
- **Se repitió (2026-10-07):** un heredoc de bash se comió la barra invertida de una expresión regular y rompió un script; un código de escape octal (barra invertida + 01)
  dentro de una cadena de Python (no cruda) se convirtió en un carácter de control dentro de un archivo. **Regla reforzada:** todo archivo con
  barras invertidas, comillas o regex se crea con la herramienta de escritura de archivos (no `cat <<EOF` ni `sed`); en Python, cadenas crudas
  (`r'...'`) y, para rutas, `replaceAll('\\', '/')` (dos barras en el código fuente) o `pathlib` en vez de regex con barras. Leer el archivo resultante antes de ejecutarlo.
- **Se repitió (2026-12-06):** un script en heredoc insertó un texto con la ruta de Linux y, en el paso siguiente, el reemplazo
  general de esa misma ruta por `BC/` lo pisó (más avisos de `"\B"` inválido). **Regla reforzada:** en un script de reemplazos,
  el texto que se inserta no debe contener el patrón que se reemplaza después (o se reemplaza primero y se inserta al final);
  `grep` del resultado antes de seguir.
- **Se repitió (Lab 1, 2026-10-07):** - Con `cat <<'EOF'` de varios cientos de líneas el shell devolvió `unexpected EOF`. Se resolvió escribiendo los archivos con la herramienta Write. La regla de L-054 se cumple: **archivos de código siempre con Write**.
- **Se repitió (Lab 2, 2026-10-07):** - Un script de Python que editaba un `.cs` insertó un salto de línea dentro de una cadena de C# (error CS1039); otro script falló por comillas triples dentro del texto. Regla de L-054: editar código y documentos con Edit/Write, no con scripts que reescriben texto con barras invertidas o comillas.
- **Se repitió (Editor PDF, 2026-12-08):** un heredoc de Python cambió un archivo de pruebas TypeScript (reemplazos con
  `\n` dentro de las cadenas). Salió bien y se revisó con `grep`, pero fue suerte: la regla es Edit, también para
  cambios chicos en varios lugares del mismo archivo (varias llamadas a Edit).
- **Se repitió (crm, 2026-10-15):** un script de Python escrito como heredoc dentro de `bash -c` con comillas simples y triples devolvió `unexpected EOF while looking for matching` y no ejecutó nada. Se resolvió escribiendo el script con la herramienta Write en la carpeta temporal y ejecutándolo con `python -I script.py`. Además un reemplazo con `sed -i` sobre un patrón con `\n` no coincidió: para ediciones de varias líneas, usar Edit.
- **Se repitió (crm, hoja de Google, 2026-10-15):** otra vez un heredoc con comillas triples dentro de la consola dio `unexpected EOF` y no ejecutó nada. Funcionó escribir el script con la herramienta de archivos y ejecutarlo.
- **Se repitió (Gestion-canchas, 2026-10-16):** un heredoc de bash se comió las barras invertidas de un archivo C# (error CS1009); además `Start-Process -Wait` y `& pg_ctl … | Out-Null` en PowerShell se cuelgan por la tubería heredada (L-064): arrancar el servidor desde bash con `nohup … > archivo 2>&1 < /dev/null &`.
- **Se repitió (Puente, Fase 3b, 2026-12-08, Linux):** `vite.config.ts` y un bloque de CSS de un `.svelte` se editaron
  con Python, y selectores de una e2e con `sed -i`. Sin daño (el borrado de CSS llevaba un `assert` sobre las líneas),
  pero `sed` sobre un archivo que la herramienta ya había leído obliga a releerlo antes de cada Edit. Usar Edit también
  para cambios de una línea.
- **Se repitió (Editor PDF, búsqueda, 2026-12-08):** el mismo día de la repetición anterior en este proyecto, el
  `README.md` se editó con un heredoc de Python (dos reemplazos de texto) y una línea de un documento con `sed -i`.
  Sin daño, revisado leyendo el resultado. Ya anotada dos veces el mismo día: la tentación aparece con «reemplazos
  chicos de texto plano»; también esos van con Edit.
- **Se repitió (Puente, Fase 4a, 2026-12-09, Linux):** dos reemplazos en `hlc.rs` y `mod.rs` con un heredoc de
  Python, y llamadas de prueba con `sed -i -E`. Sin daño (compiló y se revisó con `grep`). Tercera vez en este
  proyecto: el patrón es «es un cambio mecánico, lo hago de una». Sigue siendo Edit.
- **Se repitió (Puente, Fase 4b-1, 2026-12-09, Linux):** tres llamadas de una prueba Rust cambiadas con `sed -i` justo
  después de cambiar la firma del ayudante. Sin daño (compiló y se revisó con `grep`). Cuarta vez en el proyecto, el
  mismo patrón: cuando una firma cambia y hay que ajustar varias llamadas, se ajustan con Edit una por una (o con
  `replace_all` si el texto es idéntico).
- **Se repitió (Puente, Fase 4b-2, 2026-12-09, Linux):** una sección entera de un documento agregada al final con
  `cat >> archivo <<'EOF'`. Sin daño (markdown sin barras invertidas). El mismo día de la anterior: «agregar al
  final» también es una edición; va con Edit sobre las últimas líneas.
- Origen: restaurante-san-andres, sesiones del 2026-10-06 y 2026-10-07.
- **Se repitió (Puente, 2026-12-11):** imports y una línea de módulo editados con `python3`/`sed`, y pruebas
  agregadas al final de un archivo con heredoc. Sin daño (compiló y se revisó el diff); la regla sigue siendo Edit.
- **2026-12-21:** ediciones con un script de Python (`read_text(encoding="utf-8-sig")` y `write_text`) agregaron BOM y
  CRLF a archivos C# y Markdown que no los tenían. Lo marcó `dotnet format` (`CHARSET`, `ENDOFLINE`). Si se edita con
  un script, leer y escribir bytes y conservar el BOM y el fin de línea del original; comparar contra `HEAD` antes de
  confirmar.

### L-055 · Decisiones de diseño que son del usuario
- **Regla:** preguntar ANTES de implementar cuando hay alternativas con consecuencias (centavos vs decimal, cuándo descontar stock, si hay datos reales en producción). Registrar la decisión y el porqué en el documento del cambio.
- Origen: restaurante-san-andres, AT-12 y AT-13.

### L-056 · Convenciones del framework que rompen el build
- **Error:** dos veces casi se exportó una constante propia desde un archivo de ruta de Next (`route.ts` solo admite los handlers y la configuración de segmento); se detectó antes de compilar.
- **Regla:** la lógica y las constantes compartidas van en `src/lib/`; los archivos con convenciones del framework (`route.ts`, `page.tsx`, `proxy.ts`) exportan solo lo que el framework espera. Correr `npm run build`, no solo los tests, antes de dar algo por terminado.
- Origen: restaurante-san-andres, commits 11 y 13.
- **Se repitió (Enterprice-portafolio, 2026-12-06):** `next dev` funcionaba, pero el build para Cloudflare (OpenNext) falló al pre-generar una página protegida que abría la base D1 antes de leer la cookie: sin pedido no hay base y Next aún no sabía que la página era dinámica. Regla agregada: en páginas con sesión, leer primero `cookies()` (la marca dinámica) y recién con token tocar recursos de ejecución; si hay más de un destino de build (estático y servidor), correr **todos** antes de entregar.

### L-057 · Editar por script sin mirar el código actual
- **Error:** varios reemplazos automáticos fallaron (o se aplicaron a medias) porque el código ya no era el que se suponía (otro import, otro nombre de variable, el mismo texto repetido).
- **Regla:** leer el fragmento real justo antes de editarlo; los reemplazos exigen coincidencia única y el script aborta si algo no coincide (nunca aplicar a medias en silencio). Ante un fallo, releer y editar a mano.
- Origen: restaurante-san-andres, sesión del 2026-10-06.

### L-058 · Reemplazo masivo que rompe sintaxis o ignora CRLF
- **Error:** un script que envolvía llamadas en una lambda dejó `await` dentro de una función no async, y los reemplazos con `\n` no coincidían en archivos CRLF.
- **Regla:** tras un cambio automático, compilar/testear antes de seguir; usar `\r?\n` en regex; sacar los `await` de la lambda antes de envolver.
- **Cómo verificarlo:** `npm test` y `npm run build` tras cada script.
- Origen: restaurante-san-andres, cierre de calidad del 2026-10-06.

### L-060 · Una carrera se demuestra primero: escribir el test que falla sin la protección
- **Error probable:** afirmar "FOR UPDATE evita el lost update" sin haber visto el error. Si el test no puede fallar, no prueba nada.
- **Regla:** por cada mecanismo de concurrencia (bloqueo, versión, SERIALIZABLE, orden de bloqueos) escribir dos tests: uno que **demuestra el bug** sin la protección
  (con una espera artificial dentro de la transacción para forzar el solapamiento) y otro que muestra que con la protección desaparece.
- **Cómo verificarlo:** Lab 1, `lab1-postgres-concurrencia/test/concurrencia.test.js` (lost update 10 → <1000 sin bloqueo, 1000 con `FOR UPDATE`; write skew; deadlock).
- Origen: Lab 1 (2026-10-07), PostgreSQL 18.4 real.

### L-061 · Reintentar 40001 y 40P01 es parte de la transacción, no un parche
- **Regla:** con `SERIALIZABLE` (o bloqueos en ciclo) PostgreSQL aborta una transacción con `40001`/`40P01` **por diseño**; el helper de transacciones debe reintentarla
  entera. Con orden consistente de bloqueos (p. ej. por `id` ascendente) el deadlock no ocurre. Las esperas para provocarlo deben superar `deadlock_timeout` (1 s por defecto).
- **Cómo verificarlo:** Lab 1, pruebas "write skew" y "deadlock por orden inverso".
- Origen: Lab 1 (2026-10-07).

### L-062 · Probar con el motor real no exige instalarlo: motores embebidos y limpieza en Windows
- **Regla:** si no hay Docker, un paquete que descarga el binario real (p. ej. `embedded-postgres` de npm) sirve para tests de integración en directorio temporal y puerto aleatorio.
  En Windows, `stop()` puede lanzar `EBUSY` al borrar la carpeta temporal aunque el servidor ya se detuvo: capturar solo ese código y comprobar con `tasklist` que no quedan procesos huérfanos.
  **En Linux:** el `EBUSY` no suele aparecer; los huérfanos se buscan con `pgrep -fa postgres`. Si hay Docker, Testcontainers es la opción estándar.
- Origen: Lab 1 (2026-10-07); en este equipo no hay Docker ni PostgreSQL instalados.

### L-063 · Los ejemplos numéricos de la documentación también se prueban
- **Error:** el ejemplo "3 × $1.250,50 con 10 % de descuento = $3.375,35" del prompt inicial estaba mal (correcto: **$3.376,35**). Lo detectó un test unitario del Lab 2 al convertir el ejemplo en aserción.
- **Regla:** todo ejemplo numérico que aparezca en una guía o prompt debe existir como test en algún proyecto de referencia; la aritmética de documentación no se confía a la memoria.
- **Cómo verificarlo:** `Linea_3_por_1250_50_con_10_por_ciento_da_3376_35` en `08-laboratorios/lab2-csharp-cobros`.
- Origen: Lab 2 (2026-10-07).

### L-064 · Procesos hijos que heredan tuberías cuelgan la lectura de su salida
- **Error:** un fixture de pruebas ejecutaba `pg_ctl start` con la salida redirigida y `ReadToEnd()`; el servidor arrancado heredó la tubería y la lectura no terminó nunca (la suite se colgó 10 minutos).
- **Regla:** a procesos que dejan un demonio en segundo plano (`pg_ctl start`, `docker run` sin `-d`, etc.) no se les redirige la salida; se usa `-l archivo` y se espera con tiempo límite (`WaitForExit(ms)` + `Kill`). Toda espera de proceso lleva timeout.
- Origen: Lab 2 (2026-10-07).

### L-065 · Configuración leída en `Program.cs` no se puede sobrescribir desde `WebApplicationFactory`
- **Regla:** en ASP.NET Core con hosting mínimo, `builder.Configuration` se lee antes de que `WithWebHostBuilder` aplique cambios; en los tests de API fijar la configuración con **variables de entorno** (`ConnectionStrings__Base`) antes de crear la fábrica, o inyectarla por servicios.
- Origen: Lab 2 (2026-10-07).

### L-066 · Aserciones sobre códigos de error, no sobre mensajes
- **Error:** un test esperaba el texto `foreign key` y falló porque el servidor responde en el idioma del equipo ("viola la llave foránea").
- **Regla:** comprobar el SQLSTATE (`23503` clave foránea, `23505` único, `23514` check, `40001` serialización, `40P01` deadlock) o el código del error de la aplicación, nunca el texto del mensaje.
- Origen: Lab 3 (2026-10-07).

### L-067 · Un respaldo no existe hasta que se restauró y se comparó
- **Regla:** todo respaldo lleva un manifiesto (conteos y SHA-256) que se verifica **antes** de restaurar; la restauración se hace en una transacción, reajusta las secuencias (`setval`) y compara conteos al final. La prueba real es: respaldar → provocar un desastre (borrar datos, eliminar una tabla) → restaurar → comparar con el estado original.
- **Límites conocidos:** un respaldo físico en frío exige detener el servidor; para respaldo en caliente y recuperación a un punto en el tiempo hacen falta `pg_basebackup` y archivado de WAL (no probados todavía, ver Lab 3 README).
- **Cómo verificarlo:** `08-laboratorios/lab3-respaldo-ci/test/respaldo.test.js`.
- Origen: Lab 3 (2026-10-07).

### L-068 · Un pipeline no ejecutado es una hipótesis
- **Regla:** el YAML del CI puede estar perfecto y no haberse ejecutado nunca. Mantener un script local equivalente (`npm run ci`) que se ejecuta de verdad y declarar explícitamente en el README qué piezas están "escritas pero no ejecutadas" (workflow, Dockerfile). Un pipeline falla rápido y marca como "no ejecutada" cada compuerta posterior.
- Origen: Lab 3 (2026-10-07).

### L-069 · Recargar datos no debe borrar el error de la acción anterior
- **Error:** la pantalla mostraba el error de red y, un instante después, la recarga de la lista exitosa lo ocultaba: el usuario nunca lo veía. Lo detectó el e2e "si la API falla…", no la revisión manual.
- **Regla:** el mensaje de error solo se limpia cuando una acción nueva del usuario tiene éxito, no cuando se refrescan datos de fondo. Todo estado de error tiene un test e2e que lo hace aparecer y comprueba que **sigue visible** y que el botón se rehabilita.
- **Cómo verificarlo:** Lab 4, `e2e.spec.js` "si la API falla, la pantalla muestra el error y sigue funcionando".
- Origen: Lab 4 (2026-10-07).

### L-070 · Un servidor HTTP que rechaza el cuerpo no debe destruir el socket antes de responder
- **Error:** al superar el máximo de cuerpo se hacía `req.destroy()`; el cliente veía `socket hang up` en vez de `413`.
- **Regla:** dejar de acumular, responder 413 con `Connection: close` y recién entonces cerrar. Probar los límites (415, 413, 400) con un cliente HTTP real, no solo con la función de validación.
- Origen: Lab 4 (2026-10-07).

### L-071 · Servir archivos: nunca pasar un Buffer por `JSON.stringify`
- **Error:** la página se devolvía como `{"type":"Buffer","data":[…]}`; los tests fallaron todos por timeout (síntoma lejano de la causa).
- **Regla:** ante una falla masiva con timeouts, mirar primero una sola petición con `curl -i` antes de tocar los tests. Un test de humo ("la página carga y tiene un `h1`") va primero en la suite.
- Origen: Lab 4 (2026-10-07).

### L-072 · Los e2e que comparten servidor no comparten datos
- **Error:** el test del doble clic usaba el "pedido 1" fijo; ya cobrado por el proyecto de escritorio, el de móvil esperaba un botón que no existía (30 s de timeout).
- **Regla:** cada test crea sus propios datos con nombre único y mide diferencias (`después − antes`), nunca valores absolutos de un servidor compartido. Para simular dos clics simultáneos usar `evaluate(b => { b.click(); b.click(); })`, porque `dblclick()` espera a que el botón siga actuable.
- Origen: Lab 4 (2026-10-07).

### L-073 · Verificar lo verificable de lo que no se puede ejecutar
- **Regla:** cuando un artefacto (workflow de CI, Dockerfile) no se puede ejecutar en el entorno, verificar al menos sus partes aisladas: sintaxis del YAML con un parser real y los comandos de cada etapa (p. ej. `dotnet publish -c Release`) en local. Declarar el resto como "pendiente externo" y revisar el resultado en el primer push, no asumirlo.
- Origen: Lab 3 (2026-10-07).

### L-074 · Los PRAGMA de SQLite valen por conexión; con un pool, un PRAGMA y la sentencia siguiente pueden no compartirla
- **Error:** un test hacía `PRAGMA foreign_keys = OFF` y luego un `INSERT` por el cliente del ORM (con pool). En el CI falló de forma
  intermitente con `FOREIGN KEY constraint failed`; en el equipo de desarrollo pasaba siempre y no se pudo reproducir.
- **Regla:** todo lo que dependa de un estado por conexión (PRAGMA, `SET` de sesión, transacciones manuales) se ejecuta en UNA conexión
  garantizada: conexión directa del driver (`node:sqlite`, `better-sqlite3`) o pool de tamaño 1. Un test intermitente solo en el CI no se
  "relanza y listo": se busca qué depende del entorno (núcleos, pool, orden, reloj) y se elimina esa dependencia.
- **Cómo verificarlo:** buscar `PRAGMA` en los tests; el CI debe pasar varias veces seguidas sin relanzar.
- Origen: restaurante-san-andres, commit 18 (primer CI en GitHub).

### L-075 · El color de marca se mide, no se elige a ojo: texto blanco sobre naranja no pasa AA
- **Error:** el primer instinto fue botón naranja `#E8590C` con texto blanco; medido da 3,6:1 (AA exige 4,5:1 en texto pequeño).
- **Regla:** al definir tokens, calcular el contraste de cada par texto/fondo y escribir en el propio CSS cuál se usa (texto sobre acento = tinta oscura, 5,0:1; acento como texto sobre claro = versión oscurecida `#C2410C`, 5,2:1). Un acento necesita dos variantes: relleno y texto.
- **Cómo verificarlo:** script de razón de contraste WCAG sobre los tokens, más axe en el e2e (ver L-059).
- Origen: sistema «Naranja señal», `09-diseno-visual/` (2026-10-07).

### L-076 · Una captura de móvil con Edge headless a menos de ~500 px recorta, no reacomoda
- **Error:** con `--window-size=390` la página parecía desbordar (tarjetas cortadas); el ancho real de maquetación era ~500 px y la captura solo recortaba. Además el plugin `playwright` no arrancó porque busca Chrome en una ruta que no existe.
- **Regla:** antes de "arreglar" un desborde visto en captura, confirmar el ancho real de la ventana; probar el móvil a 500 px o con emulación de dispositivo. Si Playwright no tiene Chrome, usar Edge headless (`msedge --headless=new --screenshot=…`) o `npx playwright install chrome`.
  **En Linux:** `npx playwright install --with-deps chromium` y capturar con Playwright (permite viewport real de 390 px y emulación de dispositivo), o `chromium --headless=new --screenshot=… --window-size=1280,900 file://…`. Requiere Node/npx en el PATH.
- Origen: `09-diseno-visual/` (2026-10-07).
- **Corrección (2026-11-04, Linux):** con Playwright a 390 px reales, `muestra.html` medía 492 px de ancho mínimo: el "ancho mínimo de Edge" era en realidad un desborde de la página (columna de grilla `1fr` con una tabla `nowrap` dentro; arreglo `minmax(0, 1fr)`). La regla se amplía: **medir** `document.documentElement.scrollWidth` contra el ancho de la ventana antes de atribuir un desborde a la herramienta. Ver `10-entornos/linux.md` §4.
- **Corrección (2026-11-24):** en emulación móvil (`isMobile`), `innerWidth` crece hasta el contenido: medir contra `page.viewportSize().width`, no contra `innerWidth` (L-142).
- **Se repitió (Enterprice-portafolio, 2026-12-06, Windows):** tarjetas en grilla `md:grid-cols-2` cortadas a 390 px con la medición en 0: el desborde estaba dentro de un `<main>` con `overflow-y-auto` (el documento no se ensancha). Regla agregada: medir `scrollWidth - clientWidth` también en cada contenedor con scroll propio y sus hijos; la columna de grilla siempre `minmax(0, 1fr)`, también la columna única de móvil. Si el plugin de Playwright no encuentra Chrome, `playwright-core` con `executablePath` al Chromium ya descargado en `%LOCALAPPDATA%\ms-playwright` sirve sin instalar nada.

### L-077 · Un acento usado en todos los botones deja de ser señal
- **Error:** al aplicar «Naranja señal» a Cocina, los 7 botones de acción salieron naranjas; en la captura la pantalla gritaba y no se veía qué hacer primero.
- **Regla:** el acento marca **una** cosa por zona (aquí: la barra y el botón del pedido que sigue en cada columna); el resto, contorno neutro. Revisar la captura contando cuántos elementos usan el acento: si son más de uno o dos por vista, está decorando.
- **Cómo verificarlo:** captura con datos reales (varios pedidos), no con un solo caso.
- Origen: prueba en Cocina de restaurante-san-andres (2026-10-07).

### L-078 · "Esperar a que terminen las animaciones" no sirve si todavía no empezaron: se congelan
- **Error:** una prueba de accesibilidad (axe) esperaba a que las animaciones finitas terminaran antes de medir. Justo después de navegar la lista de
  animaciones estaba vacía, la espera pasaba de inmediato y se medía a mitad de un fade-in (contraste mal): falló 1 de cada 6 veces en una pantalla.
- **Regla:** las pruebas que miden estilos (contraste, posiciones, capturas) congelan animaciones y transiciones (`animation: none; transition: none`)
  y esperan dos cuadros de dibujo, en vez de esperar a que "terminen". Una condición del tipo "todos los X cumplen" sobre una lista que puede estar
  vacía se cumple trivialmente. Una prueba intermitente se repite 20+ veces (`--repeat-each`) antes y después del arreglo.
- **Cómo verificarlo:** `playwright test --repeat-each=24` sobre la prueba sospechosa: 24 de 24.
- Origen: restaurante-san-andres, commit 19 (e2e de accesibilidad).

### L-079 · Un temporizador `async` puede solaparse consigo mismo; y un test de carrera debe fallar sin el arreglo
- **Error:** un `setInterval(async …)` que consulta la base cada 30 s dejó dos ejecuciones en vuelo cuando la consulta tardó más que el intervalo. La primera cerró el
  stream; la segunda, al fallar, llamó a `controller.error()` y descartó el aviso que aún no se había leído. El primer test que escribí pasaba igual, porque ya
  había una lectura pendiente que recibía el mensaje a tiempo.
- **Regla:** en un temporizador asíncrono, no iniciar otra ejecución mientras la anterior sigue (bandera + `finally`). Y todo test de una carrera se prueba **sin** el arreglo
  (debe fallar) y se repite con él; si pasa en los dos casos, no reproduce nada: ajustar el orden (aquí, dejar terminar las dos ejecuciones antes de leer).
- **Cómo verificarlo:** `git stash` del arreglo, correr el test (rojo), restaurar (verde), repetir 5+ veces.
- Origen: restaurante-san-andres, commit 20 (SSE de `/api/events`).

### L-080 · "Fix available" de `npm audit` no significa seguro: puede ser un downgrade
- **Error:** `npm audit fix` resolvió una cadena de avisos de producción bajando `prisma` a una versión vieja (fuera del rango del aviso) y dejó el cliente en otra, con
  los motores desparejados. Los `--force` proponían además bajar `concurrently`, `electron-builder` y `eslint-config-next` a versiones anteriores.
- **Regla:** antes de aceptar un `npm audit fix`, comparar el `package-lock.json` (versiones que suben y que bajan) y, si algo baja, buscar otra vía:
  `overrides` sobre la dependencia transitoria afectada, o documentar el riesgo aceptado (qué es, dónde corre, cuándo revisar). Separar siempre producción
  (`--omit=dev`) de desarrollo.
- **Cómo verificarlo:** `git diff package-lock.json` y `npm ls <paquete>` tras el arreglo; `prisma validate`/`generate`, tests, build y e2e en verde.
- Origen: restaurante-san-andres, commit 21 (AT-37).

### L-081 · Renombrar el comercio: los valores por defecto viven también en los archivos ya creados
- **Error (evitado):** al pasar de "Restaurante San Andrés" a "AKROS Café", cambiar solo los valores por defecto del código no alcanza: el `config.json` de una instalación existente
  conserva el nombre viejo (los defectos solo rigen para instalaciones nuevas) y la carpeta de datos de una app de escritorio puede derivar del nombre del paquete o del producto.
- **Regla:** antes de renombrar, buscar el nombre en TODO (tickets, instalador, acceso directo, servicio, pantalla de carga, ejemplos, seed, tests y e2e que buscan el título) y decidir qué
  NO cambia (`name`, `appId`, carpeta de datos: cambiarlos instala como programa distinto o "pierde" la base). Fijar la carpeta de datos explícitamente, y migrar al arrancar solo los valores
  que sigan siendo exactamente los de ejemplo viejos (lo que el comercio editó no se toca). El título que buscan los e2e cambia en el mismo commit que la pantalla.
- **Cómo verificarlo:** test de la función de migración (viejo→nuevo, editado→intacto, sin sección→sin error); instalar el nuevo sobre el viejo y comparar la base antes y después.
- Origen: restaurante-san-andres, commit del cambio de marca (PR #14/#15, 2026-10-07).

### L-082 · Un test que recorre el tiempo paso a paso es lento en el CI: saltar el reloj
- **Error:** un test avanzaba 12 h de reloj simulado en pasos de 30 s (~1.440 ejecuciones asíncronas con verificación criptográfica real): 0,3 s en la PC de desarrollo, más de 20 s en el
  runner del CI con cobertura. Se cortó por tiempo y, al quedar una conexión abierta, hizo fallar en cascada a otros 4 tests.
- **Regla:** para probar un vencimiento no se recorre el tiempo: se adelanta el reloj de un salto (`vi.setSystemTime`) y se deja correr un solo ciclo. Un test que falla "en cadena"
  es señal de recursos que no se liberaron: buscar el primero que cayó.
- **Cómo verificarlo:** correr la suite con cobertura (como el CI) y mirar la duración por test; ninguno cerca del límite.
- Origen: restaurante-san-andres, commit 20 (SSE de `/api/events`), PR #16.

### L-083 · Un pool de conexiones sin manejador de `'error'` tumba el proceso cuando el servidor corta una conexión ociosa
- **Error:** en Linux, el Lab 1 pasaba 12/12 pero vitest reportaba una excepción no capturada `57P01` (*terminating connection due to administrator command*) al detener PostgreSQL. El `Pool` de `pg` re-emite el error de un cliente ocioso como evento `'error'` y, sin manejador, Node lo trata como excepción no capturada. En Windows no apareció (otro orden de cierre de sockets): era un defecto latente.
- **Regla:** todo pool de conexiones lleva manejador de error (`pool.on('error', …)` en `pg`; equivalentes en otros drivers) que registra y no tumba el proceso. Esto vale también en producción: un reinicio de la base o un corte de red hace lo mismo. Al detener el servidor en tests, se cierra primero el pool.
- **Cómo verificarlo:** detener la base con el pool abierto (o `pg_terminate_backend`) y comprobar que el proceso sigue vivo; en tests, la salida no muestra `Unhandled Errors`.
- Origen: Lab 1 re-ejecutado en Linux (2026-11-04).

### L-084 · Código "probado" en un solo sistema puede tener el sistema fijo adentro
- **Error:** al mudar a Linux, el Lab 3 falló entero: `servidor.js` tenía fija la carpeta `windows-x64` y los binarios `.exe`. Además, su test del pipeline pasaba `'"process.exit(3)"'` con comillas internas: con `shell: true` (Windows) el shell las quitaba; sin shell, `node` evaluaba un texto y salía con 0, y el test fallaba. El Lab 2 (C#) tiene el mismo problema de rutas.
- **Regla:** rutas, extensiones y nombres de plataforma se derivan del sistema (`process.platform`/`arch`, `RuntimeInformation`, `pathlib`); procesos hijos sin shell y argumentos sin comillas internas; si un sistema exige shell, solo ese. "Validado" significa "validado en este sistema": anotar dónde se probó.
- **Cómo verificarlo:** `grep -rnE '\.exe|windows-x64|[A-Z]:\\|shell: true' --exclude-dir=node_modules .` en el código de un laboratorio o proyecto antes de declararlo multiplataforma; correr la suite en el otro sistema (o en CI con matriz de sistemas).
- Origen: Labs 2 y 3 en Linux (2026-11-04). Reglas generales en `10-entornos/README.md`.

### L-085 · Una herramienta instalada para el usuario puede no existir para los procesos que lanza el agente
- **Error:** `npx` "no existía" para Claude Code y el servidor MCP `playwright` no conectaba, aunque nvm y Node estaban instalados: nvm se carga desde `~/.bashrc`, que solo leen los shells interactivos.
- **Regla:** antes de concluir que algo no está instalado, buscarlo (`ls ~/.nvm ~/.dotnet ~/.pyenv`, `type -a`), y comprobar la herramienta desde un shell **no interactivo** (`bash -c 'command -v npx'`), que es lo que ven el agente y los plugins. Para que la vean, cargarla desde el perfil de sesión (`~/.profile`) o enlazarla en una carpeta del PATH; mientras tanto, cargarla explícitamente en cada comando.
- **Cómo verificarlo:** `bash -c 'command -v npx'` devuelve una ruta y, al reiniciar Claude Code, el MCP `playwright` conecta.
- Origen: mudanza a Linux (2026-11-04). Detalle en `10-entornos/linux.md` §1.
- **Se repitió (Puente, 2026-12-06):** un *hook* `pre-push` corría `cargo fmt --check`; sin `~/.cargo/bin` en el PATH
  del shell no interactivo, el comando fallaba y el *hook* informaba «el código no está formateado», un motivo falso.
  Regla extra: un script que depende de una herramienta comprueba primero que exista (`command -v cargo`) y da **ese**
  error; agregar la ruta estándar de instalación (`PATH="$HOME/.cargo/bin:$PATH"`) sirve en Linux y en Git Bash de Windows.

### L-086 · Los e2e sobre un build de producción prueban el último build, no la rama en la que estás
- **Error:** al revisar `master`, 2 de 36 e2e fallaron con un 500 (`PrismaClientValidationError`: campo `estacion` desconocido). El código de `master` no tenía ese campo: el e2e levanta `next start`, que sirve la carpeta `.next` del último `npm run build`, hecho minutos antes en otra rama; el cliente Prisma sí era el de `master`. Mezcla de dos ramas que no existe en ningún lado; casi lo reporto como un bug de lo combinado.
- **Regla:** al cambiar de rama, regenerar todo lo derivado antes de probar: cliente del ORM (`prisma generate`), build (`npm run build`) y cualquier artefacto que lean los e2e. Un fallo de e2e justo después de cambiar de rama se reproduce con build limpio antes de atribuírselo al código.
- **Cómo verificarlo:** el error menciona algo que `git grep` no encuentra en la rama actual → artefacto viejo. Comparar la hora de `.next/BUILD_ID` con la del `git checkout`; con build nuevo, los 36 e2e pasaron.
- Origen: restaurante-san-andres, revisión de los PR #23–#31 (2026-11-04).

### L-087 · Las librerías HTTP registran la URL completa: ahí viajan tus secretos
- **Error:** `httpx` escribe en nivel INFO `HTTP Request: POST https://api.telegram.org/bot<TOKEN>/sendMessage`. La URL de Telegram lleva el token del bot y la de Gemini Vision la clave de la API en la consulta: los secretos terminaban en los logs sin que nadie los hubiera escrito.
- **Regla:** al configurar el registro de la aplicación, subir `httpx` y `httpcore` a WARNING; antes de afirmar «los logs no tienen secretos», comprobarlo con un token de mentira. Los secretos que van en la URL son la parte frágil: preferir encabezados.
- **Cómo verificarlo:** `test_REGRESION_los_registros_no_filtran_el_token_del_bot_ni_claves_en_las_urls` (falla si se quita el silencio).
- Origen: crm, 2026-10-15.

### L-088 · Los tests de componentes en jsdom no ven lo que rompe en un navegador real
- **Error:** una pantalla quedaba en blanco en Edge (`destroy is not a function`): un `useEffect(() => ref.current?.scrollIntoView(...))` devolvía el resultado de la llamada y React 19 lo tomó por una función de limpieza. En jsdom `scrollIntoView` está simulado y los 61 tests pasaban.
- **Regla:** un `useEffect` no devuelve nada salvo su limpieza (usar llaves: `() => { …; }`). Toda pantalla se recorre en un navegador real (Playwright con Edge si no hay Chrome) contra el backend real; las capturas y los errores de consola (`pageerror`) se miran, no solo el `pass`.
- **Cómo verificarlo:** `panel/e2e/panel.spec.ts` (16 pruebas) y un `page.on("pageerror")` en la depuración.
- Origen: crm, panel, 2026-10-15.

### L-089 · El control de origen (CSRF) detrás de un proxy HTTPS rechaza todo en producción
- **Error:** comparar `Origin` (`https://panel…`) con el esquema que ve el servidor (`http`, el proxy termina el HTTPS) hace que **todos** los envíos den 403 en producción; en desarrollo no se nota porque no hay proxy.
- **Regla:** con un proxy propio declarado (`TRUST_PROXY`) tomar el esquema de `X-Forwarded-Proto` (el último valor, solo `http`/`https`) y declarar además el origen público en la lista de orígenes permitidos; sin proxy declarado, ignorar ese encabezado. Probar explícitamente el escenario «detrás de un proxy» antes de desplegar.
- **Cómo verificarlo:** `test_detras_del_proxy_https_el_origen_publico_se_acepta_solo_con_el_proxy_declarado`.
- Origen: crm, despliegue, 2026-10-15.

### L-090 · Un doble de prueba reemplaza solo la SALIDA a la red, no la interpretación de la entrada
- **Error:** el adaptador simulado devolvía `None` al interpretar un update de Telegram; el webhook lo descartaba como «ignorado» y el test de punta a punta pasaba sin ejercitar el motor. Se notó porque «el bot no contestaba».
- **Regla:** al simular un canal, heredar del adaptador real y sobrescribir únicamente el envío. Un test de punta a punta debe afirmar una consecuencia visible (una respuesta, un pedido creado), no solo un código 200.
- **Cómo verificarlo:** `tests/api/test_e2e_webhook.py` (`TelegramSinRed`).
- Origen: crm, 2026-10-15.

### L-091 · Una validación de seguridad que solo avisa es una puerta abierta
- **Error:** la validación de la firma de los webhooks de Meta detectaba la firma falsa, escribía un aviso y dejaba pasar el mensaje (y además registraba la firma esperada, que sirve para falsificar ese cuerpo).
- **Regla:** validar = rechazar (403), fallando cerrado ante secreto ausente, firma ausente o distinta; nunca registrar el valor esperado. Revisar el código heredado buscando `return` justo después de un `logger.warning` en las comprobaciones de seguridad.
- **Cómo verificarlo:** `tests/api/test_webhooks.py` (firma ausente, vacía, falsa y de cuerpo alterado → 403).
- Origen: crm, revisión del código heredado, 2026-10-14.

### L-092 · Un servidor de prueba descartable debe tener todo dentro de su directorio temporal
- **Error:** 146 tests con PostgreSQL pasaban en Windows y fallaban en el CI de Linux: `pg_ctl start` no podía crear el socket en `/var/run/postgresql` (el usuario del runner no escribe ahí). El helper redirigía la salida a `DEVNULL`, así que el log no mostraba la causa, y el CI estuvo en rojo desde el primer push sin que nadie lo ejecutara ni mirara.
- **Regla:** datos, log y socket (`unix_socket_directories`) dentro del directorio temporal del test; al fallar el arranque, mostrar el log del servidor. Un CI "escrito" no cuenta como hecho: ejecutarlo en el primer push y mirar el resultado.
- **Cómo verificarlo:** `gh run list` en verde; test del helper en Linux (CI) y en Windows.
- Origen: crm (Gestion-bots), CI, 2026-10-15.

### L-093 · Un procesador de cola que atrapa todo error convierte un bug en un «reintento» silencioso
- **Error:** el proceso que vacía la cola de exportación atrapaba cualquier excepción para no frenar al resto. Un error de código (`estado.nombre`, atributo que no existe) quedó como «Google falló, reintentar» y el primer test solo mostraba «0 filas exportadas», sin pista del motivo.
- **Regla:** en un procesador de cola, además de reintentar, **registrar el motivo** (log y columna `ultimo_error`) y escribir al menos una prueba que afirme el resultado esperado (la fila escrita), no solo que «no explotó». Al depurar, mirar primero el motivo guardado, no el síntoma.
- **Cómo verificarlo:** `tests/servicios/test_sheets.py::test_la_fila_exportada_lleva_los_datos_del_pedido` y, al fallar, el log `Exportación N falló (intento k): …`.
- Origen: crm, hoja de Google por canal, 2026-10-15.

### L-094 · El archivo de secretos se agrega a `.gitignore` ANTES de crearlo
- **Error:** `deploy/.env` (contraseñas, clave maestra) no figuraba en `.gitignore`; se notó al ir a crearlo para probar el despliegue. Un `git add -A` lo habría subido.
- **Regla:** al crear el archivo que lleva secretos, primero verificar con `git check-ignore -v <ruta>`; si no devuelve nada, ignorarlo y recién entonces crearlo. Dejar `.env.example` versionado.
- **Cómo verificarlo:** `git check-ignore -v deploy/.env` muestra la regla; `git status` no lista el archivo.
- Origen: crm, prueba local del despliegue con Docker, 2026-10-15.

### L-095 · Al restringir un permiso, los tests viejos pasan al rol nuevo (no se relaja la política) y se prueba también lo que sigue permitido
- **Error:** al pasar la edición de la configuración de «admin del cliente» a «solo superadmin», 18 tests que editaban con el admin empezaron a fallar con 403. La tentación es devolver el permiso para que pasen; lo correcto es que esos tests editen con el rol nuevo. Además, un reemplazo masivo de texto (`admin_a.` por `soporte_a.`) tocó también `mundo.admin_a.id` (un objeto, no el cliente HTTP) y hubo que corregirlo a mano.
- **Regla:** (1) cambiar la política primero en la matriz de permisos y dejar que los tests fallen; (2) migrar cada test al rol que ahora tiene el permiso; (3) agregar pruebas de lo denegado (403 y que **nada cambió**), de lo que **sigue permitido** (para no bloquear de más), y de que un cambio de plan surte efecto **en la misma sesión**; (4) las pruebas de aislamiento entre clientes deben seguir sin volverse vacías (contar cuántas respuestas son 404); (5) tras un reemplazo masivo, buscar con grep los identificadores parecidos que no debían cambiar.
- **Cómo verificarlo:** `tests/api/test_matriz_permisos.py`, `test_permisos_soporte.py`, el contador `no_encontradas >= 18` de `test_aislamiento_api.py` y, en el panel, que el e2e confirme el 403 llamando a la API sin pasar por la pantalla.
- Origen: crm, permisos de soporte y autogestión del catálogo, 2026-10-15.

### L-096 · Una suposición sobre un servicio externo se comprueba con UNA llamada real antes de construir y documentar sobre ella
- **Error:** se diseñó, implementó, probó (con un doble) y documentó «la plataforma crea la hoja de Google con una cuenta de servicio; ocupa su Drive, 15 GB gratis». Con la cuenta real, la primera llamada dio 403 y el diagnóstico mostró `storageQuota.limit = 0`: una cuenta de servicio no puede ser dueña de archivos. Hubo que rehacer el servicio, la API, el panel, las pruebas y la documentación («vincular una hoja existente»).
- **Regla:** antes de apoyar un diseño en una capacidad del proveedor (cuotas, permisos, propiedad de recursos, límites), hacer **una llamada de humo real** con la cuenta real (crear, escribir, leer, borrar) y anotar el resultado. Un doble de pruebas valida TU lógica, no las reglas del proveedor. No escribir en la documentación cifras o garantías del proveedor sin haberlas visto.
- **Cómo verificarlo:** existe un guion de humo (crear/escribir/leer/borrar) corrido contra la cuenta real antes de dar la función por terminada; la documentación cita lo comprobado y la fecha.
- Origen: crm, hoja de Google por canal, 2026-10-15.

### L-097 · El token se valida con el mismo reloj que el resto del sistema
- **Error:** las pruebas controlaban el tiempo con un `IReloj` inyectado, pero `JwtBearer` valida `nbf`/`exp` con el reloj del sistema operativo: todos los tokens daban 401 («not valid before»). Dos nociones de «ahora» en el mismo programa.
- **Regla:** configurar `LifetimeValidator` con el reloj inyectado. Así el vencimiento (15 min, 7 días) se prueba de forma determinista. Y el rol/estado/«generación de sesión» se leen de la base en cada petición; el token no es la verdad (L-021).
- **Cómo verificarlo:** `El_token_de_acceso_dura_15_minutos_y_despues_hay_que_renovar` (crm/club: Gestion-canchas).
- Origen: Gestion-canchas, API v1, 2026-10-16.

### L-098 · `EF.Functions.ILike` de Npgsql no escapa `%` ni `_` por defecto
- **Error:** al escapar los comodines del texto buscado con `\`, la búsqueda de «%» no encontraba nada: el proveedor genera `ILIKE` sin carácter de escape. Un buscador sin escape devuelve «todo» ante un `%`.
- **Regla:** pasar siempre el tercer argumento (`ILike(col, patron, "\\")`) y escapar `\`, `%` y `_` en el servidor; probar con `%`, `_` y una cadena de inyección.
- **Cómo verificarlo:** `La_busqueda_trata_los_comodines_como_texto_y_no_se_deja_inyectar`.
- Origen: Gestion-canchas, 2026-10-16.

### L-099 · EF Core no traduce `new Registro(entidad, …)` en una consulta compuesta
- **Error:** `join … select new FilaReserva(r, c.Nombre, cl.Nombre)` con un `record` posicional lanzó «LINQ expression could not be translated» en ejecución; compilaba y el flujo feliz de dominio pasaba.
- **Regla:** en proyecciones intermedias usar inicializadores de miembro (`new Fila { R = r, … }`) o tipos anónimos; todo endpoint de lectura tiene al menos una prueba contra el motor real, porque el error aparece recién al ejecutar.
- **Cómo verificarlo:** una prueba por endpoint de lectura contra PostgreSQL real; el error de traducción aparece al ejecutar, no al compilar.
- Origen: Gestion-canchas, 2026-10-16.

### L-100 · `UseExceptionHandler` borra los encabezados ya puestos
- **Error:** el `X-Correlation-Id` asignado al comienzo desaparecía en las respuestas 500 (el middleware limpia los encabezados antes de responder), justo cuando más se necesita para rastrear el error.
- **Regla:** poner encabezados transversales dentro de `Response.OnStarting`. Verificarlo en el camino de error, no solo en el 200.
- **Cómo verificarlo:** una prueba de la ruta de error (500) que compruebe que el encabezado sigue presente. Para arrancar un servidor de apoyo sin colgar la shell ver L-054 y L-064.
- Origen: Gestion-canchas, 2026-10-16.

### L-101 · «Los tests pasan» no es un argumento sobre el diseño
- **Error:** ante la pregunta «¿las clases tienen demasiada responsabilidad?», se propuso refactorizar todo menos `Reserva`, con la excusa *«dividirla más sería sobre-ingeniería, y los 279 tests ya protegen su comportamiento»*. Un test verde prueba que el código hace lo pedido, no que esté bien repartido; usar la red de seguridad como razón para **no** refactorizar invierte su propósito. Además, nadie había medido nada: al revisar con criterios aparecieron problemas no señalados (`CatalogoServicio` con 6 agregados, `IConsultas` con 15 métodos, 11 firmas con más de 3 parámetros, 2 clases en un archivo).
- **Regla:** la revisión de responsabilidades es una compuerta propia, distinta de las pruebas funcionales (`02-arquitectura/04-revision-de-responsabilidades.md`). Se decide **midiendo** (7 señales + umbrales), se informa todo lo encontrado aunque no se haya preguntado, y lo medible se convierte en **pruebas de arquitectura** que se vio fallar (L-059). Un hallazgo no se descarta por «los tests pasan»: se corrige o se registra en `docs/deuda-tecnica.md` con motivo de negocio/riesgo y fecha, y lo decide el dueño del producto.
- **Cómo verificarlo:** `ArquitecturaTests` (parámetros ≤ 3, colaboradores ≤ 10, interfaces de lectura ≤ 8 métodos, una clase por archivo, dependencias entre capas); introducir a propósito una violación y comprobar que falla.
- Origen: Gestion-canchas, refactorización de responsabilidades, 2026-10-16.

### L-102 · Un logo con fondo propio casi igual al de la pantalla desaparece
- **Error:** el logo «oscuro» de ZainSoft (icono casi negro `#111` + «Zain» en blanco) se puso sobre el fondo negro verdoso de la portada y de la barra lateral: el icono «ZS» quedó invisible y solo se leía «ZainSoft». En el código estaba «bien»; se vio recién en la captura.
- **Regla:** sobre fondos oscuros usar la **píldora blanca** con el logo completo (`.logo-insignia`, como en el sitio de ZainSoft) en vez de la variante «dark». Todo recurso de marca se mira en captura sobre cada fondo donde va a vivir (claro, oscuro, barra lateral, portada).
- **Cómo verificarlo:** capturas de la portada y de la barra lateral en escritorio y móvil, claro y oscuro (`09-diseno-visual/01` §4).
- Origen: Gestion-canchas, frontend v1, 2026-10-17.
- **Se repitió (App para editar pdf, 2026-11-24):** muestras de color negras y gris oscuro con borde `rgb(0 0 0 / 0.25)`
  desaparecían en tema oscuro; cambiar el borde a `--linea-fuerte` tampoco alcanzaba (#3A3F49 contra un negro claro
  #3A3D42). Se vio en la captura de móvil oscuro. Arreglo general para cualquier muestra de color: aro
  `color-mix(in srgb, var(--tinta) 35%, transparent)`, que se invierte solo con el tema. La regla vale para **todo
  elemento cuyo color elige el usuario**, no solo para logos: probarlo con el más oscuro y el más claro en ambos temas.

### L-103 · «Ya está corriendo» decidido por un archivo de PID da falsos positivos
- **Error:** `scripts/iniciar-dev.ps1` saltaba el arranque de PostgreSQL porque existía `postmaster.pid`, pero el servidor había muerto con la sesión anterior; la API fallaba con «conexión denegada» al migrar.
- **Regla:** un script de arranque comprueba el **puerto** (o el proceso), no solo un archivo de PID, y borra el PID huérfano.
- **Cómo verificarlo:** apagar la base sin `pg_ctl stop` (dejar el PID) y volver a ejecutar el script: debe levantarla.
- Origen: Gestion-canchas, frontend v1, 2026-10-17.

### L-104 · Un campo numérico vacío se convierte en 0 sin avisar (`Number('')`)
- **Error:** el formulario de alta de cancha enviaba la tarifa vacía como `0` (`Number('') === 0`) y la API la aceptaba: se podía crear una cancha gratis por olvido. Se vio al mirar la captura del formulario con el error del servidor, que solo mencionaba el nombre.
- **Regla:** en formularios, un campo numérico vacío es «falta», no cero: validar antes de convertir y no enviar. El servidor valida igual (defensa final), pero la pantalla no debe fabricar valores. Si la API acepta 0 como válido, decidirlo con el dueño del producto.
- **Cómo verificarlo:** prueba que deja el campo vacío, envía y comprueba que se avisa en el campo y que **no salió ninguna petición** (`Una tarifa vacía no se envía como 0`).
- Origen: Gestion-canchas, frontend ABM de canchas, 2026-10-17.

### L-105 · Un importe con centavos se muestra siempre con dos decimales, y el test lo ancla
- **Error:** el formateador `Intl.NumberFormat` con `minimumFractionDigits: 0` mostraba `$ 2.250,5` por 2250,50 pesos. La prueba unitaria `expect(pesos(1250.5)).toContain('1.250,5')` **pasaba con el defecto** (también está contenido en `1.250,50`) e incluso lo consagraba. Lo encontró una prueba e2e leyendo la pantalla.
- **Regla:** dinero con centavos = exactamente 2 decimales (sin centavos solo si es entero). Las pruebas de formato comparan el texto **completo y anclado** (`toMatch(/1\.250,50$/)`), nunca `toContain` de un prefijo.
- **Cómo verificarlo:** prueba `REGRESIÓN:` con 2250,5 y 125,05; mutar el formateador a 0 decimales mínimos y ver que falla.
- Origen: Gestion-canchas, e2e del frontend, 2026-10-19.

### L-106 · Una mutación invalida TODAS las consultas que su efecto cambia (y una e2e lo demuestra)
- **Error:** crear una reserva con un cupón consumía el cupón en el servidor, pero la consulta `cupones` seguía en caché: la pantalla lo seguía ofreciendo y elegirlo habría dado 409 `cupon_usado`. Igual con cancelar (devuelve el cupón) y completar (acredita puntos, emite cupones). Con servidores simulados las pruebas unitarias no lo ven: el simulado nunca cambia solo.
- **Regla:** al escribir una mutación se lista qué datos del servidor cambian como efecto (no solo el recurso principal) y se invalidan todos. Los efectos cruzados se verifican contra la API real, de punta a punta, antes de declarar el módulo terminado.
- **Cómo verificarlo:** e2e que usa el cupón y vuelve a abrir el panel de reserva: la opción ya no está. Quitar la invalidación y ver que falla.
- Origen: Gestion-canchas, e2e del frontend, 2026-10-19.

### L-107 · `key={valorDelServidor}` remonta el componente y borra su feedback
- **Error:** el formulario de cobro usaba `key={reserva.saldo}` para reiniciar el monto propuesto. Al registrar un cobro el saldo cambia, el formulario se remontaba y el aviso «Cobro registrado.» desaparecía antes de verse: la persona no sabía si había funcionado. Las pruebas unitarias no lo detectaron porque el simulado no cambia el saldo.
- **Regla:** no reiniciar estado con `key` atada a datos que la propia acción modifica. Derivar el valor propuesto (`editado ?? saldoVigente`, con `null` = «no tocado») y dejar el componente montado.
- **Cómo verificarlo:** e2e que cobra y espera el aviso de éxito con el saldo ya actualizado.
- Origen: Gestion-canchas, e2e del frontend, 2026-10-19.

### L-108 · En PowerShell, `Start-Process -Wait` espera a los hijos y el stderr de una herramienta aborta con `Stop`
- **Error:** `scripts/e2e.ps1` se colgó: `Start-Process pg_ctl start -Wait` no vuelve porque espera también a los procesos `postgres` que dejó; y con `$ErrorActionPreference = 'Stop'` un aviso por stderr de Playwright (`NO_COLOR`/`FORCE_COLOR`) se convirtió en error y abortó la corrida, dejando procesos huérfanos. Amplía L-064.
- **Regla:** arrancar servicios sin `-Wait` y **esperar al puerto** con tiempo máximo; apagar igual (esperar a que desaparezca `postmaster.pid`). Alrededor de herramientas que escriben por stderr, usar `Continue` y decidir por el código de salida. Todo en `try/finally` para no dejar la base ni la API encendidas.
- **Cómo verificarlo:** ejecutar el script dos veces seguidas y comprobar que no quedan procesos `postgres` ni `dotnet`.
- Origen: Gestion-canchas, e2e del frontend, 2026-10-19.

### L-109 · Con selector de tema manual, nada puede depender solo de `prefers-color-scheme`
- **Error:** al agregar «claro / oscuro / dispositivo», el logo seguía cambiando con `<picture><source media="(prefers-color-scheme: dark)">`: elegir «claro» en un dispositivo oscuro dejaba un logo de fondo oscuro sobre fondo claro. Igual les pasa a `color-scheme` (campos nativos: fecha, desplegables, barras de desplazamiento), `meta theme-color` y cualquier imagen o `<canvas>` con variante oscura.
- **Regla:** el tema vive en **un** atributo (`<html data-tema>`; sin atributo manda el sistema) y todo lo que cambia con el tema se resuelve con los mismos selectores (`:root:not([data-tema="claro"])` dentro del `@media` y `:root[data-tema="oscuro"]`), nunca con `media` de HTML. El bloque oscuro se declara dos veces (el CSS no permite compartirlo) y **una prueba compara ambos bloques**. La elección se aplica antes de pintar con un script externo en `<head>` (sin CSP `unsafe-inline`) y se guarda con `try/catch` (almacenamiento bloqueado).
- **Cómo verificarlo:** (a) e2e que lee el color de fondo calculado con el sistema en claro y en oscuro y elige cada opción, y que recarga para comprobar la persistencia; (b) prueba de paridad de bloques que se vea fallar al alterar un color; (c) capturas de las pantallas principales en ambos temas y en móvil y escritorio.
- Origen: Gestion-canchas, tema claro/oscuro, 2026-10-19.

### L-110 · No se describe lo que acepta un endpoint sin leer su validador o probarlo
- **Error:** al proponer la pantalla de clientes se afirmó que para alguien sin cuenta «alcanza con el nombre». La API exige además email o teléfono (`ClienteComandoValidador`). Se corrigió al leer el contrato antes de escribir el formulario, pero la afirmación ya se había dicho a la persona que decide el producto. Algo parecido pasó con la clave en que el servidor devuelve un error de regla (`campos.email`, no una clave vacía).
- **Regla:** al planear una pantalla o proponer una funcionalidad sobre una API existente, primero se lee el validador y los tests del endpoint (o se le pega una vez) y recién después se describe qué acepta, qué exige y en qué campo devuelve cada error. Lo que no se verificó se dice como suposición.
- **Cómo verificarlo:** el formulario se escribe contra el contrato leído y hay un test con la **forma real** del error del servidor; una llamada de prueba a la API real confirma las claves de `campos`.
- Origen: Gestion-canchas, pantalla de clientes, 2026-10-19.

### L-111 · Al agregar baja lógica a una entidad, se revisan TODAS las pantallas que la consumen
- **Error:** al construir el ABM de premios se halló que la pantalla de puntos del personal ofrecía premios desactivados con el botón de canjear habilitado: la API devuelve todos al personal (para poder reactivarlos) y el front no filtraba. Ya había pasado una semana antes con los elementos prestables en el panel de reserva. Mientras no existía el ABM, los desactivados «no existían en la práctica» y nadie lo notó.
- **Regla:** cuando una entidad gana un estado inactivo (o una pantalla para crearlo), se listan sus consumidores (`grep` del hook o del endpoint) y cada uno decide explícitamente qué hace con los inactivos; lo que se ofrece para una acción filtra por activo. Un rol puede recibir más datos que otro de la misma ruta: el filtro de seguridad no sustituye al de usabilidad.
- **Cómo verificarlo:** una prueba por consumidor con un inactivo en el servidor simulado (`REGRESIÓN: un premio desactivado no se ofrece…`) que se vea fallar al quitar el filtro; y un escenario e2e que desactiva y comprueba que la otra pantalla deja de mostrarlo.
- Origen: Gestion-canchas, ABM de premios (y antes de elementos), 2026-10-19. Tercera aparición: la pantalla de puntos también anunciaba reglas de racha desactivadas; esta vez el `grep` de consumidores se hizo antes de escribir el ABM y la prueba roja fue lo primero.
- **Se repitió (Gestion-canchas, 2026-10-19):** la frase anterior era falsa para la pantalla de puntos: `Puntos.tsx` seguía listando reglas de racha desactivadas porque el `grep` de consumidores no llegó a ella. Lo encontró `revisor-lecciones` sobre el código real; se corrigió con prueba roja. Ver L-113.

### L-112 · «Como máximo dos decimales» se valida sobre el texto, no multiplicando
- **Error:** validar un porcentaje con `Number.isInteger(valor * 100)` rechaza valores válidos por la coma flotante (`0.07 * 100 = 7.000000000000001`).
- **Regla:** los decimales permitidos se validan sobre el **texto** que escribió la persona (`/^\d+(\.\d{1,2})?$/`) y recién después se convierte; el dinero y los porcentajes viajan como enteros o decimales exactos en el servidor (L-001), nunca se calculan con flotantes en el borde.
- **Cómo verificarlo:** prueba con `0.07` (y `0.29`, `1.15`) que se vea fallar con la validación ingenua.
- Origen: Gestion-canchas, ABM de premios, 2026-10-19.

### L-113 · «Corregido» en una lección o en el changelog se comprueba contra el código, no se hereda
- **Error:** la lección L-111 y el changelog afirmaban que el defecto de las reglas de racha desactivadas ya estaba resuelto («la prueba roja fue lo primero»). El código real de `Puntos.tsx` no tenía el filtro; nadie lo notó porque las pruebas solo usaban reglas activas y los documentos se leían como verdad. Se descubrió al pasar un agente revisor sobre el código.
- **Regla:** una afirmación «esto ya está corregido / verificado» en un documento es una hipótesis hasta que se ve el cambio en el código y la prueba que falla sin él. Al escribir esa frase, citar el archivo y la prueba; al leerla, abrir el archivo. Los datos de prueba incluyen siempre el caso que la corrección debe tratar (aquí, una regla inactiva).
- **Cómo verificarlo:** `grep` del filtro en cada consumidor y una prueba `REGRESIÓN:` que se vea fallar al quitarlo; una revisión periódica con `revisor-lecciones` sobre el código completo, no solo sobre el diff.
- Origen: Gestion-canchas, revisión con agentes, 2026-10-19.

### L-114 · Quien entrega un programa para verlo entrega también los usuarios de prueba (uno por rol), anotados fuera del repositorio
- **Error:** se levantó la app en desarrollo y se la presentó como «lista para ver», pero la contraseña del administrador se generaba al azar, se mostraba una sola vez en una consola oculta y la base ya tenía el usuario de una sesión anterior. La persona no pudo entrar ni saber qué usuarios había; hubo que borrar la base y recrear todo.
- **Regla:** al ejecutar una app para que la vea una persona, ya existe un usuario de cada rol y sus credenciales están en un archivo de texto de la carpeta `docs/` (p. ej. `docs/credenciales-dev.txt`), **añadido al `.gitignore` antes de crearlo** (L-094) y marcado como «solo desarrollo». Las contraseñas se generan al azar por instalación, nunca se escriben en el código ni en documentos versionados (L-023). Si la base ya tenía datos y no se conocen las claves, se avisa y se propone reiniciarla (no se adivina). Lo ideal es que el script de arranque (`iniciar-dev`) cree los usuarios y escriba el archivo.
- **Cómo verificarlo:** tras arrancar, iniciar sesión por la API con cada usuario del archivo y comprobar `200`; `git check-ignore docs/credenciales-dev.txt` debe imprimir la ruta.
- Origen: Gestion-canchas, primera ejecución para verla, 2026-10-19.

### L-115 · Una columna nueva que mañana va a filtrar recibe, en las filas existentes, el valor que conserva lo de hoy
- **Error:** una migración agregó `Categoria.estacion` con valor por defecto `ninguna` ("no se prepara") y todas las categorías existentes lo tomaron. Las pruebas pasaban porque la columna todavía no filtraba nada; el día que la cocina mostrara solo su estación, habría quedado vacía en la instalación de la clienta. El seed de instalaciones nuevas tenía el mismo defecto.
- **Regla:** al agregar una columna que una funcionalidad próxima va a usar para filtrar, ocultar o repartir datos, el valor para las filas **existentes** se elige por separado del valor por defecto de las nuevas: debe dar exactamente el comportamiento actual. Revisar también el seed y los datos de ejemplo. Escribir en el documento del cambio qué significa ese valor para cada consumidor futuro.
- **Cómo verificarlo:** el test de la migración con datos reales afirma el valor que reciben las filas existentes (prueba `REGRESIÓN:` que se vea fallar con el valor por defecto) y, cuando llega el filtro, una prueba con una base migrada comprueba que la pantalla sigue mostrando lo mismo que antes.
- Origen: restaurante-san-andres, revisión del PR #28 (carta del QR), 2026-10-30.
- **Se repitió (Gestión para casas de repuestos, Devoluciones, bloque 49, 2026-12-22):** la migración generada por EF daba 0
  a las columnas nuevas de una configuración que ya existía: plazo de 0 días y tope de $0 en vez de 7 y $30.000. Se vio al
  leer la migración, antes de confirmarla. **Regla extendida:** en EF, los valores por defecto del dominio no llegan a la
  migración: se escriben a mano en el `AddColumn` y una prueba migra desde la versión anterior con una fila cargada.

### L-116 · Auditar un repositorio clonado empieza por listar todas sus ramas
- **Error:** se clonó un repositorio para auditarlo, se revisó solo la rama por defecto (`main`, con documentos) y el informe afirmó «no hay código». El trabajo real (~26.000 líneas, backend, panel y CI) estaba en otra rama; hubo que rehacer la auditoría y corregir conclusiones ya entregadas (prototipo «inviable», archivos «faltantes»).
- **Regla:** antes de describir el estado de un repositorio clonado, ejecutar `git branch -a` y `git log --oneline --all --graph`, y elegir la rama a auditar en función de dónde está el trabajo más reciente (o preguntar). Toda afirmación de existencia («no hay X») dice sobre qué rama y commit se hizo.
- **Cómo verificarlo:** el informe nombra la rama y el commit auditados; `git for-each-ref --sort=-committerdate refs/remotes` muestra que no hay otra rama con commits más nuevos sin revisar.
- Origen: Consorcio (NicBazan/Consorcio), auditoría con agentes, 2026-11-02.

### L-117 · Una prueba de carrera que pasa sin la protección no prueba esa protección (aunque sí el invariante)
- **Error:** se agregó un bloqueo de filas (`FOR UPDATE`) para evitar que emitir el mes se cruzara con anular un pago, y se escribió una prueba de carrera. Al sacar el bloqueo para verla fallar (L-060), **seguía pasando** 8 de 8 veces: en PostgreSQL, insertar filas con clave foránea ya toma `FOR KEY SHARE` sobre la fila referenciada, que espera a la otra transacción. El bloqueo explícito era redundante para ese caso, y la prueba, con su comentario, decía lo contrario.
- **Regla:** después de escribir una prueba de carrera, retirar la protección y volver a correr (varias veces, con una barrera y no con pausas, L-120). Si sigue pasando, hay tres salidas honestas: encontrar el caso que sí la necesita, dejar la protección documentando por qué y qué cubre, o quitarla. Lo que no se puede es dejar un comentario que atribuya a la protección un comportamiento que la prueba no demuestra. La prueba debe nombrar lo que verifica (el invariante: «el saldo no queda negativo»), no el mecanismo.
- **Cómo verificarlo:** retirar la protección, correr la prueba ≥ 5 veces contra el motor real y anotar el resultado en el comentario de la prueba; restaurar y confirmar con `git diff`.
- Origen: Consorcio, bloque 30 (emitir contra anular), 2026-11-02.

### L-118 · Los respaldos para romper código a propósito se guardan con su ruta, no por nombre de archivo
- **Error:** para ver fallar las pruebas (L-060) se copiaron a una carpeta tres archivos, dos de ellos llamados `servicio.py` en módulos distintos. El segundo no se copió (mismo nombre) y al restaurar se escribió un módulo encima del otro. Hubo que reconstruirlo desde git y rehacer los cambios sin commitear.
- **Regla:** antes de romper a propósito, guardar el estado con la herramienta de versiones (`git stash`, `git diff > parche`, o `git worktree`), no con copias sueltas. Si se copian archivos, conservar la ruta (`cp --parents`). Después de restaurar, `git diff --stat` tiene que coincidir con el de antes.
- **Cómo verificarlo:** anotar `git diff --stat` antes de la prueba de mutación y compararlo después.
- Origen: Consorcio, bloque 37, 2026-11-05.

### L-119 · Un test de contrato que compara rutas no detecta un cuerpo incompleto
- **Error:** el panel posteaba la configuración sin dos campos obligatorios y la API respondía 422; el test de contrato (rutas y métodos contra el OpenAPI) y el chequeo de tipos pasaban. El botón nunca funcionó y nadie lo notó hasta revisar el código.
- **Regla:** cada formulario que escribe se prueba al menos una vez con un pedido real (navegador o e2e). Un test de contrato útil compara también los campos obligatorios del cuerpo con el esquema de la API, o los tipos del cliente se generan desde el OpenAPI.
- **Cómo verificarlo:** quitar un campo obligatorio del cuerpo en el panel y ver fallar el test de contrato o el e2e.
- Origen: Consorcio, bloque 37, 2026-11-05.

### L-120 · Una carrera se reproduce con una barrera, no con una pausa fija
- **Error:** los tests de "dos administradores guardan por primera vez el mismo texto a la vez" pasaron a la primera, incluso después de agregar `sleep(0.4)` para forzar el solapamiento. Una traza con tiempos mostró que los hilos se despertaban escalonados (según cuándo terminó su primera consulta) y cada transacción terminaba antes de que despertara la siguiente: nunca hubo carrera. Con una barrera apareció el `UniqueViolation` real.
- **Regla:** para solapar N operaciones, todas esperan en un `threading.Barrier` justo antes del paso crítico y siguen a la vez; una pausa fija no garantiza nada. Un test de carrera que pasa a la primera se sospecha (L-059, L-060, L-079): imprimir la línea de tiempo o romper el código a propósito y comprobar que falle. El arreglo de "crear la misma fila a la vez" es insertar dentro de un savepoint y, si falla por unicidad, actualizar la fila que ganó.
- **Cómo verificarlo:** `tests/integracion/test_concurrencia_config.py`: sin el reintento fallan 2 tests; sin la barrera pasan sin probar nada.
- Origen: crm (CRM unificado), etapa 1, 2026-10-15. *(Nota: era L-083 antes de la migración a Linux; renumerada para evitar choque con la lección del pool de conexiones.)*

### L-121 · SQLite con SQLAlchemy: los savepoints rompen el rollback y las claves foráneas están apagadas
- **Error:** al usar `begin_nested()` (savepoint) sobre SQLite con el driver por defecto, un `rollback()` posterior no deshacía lo hecho en la transacción externa: el test de atomicidad ("si se deshace, no queda ni el cambio ni la versión") falló solo en SQLite y pasó en PostgreSQL. Además SQLite ignora las claves foráneas salvo `PRAGMA foreign_keys=ON`, que vale por conexión.
- **Regla:** todo motor SQLite de SQLAlchemy lleva desde el primer día dos eventos, en la app y en los tests: `connect` (`isolation_level = None` y `PRAGMA foreign_keys=ON`) y `begin` (emitir `BEGIN`). Los tests de atomicidad corren en los dos motores.
- **Cómo verificarlo:** `configurar_sqlite()` en `app/core/database.py` y `test_si_la_transaccion_se_deshace_no_quedan_ni_el_cambio_ni_la_version[sqlite|postgres]`.
- Origen: crm, etapa 1, 2026-10-15. *(Nota: era L-085 antes de la migración a Linux; renumerada.)*

### L-122 · La base descartable de los tests se clona de una plantilla ya migrada
- **Error:** cada test creaba una base y corría Alembic desde cero en un subproceso (~5 s): 25 tests de restricciones tardaban más de 2 minutos.
- **Regla:** migrar UNA vez por sesión una base "plantilla" y crear la de cada test con `CREATE DATABASE x TEMPLATE plantilla` (milisegundos; la plantilla no puede tener conexiones abiertas). Los tests de migraciones usan una base vacía aparte. Un test con `alembic.autogenerate.compare_metadata` entre los modelos y la base migrada falla cuando alguien cambia un modelo sin su migración.
- **Cómo verificarlo:** `pg_plantilla` en `tests/conftest.py` y `test_los_modelos_y_las_migraciones_no_difieren`.
- Origen: crm, etapa 1, 2026-10-15.

### L-123 · Las restricciones sin nombre rompen el `downgrade` de Alembic
- **Error:** `alembic revision --autogenerate` advirtió "drop_constraint() para una restricción sin nombre": las claves foráneas agregadas a tablas existentes no tenían nombre, y el `downgrade` habría fallado.
- **Regla:** poner nombre explícito a toda clave foránea, `CHECK` y `UNIQUE` en los modelos (`name="fk_clientes_negocio"`); regenerar la migración hasta que no haya advertencias; probar el ciclo `upgrade → downgrade → upgrade`. En PostgreSQL, el `downgrade` de una tabla con `Enum` también debe borrar el tipo (`DROP TYPE IF EXISTS`), o el segundo `upgrade` falla.
- **Cómo verificarlo:** `test_downgrade_y_upgrade_de_nuevo`.
- Origen: crm, etapa 1, 2026-10-15. *(Nota: era L-086 antes de la migración a Linux; renumerada.)*

### L-124 · Una librería "de solo lectura" puede desactivar la verificación TLS
- **Error:** PyOBD (cliente de BYMA Open Data, candidata para traer precios) hace todas sus peticiones con `verify=False` y silencia el aviso con `urllib3.disable_warnings()`. Instalada sin leerla, cualquiera en la red podría inyectar precios falsos sin que nada lo muestre. Además traía pandas y otras dependencias para hacer 1 petición GET.
- **Regla:** antes de adoptar una dependencia que habla con la red, leer su capa HTTP: buscar `verify=False`, `disable_warnings`, `CERT_NONE`, `check_hostname = False`. Si la API es simple, preferir un cliente propio con la biblioteca estándar: host fijo, contexto TLS por defecto, timeout, tamaño máximo de respuesta y validación del formato antes de usar los datos.
- **Cómo verificarlo:** `grep -rnE "verify=False|disable_warnings|CERT_NONE|check_hostname *= *False" <paquete>` vacío; el cliente propio funcionó contra el host real con `ssl.create_default_context()`, o sea que el `verify=False` ni siquiera hacía falta.
- Origen: proyecto Inversiones, etapa 1 de precios automáticos (2026-11-07).

### L-125 · Las instrucciones de recuperación de un script se prueban ejecutándolas, en cada paso donde puede fallar
- **Error:** el script de migración a carpeta cifrada (gocryptfs) tenía un único `trap ERR` que imprimía siempre la misma vuelta atrás ("desmontá, borrá la carpeta, renombrá la copia `.SIN-CIFRAR`"). Si fallaba la copia del paso 2, esa copia todavía no existía, la instrucción no aplicaba y además quedaba montado el punto temporal, lo que bloqueaba reintentar. Solo apareció al forzar una falla (archivo ilegible) en una prueba con datos falsos. Después, en el uso real, falló el **paso 1** (las contraseñas no coincidieron): el script ya había creado la carpeta de destino vacía y el reintento se negaba con "ya existe". Ese paso no se había probado porque la prueba usaba `-passfile`. Y una tercera vez: un error de contraseña al montar **dentro de una función** no disparó el `trap ... ERR` (bash no lo hereda en funciones sin `set -E`), y un `die` con `exit` tampoco lo dispara nunca; quedó un punto de montaje temporal colgado. Se rehízo con `trap ... EXIT` + una bandera "migración en curso" que deshace sola (desmonta, devuelve el original a su lugar y borra la copia cifrada incompleta).
- **Regla:** en todo script que mueve datos del usuario, el mensaje de falla depende del paso alcanzado (o del estado real en disco), limpia lo que dejó a medias (montajes, temporales) y nunca borra el original antes de verificar la copia. Lo que el script crea antes de un paso que puede fallar se deshace si ese paso falla. En bash, la limpieza va en `trap ... EXIT` con una bandera de estado (cubre `set -e` dentro de funciones, `exit` y Ctrl+C), no en `trap ... ERR`. Se prueba inyectando una falla en **cada** paso, incluidos los interactivos (contraseña, confirmación), simulándolos si la prueba es automática, y **ejecutando** la instrucción de vuelta atrás que imprime.
- **Cómo verificarlo:** con carpetas de prueba, forzar la falla antes y después de apartar el original; en ambos casos los datos se recuperan siguiendo literalmente el mensaje y `mount` no muestra montajes colgados.
- Origen: proyecto Inversiones, cifrado de la carpeta (2026-11-07).

### L-126 · Un cliente que inicia sesión en un servicio tiene que cerrarla: hay límite de sesiones simultáneas
- **Error:** un diagnóstico contra la API web de un broker iniciaba sesión y, al terminar, solo descartaba el token en memoria. Tras 2 o 3 corridas el broker rechazó al usuario real ("demasiadas sesiones activas, intente en 15 minutos"). Además, el aviso de este riesgo se le dio al usuario después de las pruebas, no antes.
- **Regla:** antes de automatizar el inicio de sesión en un servicio de terceros: (1) averiguar y usar su cierre de sesión, en un `finally`, y testearlo; (2) asumir un límite de sesiones e intentos y no reintentar sin confirmación; (3) avisar al usuario **antes** de la primera prueba de lo que puede pasar con su cuenta. Si existe una vía sin credenciales (reporte descargable, export), preferirla.
- **Cómo verificarlo:** un test con transporte falso exige que la última petición sea el cierre de sesión, también cuando una lectura intermedia falla.
- Origen: proyecto Inversiones, etapa 2 (2026-11-07). Llevó a reemplazar la API por la importación del PDF "Posición consolidada".

### L-127 · Un test de rechazo puede pasar por otro motivo: exigir el motivo y comprobarlo por mutación
- **Error:** dos tests ("rechaza PDF fuera de la carpeta", "rechaza sección desconocida") pasaban, pero al quitar ese control seguían pasando: el PDF de prueba no existía (lo rechazaba otro chequeo) y la sección desconocida rompía igual el control de sumas.
- **Regla:** en cada caso de rechazo, armar la entrada para que **solo** el control bajo prueba la rechace (el archivo existe y es PDF, pero está afuera) y afirmar el motivo (`assertRaisesRegex` o código de error, L-066). Toda protección de seguridad o de integridad se verifica rompiéndola en una copia: el test tiene que fallar.
- **Cómo verificarlo:** la mutación "if False:" sobre el control hace fallar exactamente ese test.
- Relacionada: L-117 (lo mismo para pruebas de carrera).
- Origen: proyecto Inversiones, importador de Balanz (2026-11-07).

### L-128 · Con una carpeta cifrada montada a demanda, todo lo automático debe verificar que esté montada
- **Error:** después de cifrar la carpeta de un proyecto con gocryptfs, el cron seguía haciendo `cd carpeta && script >> avisos.log`. Con la carpeta cerrada, el punto de montaje es una carpeta vacía y común: el `cd` funciona, el log se crearía **sin cifrar** en el disco y, además, el script de apertura se niega a montar sobre una carpeta que no está vacía, así que el usuario no podría volver a abrirla.
- **Regla:** toda tarea programada, hook o servicio que escribe en una carpeta cifrada montada a demanda empieza con `mountpoint -q CARPETA &&`. Si no está montada, no hace nada y no escribe en ningún lado (tampoco logs fuera de la carpeta, salvo sin datos).
- **Cómo verificarlo:** correr la línea del cron contra una carpeta vacía no montada: termina sin crear ningún archivo; con la carpeta montada, corre normal.
- Origen: proyecto Inversiones, cifrado de la carpeta (2026-11-07).

### L-129 · Un test que repara el estado después de la acción tapa el efecto que debía ver
- **Error:** el test de «cambiar la clave» hacía `login()` con la clave nueva justo después de cambiarla. Nunca miró si la sesión de quien la cambió seguía viva, y no seguía: el servicio borraba todas las sesiones aunque su comentario decía «las otras». En la pantalla, el siguiente clic mandaba al login.
- **Regla:** después de la acción, el test comprueba el estado **tal como queda**, sin repararlo (sin volver a loguearse, recargar, recrear datos ni reiniciar el cliente). Si lo siguiente que hace el usuario real es seguir trabajando, el test sigue trabajando con la misma sesión. Un comentario que promete un comportamiento («las otras sesiones») es un caso de test.
- **Cómo verificarlo:** buscar en los tests un `login()`/`recargar()`/`crear_*()` inmediatamente después de la acción probada; `test_regresion_cambiar_la_clave_cierra_las_otras_sesiones_pero_no_la_propia` (Consorcio) dio 401 sin el arreglo.
- Origen: Consorcio, bloque 43, 2026-11-07. *(Escrita como L-124 en este equipo; renumerada al integrar con el remoto.)*

### L-130 · Los imports dentro de funciones esconden ciclos de dependencias que el grafo no muestra
- **Error:** una revisión con el grafo de imports informó «ciclos: ninguno», y la prueba de arquitectura prohibía imports dentro de funciones solo en las rutas. Contando también los 51 imports escondidos dentro de funciones, 12 paquetes formaban un único ciclo: todo dependía de todo, y por eso cada cambio tocaba varios módulos.
- **Regla:** las dependencias entre módulos se miden **contando los imports dentro de funciones** (en Python, `ast.walk` sobre todo el archivo; en TS, los `import()` dinámicos y `require` internos). En el código nuevo se prohíben; en el heredado, los paquetes en ciclo se congelan con un umbral que no retrocede y se achican módulo a módulo. Una prueba recorre el grafo de imports y exige **cero ciclos** entre módulos y entre capas.
- **Cómo verificarlo:** `test_ningun_import_escondido_dentro_de_una_funcion` y `test_no_hay_ciclos_entre_capas_ni_entre_modulos` en `backend/tests/unit/test_arquitectura.py` (Consorcio), vistos fallar agregando un import a propósito. (La primera versión usaba un umbral `PAQUETES_EN_CICLO` y una lista `DEPENDENCIAS_PERMITIDAS`; al terminar la migración quedaron en cero ciclos, ver ADR-0012.)
- Origen: Consorcio, bloque 43, 2026-11-07. *(Escrita como L-125 en este equipo; renumerada al integrar con el remoto.)*

### L-131 · Un ADR o un documento que nombra archivos se desactualiza en silencio cuando la estructura cambia sin pasar por él
- **Error:** el ADR-0012 del Consorcio decía «módulos planos», `app/modelos.py` en un solo archivo y una lista `DEPENDENCIAS_PERMITIDAS`. En otra sesión se pasó a subcarpetas por capa y a un modelo por archivo, y se actualizaron las pruebas de arquitectura, pero no el ADR ni los mapas de archivos de los `__init__.py` (`cobranza` seguía nombrando `plan.py` y `mails.py`). Tampoco L-130, que citaba dos tests que ya no existían. Se notó recién cuando el usuario preguntó qué era cada carpeta: la documentación describía una estructura que no estaba en el código.
- **Regla:** un cambio que se aparta de un ADR **enmienda el ADR en el mismo commit**, con una sección «Enmienda» que diga qué cambió y por qué (no se reescribe en silencio). Todo documento que nombra archivos o tests (mapas de módulo, «Cómo verificarlo» de una lección, README) tiene una prueba que compruebe que esos nombres existen, o se revisa con `grep` al cerrar el bloque.
- **Cómo verificarlo:** `test_regresion_el_mapa_de_cada_modulo_nombra_archivos_que_existen` en `backend/tests/unit/test_arquitectura.py` (Consorcio) falló con el mapa viejo (`plan.py`, `mails.py`) y pasa con el nuevo. Al cerrar un refactor de estructura: `git diff --stat` toca el ADR correspondiente.
- Origen: Consorcio, bloque 48, 2026-11-10.

### L-132 · Una regla de cálculo copiada en varios lugares: el cambio llega al importe y no al desglose
- **Error:** la base y el redondeo de un recargo estaban escritos en tres lugares (cobro, mora y liquidación), cada
  uno con su `if` sobre el tipo de política. El cliente cambió la regla y hubo que tocar los tres: en uno se redondeó
  el importe pero no el paso del desglose, y la pantalla «¿Cómo se calculó?» mostraba $ 346,50 para un cobro de $ 347.
- **Regla:** una regla de negocio con variantes es una Estrategia (una clase por variante y una fábrica que es el
  único lugar que mira el tipo); el resto le pregunta. Las transformaciones del importe (redondeo, tope) devuelven el
  resultado **con su paso**, no un número suelto, para que el desglose y el importe no puedan separarse.
- **Cómo verificarlo:** buscar el `enum` de la política fuera de la fábrica (solo la vista puede usarlo para elegir qué
  mostrar); un test afirma que el último paso del desglose es igual al importe cobrado; mutación: quitar el redondeo
  o agregar un concepto exento debe hacer fallar tests.
- Relacionada: L-063 (cada número de un documento es un test), `02-arquitectura/04` §2 señal 1.
- Origen: proyecto Consorcio, bloque 47 (2026-11-10). *(Escrita como L-129 en este equipo; renumerada al integrar con el remoto, que ya usaba L-129…L-131.)*

### L-133 · Una salida temprana que mira solo una parte de la base del cálculo
- **Error:** el cálculo de la mora salteaba cada período con `if capital <= 0: return`, pero el interés se calcula sobre
  capital + recargo impago + intereses impagos. La condición era correcta mientras los pagos iban primero a los
  intereses. Cuando el cliente cambió el orden de imputación (primero al capital), quien pagaba la expensa atrasada
  dejó de generar interés sobre lo que seguía debiendo: $ 0 en vez de $ 41,90 el mes siguiente. Ningún test lo vio,
  porque todos pagaban todo o nada. Lo encontró el agente `auditor-calculos-financieros` recalculando a mano.
- **Regla:** una salida temprana (`return` antes de calcular) mira **la misma base** que el cálculo que evita, no una
  parte. Cuando cambia el orden de imputación o la base de una regla, se buscan las condiciones que cortan ese cálculo.
  Se prueba el pago que cubre **justo** una parte de la deuda (solo el capital, solo el recargo).
- **Cómo verificarlo:** `grep -n "<= 0: return\|== 0: return"` en el código del cálculo y comparar cada condición con la
  fórmula que saltea; en Consorcio,
  `test_regresion_el_recargo_y_el_interes_impagos_siguen_generando_interes_con_el_capital_pagado` falló antes del
  arreglo (346,50 contra 388,40).
- Relacionada: L-132 (la regla en un solo lugar), L-059 (bordes exactos como ejemplos).
- Origen: proyecto Consorcio, bloque 53 (2026-11-10), lección C-044.

### L-134 · En una simulación, dos modelos independientes del mismo sistema deben coincidir; un desvío del mismo signo en todos los puntos es un error, no ruido
- **Error:** en la simulación de acceso al medio (TFI Redes), el simulador ranura a ranura de CSMA/CA daba entre 1 y 3 % más de eficiencia que el de eventos en los 6 puntos comparados. Parecía ruido estadístico, pero con corridas 10 veces más largas el desvío seguía (0,631 frente a 0,621, con desvíos de 0,002). La causa: la ranura en la que otra estación EMPEZABA a transmitir se contaba como libre y las demás descontaban su backoff, cuando en 802.11 esa ranura está ocupada.
- **Regla:** todo modelo simulado se contrasta con una referencia independiente: una fórmula cerrada (ALOHA: S = G·e^(−2G)) o una segunda implementación con otra técnica (eventos contra ranura a ranura). Si la diferencia tiene el mismo signo en todos los puntos, se alargan las corridas: si no baja como 1/√n, es un error del modelo. Además, la validación se rompe a propósito una vez (L-059) para confirmar que detecta un error.
- **Cómo verificarlo:** `simulacion_acceso_medio.py` imprime el «Control cruzado» (diferencia ≤ 0,6 % después del arreglo) y la validación de ALOHA, que marca FALLA si se cambia a propósito la ventana vulnerable de ALOHA puro a 1 trama (error del 66 % en el máximo).
- Origen: TFI Redes de Información (UTN FRT), simulación de protocolos de acceso al medio, 2026-11-11.

### L-135 · Un cliente TLS en PowerShell 5.1 fija las versiones explícitamente, y cada rama que depende del sistema se prueba forzándola
- **Error:** el script cliente del laboratorio HTTP/HTTPS (TFI Redes) usaba `SslStream.AuthenticateAsClient(host)`. En Windows 11 negociaba TLS 1.3, pero en Windows Server 2019 PowerShell 5.1 (.NET Framework) puede ofrecer solo TLS 1.0 por defecto: la medición habría informado una versión que no es la del servidor. Al forzar la rama de solo TLS 1.2, el intercambio de claves apareció como el número `44550` (ECDHE, `CALG_ECDH_EPHEM`, sin nombre en .NET), y con TLS 1.3 como `None`.
- **Regla:** en .NET Framework / PowerShell 5.1 se pasan las versiones explícitas (`AuthenticateAsClient(host, $null, Tls12 [+ Tls13 si la compilación ≥ 20348], $false)`), sin depender del valor por defecto. Lo que se muestra a un usuario se traduce de los enumerados (`44550` → ECDHE, `None` en TLS 1.3 → (EC)DHE). Si el código tiene ramas según la versión del sistema, se prueba cada una forzando la condición en una copia (por ejemplo, cambiar el umbral de compilación).
- **Cómo verificarlo:** `generar-trafico.ps1` informa «Tls13 … (EC)DHE efímero» en Windows 11, y una copia con el umbral forzado informa «Tls12 … ECDHE efímero», ambos contra un servidor HTTPS local.
- Origen: TFI Redes de Información (UTN FRT), `wireshark-http-https/generar-trafico.ps1`, 2026-11-11.

### L-136 · Una sonda de auditoría contra una API viva se apoya en datos y límites que hay que comprobar antes, o mide su propio error
- **Error:** al auditar en ejecución el Diario (NicBazan), la primera corrida de las sondas falló por supuestos propios, no del sistema. Se buscaba la sección `politica-y-economia`, que existe en producción pero no en el seed de desarrollo. Además, todas las sondas salían de 127.0.0.1, así que el límite de pedidos por IP (registro 5/hora, login 10/minuto) las bloqueaba entre sí. Y la sonda «el editor sale al abrir Secciones» esperaba un menú al que el editor nunca llegó: el tablero ya lo había expulsado, un defecto más grave que el supuesto.
- **Regla:** antes de sondear, (1) leer el estado real que deja el seed y crear en la sonda lo que falte, diciéndolo en la evidencia; (2) si la API limita por IP, dar a cada cliente una IP distinta (proxy de confianza + `X-Forwarded-For`) y usar una IP fija solo en la sonda del límite; (3) en los recorridos de navegador, registrar la secuencia de pedidos (`page.on("response")`) en vez de suponer el camino: si la sonda falla, la secuencia muestra si el defecto es otro.
- **Cómo verificarlo:** `auditoria-dinamica/sondas.py` y `e2e.py` (proyecto Diario Digital) pasan de punta a punta sobre una base vacía, y cada resultado trae «esperado» y «observado».
- Origen: auditoría dinámica de NicBazan/Diario, 2026-11-15.

### L-137 · Al mover la configuración de una herramienta, comprobar de qué carpeta depende cada ruta y ejecutar la herramienta completa
- **Error:** se movieron `vitest`, `playwright` y `stryker` a `config/` y se verificó solo con los tests unitarios y `playwright --list`. El servidor de las pruebas e2e arranca con el cwd de la carpeta de la config y no encontró su script; los reportes también cambiaron de lugar.
- **Regla:** tras mover un archivo de configuración, revisar cwd del servidor de pruebas, carpetas de salida y rutas relativas, y correr cada herramienta de punta a punta (no basta con listar o compilar). Un refactor que toca el arranque del servidor corre también las pruebas e2e.
- **Cómo verificarlo:** `npm run test:e2e` pasa completo después de cualquier cambio de ubicación de configuraciones.
- Origen: restaurante-san-andres, refactor de la raíz del repo, 2026-11-20.

### L-138 · Una tarea de fondo que escribe mientras la sesión de la petición sigue abierta; y una base de prueba más permisiva que la real
- **Error:** el webhook de Telegram respondía 200 y el motor, en una tarea de fondo con sesión propia, fallaba al escribir con «database is locked» en el primer mensaje real. FastAPI (≥ 0.118; 0.143 en el proyecto) cierra las dependencias con `yield` (`get_db`) **después** de las tareas de fondo: la lectura abierta de la petición bloqueaba la escritura en SQLite (y en PostgreSQL habría retenido una segunda conexión del pool durante todo el procesamiento). La prueba de punta a punta activaba WAL solo en la prueba (lectores y escritor no se bloquean) y quedaba en verde.
- **Regla:** antes de encolar una tarea de fondo, cerrar o terminar la sesión de la petición (`db.close()`), y pasar a la tarea solo ids, nunca objetos del ORM. La base de las pruebas se configura con la **misma función** que la app; un `PRAGMA` o ajuste que solo tiene la prueba es una divergencia (L-041).
- **Cómo verificarlo:** la prueba e2e del webhook usa la configuración de la app tal cual, y se vio fallar con «database is locked» antes del arreglo; `grep -rn "PRAGMA" tests/` no muestra ajustes que la app no tenga.
- **Segunda parte (misma prueba, minutos después):** con varios mensajes a la vez y la plataforma lenta, el motor dejaba una lectura abierta (un `refresh` tras el `commit`) mientras esperaba el envío por red, y el otro mensaje no podía escribir. **Regla:** las tareas de fondo que escriben van en fila (con SQLite, todas; con un motor multi-escritor, por entidad, p. ej. por conversación, para no pisar estado) y la prueba manda **peticiones concurrentes con el servicio externo lento**: los tests HTTP en serie nunca lo muestran.
- Origen: Gestion-bots, primera prueba con Telegram real, 2026-11-22.

### L-139 · Una respuesta del cliente a una opción ambigua no reemplaza la paridad con sus números reales
- **Error:** se preguntó con opciones si una deuda heredada generaba interés «desde el primer mes» y se programó la
  lectura literal (primer interés en la primera liquidación). El test de paridad con una liquidación real del cliente
  falló: sumaba un interés que la hoja del cliente no tiene. El texto de la opción además decía «como hoy», que era la
  otra lectura.
- **Regla:** al escribir opciones para el cliente, que cada una describa un resultado verificable (un ejemplo con
  números), no una frase interpretable. Al implementar, la paridad con una hoja real del cliente se corre antes de dar
  la regla por buena; ante dos lecturas, gana la que cuadra con sus números, y el ADR anota la descartada.
- **Cómo verificarlo:** existe un test de paridad con una hoja real del cliente que cubre la regla, y se lo vio fallar
  con la lectura descartada.
- Origen: Consorcio, bloque 69 (deuda anterior como saldo único), 2026-11-25.

### L-140 · Dos placas por USB-serie iguales no se distinguen por el puerto: se identifican por lo que responden
- **Error:** un Arduino Nano y un UNO clones aparecían como `/dev/ttyUSB0` y `/dev/ttyUSB1`, los dos con el mismo
  chip CH340 (`1a86:7523`), el mismo `ID_SERIAL` y sin número de serie. Nada en `lsusb` ni en `udevadm` decía cuál
  era cuál, y el orden de los `ttyUSB` depende de en qué orden se enchufen. Subir el firmware "al USB0" habría sido
  adivinar. Además, el usuario no estaba en `dialout` y no se podía abrir ningún puerto.
- **Regla:** antes de grabar, identificar cada placa **por cómo responde**: el bootloader (UNO/optiboot a 115200,
  Nano con bootloader viejo a 57600: `avrdude -c arduino -b <baudios> -n` lee la firma solo con el correcto). Después,
  que cada firmware se **anuncie** al arrancar (`#FIBRA TX` / `#FIBRA RX`) y que el programa de la PC busque el puerto
  por ese anuncio, nunca por el nombre del dispositivo. En Linux, comprobar primero `ls -l /dev/ttyUSB*` y `id -nG`
  (grupo `dialout`; `usermod -aG` rige recién en la próxima sesión, `chmod` sirve para la actual).
- **Cómo verificarlo:** `fibra.py puertos` lista `/dev/ttyUSB1: TRANSMISOR` y `/dev/ttyUSB0: RECEPTOR` sin que se le
  diga cuál es cuál. Una carga al Nano con `arduino-cli upload` falló una vez en la escritura ("programmer is not
  responding" al 0 %) y la repetición con avrdude funcionó: reintentar antes de cambiar la configuración de la placa
  (causa no aislada).
- Relacionada: L-085 (lo que existe para el usuario puede no existir para el agente).
- Origen: proyecto Fibra emulada (2026-11-12).

### L-141 · Un efecto visual que solo existe en píxeles no lo ve ninguna prueba del DOM: `mix-blend-mode` dentro de un SVG con `z-index`
- **Error:** el resaltado de un editor de PDF tenía `mix-blend-mode: multiply` en su `<g>`, dentro de un `<svg>` con
  `position: absolute; z-index: 2` encima del `<canvas>` de la página. El SVG posicionado con `z-index` es su propio
  contexto de apilamiento, así que la mezcla se hacía contra su fondo transparente: la franja salía **opaca y tapaba el
  texto**. Las 24 pruebas e2e pasaban (comprobaban que el `<rect>` existía y su `fill`); se vio recién en la captura.
- **Regla:** `mix-blend-mode`, `backdrop-filter` y opacidades solo se mezclan con lo que está **dentro del mismo contexto
  de apilamiento**: ponerlos en la capa que está encima del contenido (aquí, el SVG entero) y aislar el conjunto con
  `isolation: isolate` en el contenedor (la página) para que no se mezcle con la interfaz. Todo efecto cuyo resultado es
  visual (transparencia, mezcla, contraste sobre una imagen) lleva una prueba que **mira píxeles**, no atributos.
- **Cómo verificarlo:** captura de Playwright recortada a la marca, decodificada en el propio navegador
  (`Image` → `canvas` → `getImageData`) contando píxeles oscuros: 0 antes del arreglo, > 20 después
  (`REGRESIÓN: el resaltado deja ver el texto de abajo` en `App para editar pdf/tests/e2e/editor.spec.ts`).
- Relacionada: L-088 (lo que jsdom no ve), L-078 (pruebas que miden estilos).
- Origen: proyecto «App para editar pdf» (2026-11-24).

### L-142 · En emulación móvil `innerWidth` crece hasta el contenido: medir el desborde contra el ancho del dispositivo
- **Error:** la prueba «sin desborde» (`scrollWidth − innerWidth <= 0`, la receta de L-076) pasaba en un Pixel 7 con la
  página midiendo **1197 px** en un dispositivo de 412: con `isMobile`, Chrome agranda la ventana de maquetación hasta
  el contenido y `innerWidth` también vale 1197. Se vio en la captura (barra de herramientas enorme). Dos causas reales:
  (1) `body` con `display: grid` sin `grid-template-columns`: la columna `auto` crecía con la barra, aunque la barra
  tenía `overflow-x: auto`; (2) etiquetas ocultas con `position: absolute` dentro de botones **no posicionados**: se
  ubicaban respecto de la página y escapaban del área desplazable.
- **Regla:** el desborde se mide contra el ancho conocido del dispositivo (`page.viewportSize().width`), nunca contra
  `innerWidth`, y en cada estado de la pantalla (vacía y con contenido). Toda grilla de página declara
  `grid-template-columns: minmax(0, 1fr)`; todo contenedor con `overflow: auto` y todo elemento que contiene un
  `position: absolute` (incluidos los textos «solo para lectores») lleva `position: relative`.
- **Cómo verificarlo:** `REGRESIÓN: sin desborde horizontal, medido contra el ancho del dispositivo` falló con 1197 y
  luego con 1153 (segunda causa) antes de pasar; listar `getBoundingClientRect().right > ancho` encuentra al culpable.
- Relacionada: L-076 (corrige su «cómo verificarlo» para emulación móvil).
- Origen: proyecto «App para editar pdf» (2026-11-24).

### L-143 · La ruta de respaldo es la principal si la persona usa el navegador que no tiene la API: averiguar su navegador en la Fase 0
- **Error:** «Guardar sobre el mismo archivo» se implementó con File System Access (Chrome/Edge) y una descarga como
  respaldo, probada solo en Chromium. El usuario usaba **Firefox** (el único navegador instalado): siempre le tocaba
  el respaldo, y como la descarga era un `Blob` `application/pdf`, Firefox la abría en su visor, que parecía «otra
  página». Hubo que rehacer el guardado como app de escritorio (Electron) a pedido del usuario.
- **Regla:** en la Fase 0 de una app web, averiguar **qué navegador usa la persona** (`command -v firefox
  google-chrome chromium microsoft-edge`, `xdg-settings get default-web-browser`, o preguntarlo) y si la función
  central depende de una API que ese navegador no tiene (File System Access, Web Serial, Web USB…), decidir **antes**
  entre escritorio, servidor local u otro navegador. Una descarga que no debe abrirse en el navegador se crea como
  `application/octet-stream`. Las e2e corren también en el navegador de la persona (proyecto `firefox` de Playwright).
- **Cómo verificarlo:** en el proyecto, `tests/escritorio-e2e/guardar.spec.ts` comprueba que Guardar reescribe el
  mismo archivo en disco dos veces, sin ventanas nuevas ni cambio de URL. La pregunta del navegador queda en `docs/decisiones.md`.
- Origen: proyecto «App para editar pdf» (2026-11-24). Ver su ADR 0002.

### L-144 · «Ajustar al ancho» calculado antes de que aparezca la barra vertical deja una barra horizontal
- **Error:** el zoom «ajustar al ancho» se calculaba con `clientWidth` del contenedor vacío; al cargar las páginas
  aparecía la barra de desplazamiento vertical, le quitaba ~15 px y sobraba una barra horizontal (1280 contra 1265).
  Se vio en la captura de la app de escritorio.
- **Regla:** todo contenedor desplazable cuyo contenido se dimensiona con su ancho declara `scrollbar-gutter: stable`
  (o se recalcula después del primer pintado). Las medidas se comparan `scrollWidth <= clientWidth`, no a ojo.
- **Cómo verificarlo:** `REGRESIÓN: «ajustar al ancho» no deja barra de desplazamiento horizontal`
  (`App para editar pdf/tests/escritorio-e2e/guardar.spec.ts`): falló con 1280 > 1265 sin el arreglo.
- Relacionada: L-142 (medir el desborde).
- Origen: proyecto «App para editar pdf» (2026-11-24).

### L-145 · `pkill -f patrón` dentro de un comando que contiene ese patrón mata a la propia consola
- **Error:** para cerrar un servidor de prueba y después un AppImage se usó `pkill -f "vite preview --port 4174"` y
  `pkill -f "Editor-PDF-…AppImage"` dentro de comandos de bash más largos. `-f` compara contra la línea de comando
  **completa** de cada proceso, y la del propio `bash -c "… pkill -f '…' …"` contiene el patrón: el shell se mató a sí
  mismo (código de salida 144) y no se ejecutó nada de lo que venía después. Pasó dos veces en la misma sesión.
- **Regla:** no usar `pkill -f`/`pgrep -f` en un comando que incluya el mismo texto. Obtener el PID por separado
  (`ps -eo pid,args | grep "[v]ite preview"`: el corchete evita que el `grep` se encuentre a sí mismo) y hacer `kill <PID>`,
  o guardar el PID al lanzar el proceso (`proceso & echo $!`). Mejor todavía, lanzar con `timeout N` para que termine solo.
- **Cómo verificarlo:** el comando de cierre no termina con código 144 y los pasos siguientes se ejecutan; `ps -eo pid,args
  | grep "[p]atrón"` queda vacío.
- Origen: proyecto «App para editar pdf» (2026-11-24).

### L-146 · En sincronización entre réplicas, lo que se registra no puede depender del orden de llegada
- **Error:** la regla de fusión (gana el HLC mayor por campo y el texto perdedor de una edición concurrente se guarda
  como conflicto) pasaba todos sus ejemplos unitarios. Una prueba de propiedades con dos réplicas que editan sin conexión,
  se sincronizan de a pedazos y reciben operaciones repetidas encontró dos divergencias en segundos. (1) El conflicto
  guardaba también «contra cuál versión perdió», y ese dato depende del orden en que llegan las operaciones: cada PC
  anotaba otro ganador. (2) Una versión intermedia que su propio autor ya había reemplazado quedaba como conflicto
  solo en la otra réplica.
- **Regla:** todo lo que una réplica deriva al aplicar una operación (valores, conflictos, avisos guardados) tiene que ser
  función del **conjunto** de operaciones, no del orden. Guardar solo datos propios de la operación (el valor perdedor y
  su HLC), nunca «el estado que había cuando llegó». Una edición escrita sobre una versión (con su `base`) la quita de
  los conflictos. Antes de cualquier UI de sincronización, una propiedad de convergencia: dos réplicas, entrega parcial,
  repetida y en orden por origen, y al final `estado_A == estado_B` **incluidos los conflictos**. Un tercer observador
  que recibe todo desordenado tiene que coincidir al menos en los valores.
- **Cómo verificarlo:** `Puente/crates/core/tests/convergencia.rs` (proptest, 2.000 casos; 50.000 en `--release`) y las
  pruebas `REGRESIÓN:` de `Puente/crates/core/src/domain/replica.rs`.
- Relacionada: L-059 (las propiedades encuentran lo que los ejemplos no), L-134 (dos modelos deben coincidir).
- Origen: proyecto «Puente», Fase 1 (2026-12-06).

### L-147 · Un test de borde que arma el borde con la misma constante no detecta que cambió el valor acordado
- **Error:** las pruebas de límites (`MENSAJE_MAX_BYTES`, `CUERPO_MAX_BYTES`, `DESFASE_MAXIMO_MS`) armaban el caso con la
  constante (`"a".repeat(MAX)` pasa, `MAX + 1` falla). Las pruebas de mutación (`cargo mutants`) cambiaron `64 * 1024` por
  `64 + 1024` y nada falló: el test sigue la constante adonde vaya.
- **Regla:** el valor que es una decisión de diseño se fija **también** con un literal en un test propio
  (`assert_eq!(MENSAJE_MAX_BYTES, 65_536)`), aparte de los tests de borde que usan la constante. Los mutantes que quedan
  vivos se clasifican uno por uno: brecha real (se agrega el test) o equivalente (se anota por qué).
- **Cómo verificarlo:** `cargo mutants` sin mutantes vivos salvo los anotados como equivalentes. En Rust, no pasarle
  `-- -q`: choca con el `--verbose` que agrega la herramienta y no prueba ningún mutante («cannot set both --verbose and --quiet»).
- Relacionada: L-059.
- Origen: proyecto «Puente», Fase 1 (2026-12-06); detalle en `Puente/docs/fase-1-dominio.md`.

### L-148 · `gh pr edit` de gh 2.45 (el de los repositorios de Ubuntu/Mint) falla siempre
- **Error:** `gh pr edit 1 --body-file -` terminó con `GraphQL: Projects (classic) is being deprecated…
  (repository.pullRequest.projectCards)`. La versión 2.45.0 de `apt` pide un campo que GitHub ya retiró, así que cualquier
  edición de un PR falla, aunque no use proyectos. `gh pr create`, `checks` y `merge` funcionaron.
- **Regla:** en Linux, instalar `gh` desde el repositorio oficial de GitHub CLI, no el de la distribución. Mientras tanto,
  editar por la API REST: `gh api -X PATCH repos/OWNER/REPO/pulls/N -F body=@archivo.md` (y `-f title=…`).
- **Cómo verificarlo:** `gh --version` muestra una versión actual; `gh pr edit` sin error, o el `PATCH` devuelve el PR
  con el cuerpo nuevo.
- Origen: proyecto «Puente», PR #1 (2026-12-06).

### L-149 · El modelo en memoria aceptaba lo que la base real rechaza, y las pruebas usaban justo esos datos
- **Error:** la réplica en memoria (modelo de referencia de la Fase 1) no exigía que `(dispositivo, seq)` fuera único,
  y sus pruebas armaban todas las operaciones con `seq: 1`. Al diseñar el esquema SQLite con `UNIQUE (dispositivo_id,
  seq)`, esas mismas pruebas, corridas contra la base, iban a fallar por los datos y no por la regla, y en la prueba de
  dos modelos la memoria y SQLite habrían divergido ante una operación repetida. Hubo que corregir a mano los datos de
  prueba y agregar la regla al dominio.
- **Regla:** cada restricción que agrega el esquema (`UNIQUE`, `CHECK`, FK) se contrasta con el modelo en memoria o el
  *fake*: si la base la impone, el dominio también (regla con su test, que falla primero) o la diferencia se documenta
  como aceptada. Los datos de prueba respetan las restricciones del motor real desde el principio (ids y correlativos
  distintos), aunque el modelo en memoria no las necesite. Es el caso inverso de L-041 y L-138: allí la base de prueba
  era más permisiva que la real; aquí lo era el modelo de referencia.
- **Cómo verificarlo:** los escenarios corren contra las dos implementaciones con un ayudante genérico (cada prueba dos
  veces); quitar la regla del dominio hace fallar la prueba en memoria, y en la base falla con el error de la
  restricción en vez del error de la regla.
- Relacionada: L-041, L-134, L-138.
- Origen: proyecto «Puente», Fase 2b (2026-12-07); detalle en `Puente/docs/fase-2-esqueleto.md` §2b y ADR 0008.

### L-150 · Al mudar pruebas a otra API, la API vieja quedó pública y sin cubrir
- **Error:** los escenarios de la réplica pasaron a leer el estado con `instantanea()` para compararlo con SQLite. Los
  accesos que usaban antes (`campo`, `mensaje`, `conflictos`) siguieron públicos, y solo los usaba una propiedad que
  compara dos réplicas entre sí: cambiarlos por "siempre vacío" no rompía nada. Lo mostró `cargo mutants` al cerrar la
  fase; la suite estaba en verde.
- **Regla:** cuando un cambio hace que las pruebas lean por otro camino, buscar los usos del camino viejo; si ya no lo
  usa la app, se borra (YAGNI); si se queda, se prueba con valores concretos, no comparando dos implementaciones que
  fallarían igual. Correr la mutación sobre los archivos tocados antes de dar la fase por cerrada.
- **Cómo verificarlo:** `cargo mutants -f <archivo>` (o `stryker`, `mutmut`) sin mutantes sin detectar que no sean
  equivalentes; `grep` de los métodos públicos de la estructura que cambió.
- Relacionada: L-059, L-147.
- Origen: proyecto «Puente», cierre de la Fase 2 (2026-12-07); detalle en `Puente/docs/fase-2-esqueleto.md`.

### L-151 · Al romper a propósito y restaurar con `mv`, la siguiente prueba corrió con el binario roto
- **Error:** un script que rompe una línea, corre la prueba y restaura el archivo con `mv archivo.bak archivo` (L-059)
  dejó el archivo con su fecha de modificación vieja, anterior a la compilación del código roto. Cargo comparó fechas, no
  recompiló, y la prueba siguiente (sin tocar ningún archivo) corrió con el binario roto: una prueba correcta falló y por
  poco se "arregla" algo que no estaba mal. Las corridas en que el script tocaba otro archivo no lo mostraron (el crate
  se recompila entero).
- **Regla:** al restaurar un archivo después de una rotura a propósito, actualizar su fecha (`touch`, o copiar con
  `cp` sin `-p` en vez de `mv`), y si una prueba falla justo después de una rotura, recompilar desde cero esa unidad
  antes de buscar el error en el código. Vale para cualquier herramienta que decide por fecha (cargo, make, tsc
  incremental, pytest con caché de bytecode).
- **Cómo verificarlo:** el script de roturas termina con `touch` del archivo restaurado; tras la última rotura, la suite
  completa en verde.
- Relacionada: L-059.
- Origen: proyecto «Puente», Fase 3a (2026-12-08).
- **Se repitió (Gestion-CasaRepuestos, bloque 6, 2026-12-08):** un script de Python restauraba cada archivo mutado con
  `shutil.copy` a un `.orig` y `shutil.move` de vuelta: el archivo quedaba con la fecha de la copia, anterior al binario
  mutado. MSBuild no recompiló y la suite completa falló justo en las pruebas de las dos últimas mutaciones. Se resolvió
  con `touch` y recompilando; el script de mutaciones debe terminar con `touch` (u `os.utime`) de lo restaurado.

### L-152 · Un error de redondeo no aparece en cualquier escala: la prueba tiene que crear el decimal
- **Error:** abrir y cerrar un cuadro de texto sin cambios agregaba un paso de deshacer vacío, porque el área de texto
  redondea su alto a píxel entero y la caja guardada tiene decimales. La prueba `REGRESIÓN` pasaba también sin el
  arreglo: recién creado, el alto ya era entero (sin decimal no hay redondeo), y con un solo cambio de zoom el
  redondeo cayó para abajo (tampoco cambia nada). Falló sin el arreglo recién al repetir en cuatro zooms.
- **Regla:** cuando el error depende de un redondeo (píxeles, centavos, escalas), la prueba tiene que fabricar el valor
  con decimal que lo dispara: cambiar la escala, la moneda o la proporción, y probar **varios** valores para que al
  menos uno redondee hacia el lado malo. Antes de darla por buena, romper el arreglo y verla fallar (L-043, L-059): que
  una prueba de redondeo pase también sin el arreglo es lo normal, no la excepción.
- **Cómo verificarlo:** con la tolerancia (o el arreglo) en 0, la prueba falla en todos los proyectos de Playwright
  (escritorio y móvil); restaurado, pasa.
- Relacionada: L-043, L-059, L-105.
- Origen: Editor PDF, bloque «cuadros de texto» (2026-12-08).

### L-153 · Lo que un contenedor recorta no desborda: `scrollWidth` no ve una barra flotante cortada
- **Error:** la barra flotante de un cuadro de texto se salía de la página por la derecha en el celular. El documento
  desplazable la recortaba, así que `document.documentElement.scrollWidth` seguía igual al ancho del dispositivo y la
  prueba de desborde (L-142) pasaba. Se vio solo en la captura de móvil.
- **Regla:** todo elemento flotante (barra, menú, globo) posicionado cerca de un borde se acomoda en código al ancho de
  su contenedor (ancho máximo y corrimiento hacia adentro), y la prueba mide **su caja contra la del contenedor**, no el
  desborde del documento. La captura de móvil (L-076) se saca con el elemento flotante abierto, no solo la pantalla quieta.
- **Cómo verificarlo:** e2e en el proyecto móvil: `caja.x + caja.width <= contenedor.x + contenedor.width`; captura con
  el flotante abierto cerca del borde derecho.
- Relacionada: L-076, L-142.
- Origen: Editor PDF, bloque «cuadros de texto» (2026-12-08).

### L-154 · Enfocar un campo en el mismo paso que cambia el estado que lo dibuja: el campo todavía no existe
- **Error:** un borrador nuevo tenía que abrir con el foco en el título. El código hacía `cargando = false` y en la
  línea siguiente `campoTitulo?.focus()`, pero el campo se dibuja recién cuando Svelte aplica ese cambio: la referencia
  era `undefined`, el `?.` lo tapó y no hubo error. Lo vio la e2e (`toBeFocused`), no la revisión.
- **Regla:** antes de tocar un elemento que depende de un cambio de estado recién hecho (foco, medir, desplazar), esperar
  a que se dibuje: `await tick()` en Svelte, `flushSync`/efecto en React, `nextTick` en Vue. El `?.` sobre una referencia
  a un elemento esconde justamente este error: si el elemento tiene que existir, que falle fuerte o que lo pruebe una e2e.
- **Cómo verificarlo:** e2e que abre la pantalla y comprueba `toBeFocused()` (o la medida) sobre el elemento; sin el
  `tick()` falla.
- Relacionada: L-088 (lo que solo se ve en un navegador real).
- Origen: proyecto «Puente», Fase 3b (2026-12-08).

### L-155 · El puerto por defecto de Vite (5173/4173) lo comparten todos los proyectos de la PC
- **Error:** las e2e de un proyecto no arrancaron: `http://localhost:4173 is already used`. Ocupaba el puerto el
  `vite preview` de **otro** proyecto, que corría en otra sesión. Con `reuseExistingServer: true` habría sido peor: las
  pruebas habrían pasado o fallado contra la app equivocada.
- **Regla:** cada proyecto fija su propio puerto para las e2e (y para el desarrollo si lo carga otra herramienta, como
  Tauri), con `--strictPort` y `reuseExistingServer: false`. Nunca matar el proceso que ocupa el puerto sin ver de quién
  es (`ss -ltnp`, `ps -o args -p <pid>`): puede ser trabajo de otra sesión.
- **Cómo verificarlo:** `grep -rn "4173\|5173" playwright.config.* vite.config.*` en cada proyecto: ninguno usa el puerto
  por defecto para las e2e; dos proyectos con e2e corren a la vez sin chocar.
- Origen: proyecto «Puente», Fase 3b (2026-12-08); el otro proyecto era «App para editar pdf».

### L-156 · Un núcleo falso inyectado con `addInitScript` que lanza no avisa: la prueba falla lejos de la causa
- **Error:** una e2e esperaba 1 fila y veía 0. El núcleo falso (que reemplaza `window.__TAURI_INTERNALS__`) validaba el
  largo del título igual que el real, y el dato de prueba lo superaba: la instalación lanzó a mitad de camino, la página
  cargó sin el falso y nada lo dijo. El síntoma (lista vacía) no apuntaba a la causa (datos de prueba inválidos).
- **Regla:** todo falso inyectado en la página define su objeto de control **al final** de la instalación, y el helper
  que abre la página comprueba que existe y, si no, falla con los `pageerror` juntados. Los datos de prueba respetan las
  mismas reglas que el falso (L-149).
- **Cómo verificarlo:** con un título de 280 caracteres en los datos de prueba, la e2e falla en el helper con «el núcleo
  falso no se instaló: …» en vez de esperar filas.
- Relacionada: L-071 (síntoma lejano), L-149.
- Origen: proyecto «Puente», Fase 3b (2026-12-08).

### L-157 · Una prueba que cuenta marcas no prueba dónde caen
- **Error:** la búsqueda de un visor PDF marcaba cada palabra encontrada con un rectángulo calculado suponiendo letras de
  igual ancho (el visor da el ancho del trozo, no el de cada letra). Las e2e contaban marcas, el contador «1 de 2» y la
  marca actual: todo verde. En la captura, la marca de «página» tapaba el espacio de antes y dejaba afuera la última
  letra (9,6 px corrida a la escala por defecto).
- **Regla:** todo lo que se dibuja **encima** de otra cosa para señalarla (resaltado, subrayado, marca de búsqueda,
  asa, globo) se prueba comparando su caja con la caja de lo señalado, medida por otro camino (un `Range` sobre la capa
  de texto, el `getBoundingClientRect` del elemento), con una tolerancia en píxeles escrita como constante. Contar
  elementos o leer atributos no lo cubre. Hasta tener esa prueba, mirar la captura (L-135).
- **Cómo verificarlo:** con el cálculo viejo (letras iguales) la prueba falla por más que la tolerancia; con el nuevo
  pasa en escritorio y en móvil.
- Relacionada: L-135 (lo que el DOM no muestra), L-153 (medir cajas, no `scrollWidth`).
- Origen: proyecto «Editor PDF», búsqueda de palabras (2026-12-08).

### L-158 · `page.mouse` en las coordenadas de `boundingBox()` de algo que no se ve: el clic cae en otro elemento
- **Error:** una e2e hacía clic con la rueda (`page.mouse.down({ button: "middle" })`) en el centro de un mensaje dentro
  de un diálogo modal. El diálogo era más alto que la ventana: `boundingBox()` dio y = 851 en una ventana de 800, el
  evento llegó a `<html>` y la prueba falló esperando un texto que la app nunca iba a escribir. Parecía un error de la
  app (el diálogo «no escucha la rueda»).
- **Regla:** antes de usar `page.mouse.*` con coordenadas de `boundingBox()`, hacer `scrollIntoViewIfNeeded()` sobre el
  destino, en un helper `centro(locator)` que lo haga siempre. Preferir un destino que la prueba ya sabe visible. Si
  un evento «no llega», registrar con un `addEventListener` en captura **qué elemento** lo recibe antes de tocar la app.
- **Cómo verificarlo:** registrar `e.target.tagName` de `mousedown`: con el destino fuera de la ventana sale `HTML`, y
  con `scrollIntoViewIfNeeded()` sale el elemento buscado.
- Relacionada: L-071 (síntoma lejano de la causa), L-156.
- Origen: proyecto «Editor PDF», atajos con botones del mouse (2026-12-08).

### L-159 · Un reloj lógico en memoria no ve lo que entra por otro camino
- **Error:** el caso de uso que escribe notas guardaba su reloj HLC en memoria y lo retomaba de la base solo al
  abrir. Las operaciones recibidas de la otra PC entran por la sincronización, que no le avisaba. Con el reloj de esta
  PC atrasado respecto del par, una edición hecha **después** de ver la del par salía con un HLC menor y perdía contra
  ella (gana el HLC mayor): el usuario veía volver el texto viejo. Las pruebas de convergencia estaban en verde, porque
  las dos réplicas coincidían; coincidían en el valor equivocado.
- **Regla:** un reloj lógico (HLC, Lamport, versión) que ordena escrituras tiene que observar **todo** lo que entra al
  almacén, por cualquier camino. Lo más simple: no guardarlo en memoria y derivarlo de lo persistido (el mayor HLC
  guardado) justo antes de cada escritura, con un índice para esa consulta. Si se guarda en memoria, cada camino de
  entrada tiene que avisarle, y eso se olvida.
- **Cómo verificarlo:** prueba con dos núcleos: el par con el reloj 10 minutos adelantado escribe; esta PC lo recibe y
  edita encima; la edición de esta PC tiene que ganar en las dos. Falla con el reloj en memoria. `EXPLAIN QUERY PLAN`
  de la consulta del mayor HLC sin `TEMP B-TREE`.
- Relacionada: L-146 (convergencia que no depende del orden), L-134.
- Origen: proyecto «Puente», Fase 4a (2026-12-09).

### L-160 · Romper a propósito con algo que no pierde nada no prueba la prueba
- **Error:** para comprobar que una prueba de propiedades de sincronización detectaba errores, se rompió el avance de
  «hasta dónde recibí» para que avanzara de a uno por página. La prueba siguió en verde y parecía ciega. No lo era:
  avanzar de menos solo hace pedir de nuevo operaciones ya aplicadas, que se ignoran por idempotentes; el resultado
  final es el mismo. La rotura que sí importa (avanzar de más, salteando una operación) la hizo fallar al momento.
- **Regla:** al romper a propósito (L-059), elegir un cambio que altere lo que la prueba observa: perder, duplicar o
  reordenar un dato. Antes de concluir «la prueba no detecta nada», preguntar si la rotura cambia el resultado o solo
  el camino (más lenta, más pedidos, reintentos). En sistemas idempotentes, «de menos» suele ser inocuo y «de más»
  no.
- **Cómo verificarlo:** anotar junto a cada rotura qué dato debería cambiar; si no se puede nombrar, la rotura no
  sirve para medir la prueba.
- Relacionada: L-059, L-151.
- Origen: proyecto «Puente», Fase 4a (2026-12-09).

### L-161 · Recomendar una dependencia sin mirar su última versión: estaba marcada obsoleta
- **Error:** para TLS se le ofreció al usuario elegir entre los proveedores criptográficos `ring` y `aws-lc-rs` de
  rustls, recomendando `ring` porque compila sin herramientas extra en Windows. El usuario lo eligió. Al compilar, la
  versión vigente (0.23.48) marcaba `ring::default_provider` como `#[deprecated]` por no tener intercambio de claves
  post-cuántico. La pregunta se había hecho con información incompleta y hubo que volver a consultar.
- **Regla:** antes de presentar alternativas de dependencias (o de recomendar una), revisar en la **versión vigente**
  de cada una: avisos de obsolescencia, *changelog* reciente y qué hace por defecto. Si se puede, compilar una prueba
  mínima con cada opción antes de preguntar. Lo que aparezca después de la decisión se le cuenta al usuario, no se
  calla con `#[allow(deprecated)]` sin avisar.
- **Cómo verificarlo:** `cargo build` (o el equivalente) de una prueba mínima con cada opción, sin avisos; para Rust,
  `grep -rn "deprecated" ~/.cargo/registry/src/*/<crate>-<versión>/src` sobre lo que se va a usar.
- Relacionada: L-080 (versiones que bajan), L-124 (leer la capa de red de una dependencia), L-055.
- Origen: proyecto «Puente», Fase 4b-1 (2026-12-09).

### L-162 · Un código de verificación que sale solo de datos que el atacante elige se fuerza por prueba y error
- **Error:** para emparejar dos PCs se mostraba en cada pantalla un código de 6 dígitos derivado de las huellas de los
  dos certificados, y la persona confirmaba si coincidían. Un intermediario puede generar certificados propios hasta
  que el código que ve un lado coincida con el del otro: son unos 10^6 intentos de hash, segundos de cálculo. Las
  pruebas pasaban (los dos lados legítimos siempre coincidían); lo encontró una revisión de seguridad.
- **Regla:** un código corto de comparación (SAS: emparejamiento, verificación de dispositivos, "confirmá que ves
  este número") tiene que incluir aportes al azar de **los dos** lados, fijados con un **compromiso**: el primero
  manda `hash(lo_suyo ‖ número)` sin revelar el número, el segundo responde su número, el primero revela el suyo y
  el segundo comprueba el compromiso. Así nadie conoce el aporte del otro cuando fija el propio, y cada intento del
  atacante tiene probabilidad 1/10^dígitos y se ve. Un compromiso que no coincide cancela, sin reintento. No basta con
  alargar el código.
- **Cómo verificarlo:** preguntar "¿quién elige cada dato que entra al código, y lo elige conociendo el del otro?".
  Pruebas: el mismo par de dispositivos da otro código en cada intento; revelar un número distinto del comprometido
  cancela; revelar desde otra identidad se rechaza; vectores fijos calculados con otra herramienta (L-134).
- Relacionada: L-163, L-134.
- Origen: proyecto «Puente», Fase 4b-1, revisión de seguridad del PR #9 (2026-12-09).

### L-163 · Autorizar solo al abrir la conexión deja pasar a quien se le quitó el permiso mientras estaba conectado
- **Error:** un servidor con TLS mutuo aceptaba solo el certificado del dispositivo emparejado, revisado en el
  *handshake*. Al "olvidar el dispositivo", las conexiones nuevas se rechazaban, pero una conexión HTTP *keep-alive*
  abierta antes seguía atendiendo pedidos. La prueba de "olvidar" usaba un cliente nuevo y no lo veía.
- **Regla:** cuando el permiso puede cambiar en caliente (revocar, olvidar, cambiar de rol), revisarlo en **cada
  pedido** contra el estado actual, no solo al conectar o al iniciar sesión. Las conexiones que no tienen pedidos
  (WebSocket, *streams*) se cierran al cambiar el permiso.
- **Cómo verificarlo:** prueba con el **mismo** cliente (conexión reutilizada): un pedido con éxito, revocar, y el
  siguiente pedido rechazado con la respuesta de la aplicación (403), no con un error de conexión. Así se prueba que el
  pedido viajó por la conexión vieja.
- **Del lado del cliente pasa lo mismo:** un cliente que fija el certificado del servidor lo comprueba al conectar.
  Al olvidar el par, hay que descartar el cliente (y sus conexiones abiertas), no solo cambiar la huella aceptada.
  Lo mostró romper a propósito el reemplazo del cliente (Puente, Fase 4b-2, 2026-12-09).
- Relacionada: L-162; sesiones revocables en `02-arquitectura/03`.
- Origen: proyecto «Puente», Fase 4b-1, revisión de seguridad del PR #9 (2026-12-09).

### L-164 · Un tope de tamaño puesto solo en el camino exitoso deja abiertos los demás
- **Error:** el cliente HTTP leía las páginas grandes con un tope de bytes, pero los cuerpos de error y las
  respuestas chicas (`.json()` directo) se leían enteros. Un servidor con un error, o comprometido, podía mandar un
  error de cientos de MB y ocupar la memoria. Lo encontró la revisión automática de seguridad del commit.
- **Regla:** un límite de recursos (bytes, tiempo, cantidad) se aplica en **un solo lugar por el que pasan todos los
  caminos**: éxito, error y respuestas "que siempre son chicas". Un lector acotado compartido, con un tope por tipo de
  respuesta; nunca `.json()`/`.text()`/`.bytes()` directo sobre lo que manda otro equipo.
- **Cómo verificarlo:** una prueba con un servidor falso que manda cuerpos desmedidos por **cada** camino (éxito
  grande, éxito chico, error) y espera el error de tope. `grep -n "\.json()\|\.text()\|\.bytes()"` sobre el cliente
  no debe dar resultados fuera del lector acotado.
- Relacionada: L-163, L-031.
- Origen: proyecto «Puente», Fase 4b-2 (2026-12-09).

### L-165 · Una regla de arquitectura sobre tipos externos puede pasar sin mirar nada
- **Error:** en ArchUnitNET 0.13, `NotCallAny(MethodMembers()...)` para prohibir `DateTime.Now` y
  `NotDependOnAny(Types().That().HaveFullName("System.Double"))` pasaban en verde aunque el código tenía las dos
  violaciones: los proveedores `Types()` y `MethodMembers()` solo ven los ensamblados cargados, y `System.DateTime` y
  `System.Double` son externos. La regla «se cumplía» sin evaluar nada.
- **Regla:** cada regla de arquitectura se corre también contra un **proyecto de muestras** con violaciones a propósito
  (y un caso correcto al lado), y la prueba exige que señale exactamente esas violaciones. Ese par queda como prueba
  permanente, no como una comprobación de una sola vez. Para tipos o miembros externos, la condición se escribe sobre
  las dependencias del tipo (`tipo.Dependencies`, `MethodCallDependency.TargetMember.FullName`). Además, una prueba
  comprueba que se cargaron todos los módulos, para que una arquitectura vacía no pase.
- **Cómo verificarlo:** `ReglasDetectanViolacionesTests` (una prueba por regla contra `Repuestos.Arquitectura.Muestras`);
  quitar una violación de las muestras hace fallar su prueba.
- Origen: Gestion-CasaRepuestos, spike T-04 y esqueleto, 2026-12-06.

### L-166 · Redondear hacia arriba después de dividir por (1 + IVA) sube un múltiplo entero por un residuo de 10⁻²⁸
- **Error:** el precio con lista «con IVA» se calcula como `lista / 1,21 × (1 + margen) × 1,21` y se redondea con
  `Math.Ceiling` al múltiplo del negocio. En `decimal`, `120 / 1,21 × 1,21` da `120,0000…001`, y el techo lo lleva a
  121 centavos (con redondeo a $100, de $1.200 a $1.300). Las pruebas con valores «redondos» (121; 110,50) pasaban
  igual sin el arreglo: la mutación sobrevivió.
- **Regla:** antes de un redondeo hacia arriba (o hacia abajo) sobre un resultado de divisiones, se recortan los
  decimales muy por debajo de la unidad mínima (por ejemplo, 6 decimales de centavo). Los casos de prueba de un borde
  numérico no se eligen a ojo: se **buscan** con un barrido (aquí, las listas de 1 a 200.000 centavos cuyo ida y vuelta
  con el IVA da más que el original) y se toman los que la implementación ingenua hace fallar.
- **Cómo verificarlo:** quitar el recorte y comprobar que fallan los casos `1,20`, `0,12` y `$1.200` con redondeo a $100.
- Origen: Gestion-CasaRepuestos, `RedondeoDePrecio`, 2026-12-06.

### L-167 · PowerShell: un arreglo de un solo par se aplana, y la 5.1 lee un script UTF-8 sin BOM como ANSI
- **Error 1:** un script de reemplazos usaba `@{ archivo = @(@('viejo','nuevo')) }`. Con un solo par, PowerShell aplana
  el arreglo exterior: el bucle recorrió las dos cadenas y `$par[0]`/`$par[1]` fueron sus **caracteres**. En dos
  archivos, cada «p» se reemplazó por «u»; hubo que reescribirlos completos.
- **Error 2:** Windows PowerShell 5.1 lee un `.ps1` UTF-8 **sin BOM** como ANSI: las tildes de los textos que el script
  escribía en los archivos generados salieron dobles («Ãƒ©»).
- **Regla:** para reemplazos en código, usar Edit (L-054) y no scripts. Si hace falta un script de PowerShell: un par
  por elemento con `,@('viejo','nuevo')` (la coma impide el aplanado) o un arreglo de objetos `[pscustomobject]`, y
  comprobar que cada texto viejo existe antes de reemplazar (abortar si no). Los `.ps1` con texto no ASCII se guardan
  en UTF-8 **con** BOM, o se ejecutan con `pwsh` (7+).
- **Cómo verificarlo:** después del script, buscar restos del daño (`grep` de palabras imposibles como «uublic») y
  compilar; para la codificación, buscar `Ã` en lo generado.
- Origen: Gestion-CasaRepuestos, esqueleto, 2026-12-06.

### L-168 · Una migración que ya se aplicó no se edita: el cambio va en una migración nueva
- **Error:** se agregó una columna a una migración de Alembic que ya estaba unida y corrida en bases de desarrollo.
  Alembic no vuelve a correr una revisión que figura en `alembic_version`: esas bases quedaron «al día» pero sin la
  columna, y la app daba un error 500 (`no such column`) en la primera consulta que la usaba. Los tests no lo vieron
  porque siempre migran una base nueva.
- **Regla:** una migración que ya salió de la rama (unida, o corrida en la base de alguien) es inmutable; cualquier
  cambio va en una migración nueva. Si hay que corregirla antes de unir, avisar a quien la haya corrido.
- **Cómo verificarlo:** en la revisión del PR, `git diff <rama-base> -- alembic/versions/` solo agrega archivos; para
  diagnosticar una base, comparar `PRAGMA table_info` (o `information_schema.columns`) con el modelo.
- Origen: proyecto Consorcio, bloque 74 (2026-12-07), lección C-045.

### L-169 · Copiar el `.db` de una base SQLite en WAL deja afuera lo recién escrito: la prueba pasó sin probar nada
- **Error:** una prueba de aislamiento por negocio creaba un artículo con el negocio A y copiaba el archivo `.db` para
  abrirlo como negocio B y comprobar que B no lo veía. Con `journal_mode = WAL`, lo recién confirmado vive en el
  `-wal` hasta el próximo *checkpoint*: la copia era una base vacía y la prueba pasaba **también sin el filtro por
  negocio**. Solo lo mostró la mutación que quitaba el filtro.
- **Regla:** dos «usuarios» de la misma base en una prueba abren **el mismo archivo** (otro proveedor de servicios u otra
  conexión), nunca una copia. Si hace falta copiar una base SQLite, se usa `VACUUM INTO` o la API de respaldo, no la
  copia del archivo. Toda prueba de «X no ve lo de Y» afirma primero que Y **sí** lo ve, para que una base vacía no la
  haga pasar.
- **Cómo verificarlo:** quitar a propósito la protección (el filtro) y ver fallar la prueba; buscar `File.Copy`/`cp` de
  archivos `.db` en las pruebas.
- Relacionada: L-059, L-121.
- Origen: Gestion-CasaRepuestos, bloque 6 (persistencia del nodo), 2026-12-08.

### L-170 · Una `Barrier` con veinte tareas bloquea veinte hilos del pool y la prueba se pasa del tiempo límite
- **Error:** una prueba de altas simultáneas arrancaba 20 `Task.Run` que esperaban en `Barrier.SignalAndWait`. Corriendo
  junto a otras clases de prueba (xUnit las paraleliza), el pool tardó en crear hilos y la prueba se pasó del límite de
  60 s antes de que las altas empezaran; en otra corrida pasó. Parecía un bloqueo del código bajo prueba.
- **Regla:** la barrera de una prueba de carrera (L-120) en código asíncrono es asíncrona: un contador con
  `Interlocked.Increment` y un `TaskCompletionSource` (con `RunContinuationsAsynchronously`) que completa la última
  tarea en llegar; ninguna tarea bloquea un hilo. El tiempo límite mide la operación, no la espera de hilos.
- **Cómo verificarlo:** la suite completa tres veces seguidas sin agotar tiempos (L-042); buscar `new Barrier(` en
  pruebas con `async`.
- Relacionada: L-042, L-120.
- Origen: Gestion-CasaRepuestos, bloque 6, 2026-12-08.

### L-171 · Dos defensas que se cubren entre sí: quitar una sola no hace fallar ninguna prueba
- **Error:** el ejecutor del nodo tiene una fila de escrituras en el proceso **y** `BEGIN IMMEDIATE` con `busy_timeout`.
  El comentario de la prueba de concurrencia decía que fallaba sin la fila; al quitarla, siguió en verde. Tampoco falló
  una prueba con una operación más larga que el `busy_timeout`, porque Microsoft.Data.Sqlite además reintenta ante
  `SQLITE_BUSY` hasta el tiempo límite del comando (30 s por defecto). Fallaron recién sin las dos defensas
  (`database is locked`, como en L-013).
- **Regla:** antes de escribir «esta prueba falla sin X», romper X y verlo (L-050, L-060). Si hay defensas redundantes,
  se rompen de a una **y** juntas, y se documenta qué prueba cubre a cuál; una prueba que no falla sin lo que dice
  proteger se borra o se reescribe, no se deja con un comentario falso.
- **Cómo verificarlo:** el registro de mutaciones del bloque dice qué se rompió, qué prueba falló y cuáles quedaron en
  verde.
- Relacionada: L-013, L-060, L-101.
- Origen: Gestion-CasaRepuestos, bloque 6, 2026-12-08.

### L-172 · `python -I` deja afuera los paquetes instalados con `pip` en la carpeta del usuario
- **Error:** para transcribir un video se corrió el script con `python -I` (la norma para no cargar código de la
  carpeta actual) y falló con `No module named 'httpx2'`: `pip install` sin entorno virtual puso parte de las
  dependencias en el *site-packages* del usuario (`%APPDATA%\Python\…`), y `-I` también desactiva ese directorio.
  Parecía una instalación rota.
- **Regla:** `-I` sirve para scripts de solo biblioteca estándar (como los de `herramientas/`). Si el script necesita
  paquetes instalados, usar `python -P` (no agrega la carpeta del script ni la actual a `sys.path`, pero conserva los
  paquetes del usuario) o, mejor, un entorno virtual. Correrlo igual desde una carpeta propia, nunca desde la que tiene
  lo descargado.
- **Cómo verificarlo:** `python -P -c "import <paquete>"` funciona donde `python -I -c "import <paquete>"` falla.
- Origen: base de conocimiento, `herramientas/transcribir-video.py`, 2026-12-09.

### L-173 · Filtrar por «todavía sin hash» cuando el `DbContext` ya aplica el hash al guardar: el filtro no encuentra a nadie
- **Error:** para reemplazar las contraseñas públicas de los usuarios de ejemplo, el inicializador filtraba los usuarios
  «con la contraseña todavía en texto plano» después de sembrarlos. El `DbContext` tenía un `SaveChanges` sobrescrito
  que aplica el hash a toda contraseña nueva o modificada, así que el filtro siempre daba vacío y la clave del
  repositorio seguía sirviendo. Lo detectó la prueba que iniciaba sesión con la clave vieja y esperaba el rechazo.
- **Regla:** antes de identificar filas por un estado intermedio (sin hash, sin cifrar, sin normalizar), revisar si el
  `DbContext` o un interceptor ya lo transforma al guardar. Para saber «qué creó este paso», comparar los Id previos con
  los posteriores (o marcar las filas), no inferirlo de un estado que otra capa puede cambiar.
- **Cómo verificarlo:** buscar sobrescrituras de `SaveChanges`/`SaveChangesAsync` e interceptores en el `DbContext`;
  probar el efecto observable (el login con la clave vieja falla), no solo que el código «recorrió» las filas.
- Relacionada: L-023.
- Origen: Tempus-Care, corrección de seguridad C4 (datos de ejemplo con clave de demo), 2026-12-10.
- Temas: dotnet, seguridad, pruebas

### L-174 · La rotura no compiló y `dotnet test --no-build` corrió el binario anterior: un verde falso
- **Error:** para demostrar que una prueba de concurrencia falla sin la protección (L-060), se quitó la protección y se
  encadenó `dotnet build …; dotnet test --no-build …`. La rotura dejó un parámetro sin usar, que con
  `TreatWarningsAsErrors` es un error de compilación. El build falló, pero el `;` siguió adelante y `--no-build` corrió
  el binario de antes, con la protección intacta: «2 de 2 correctas», como si la protección sobrara. Se notó porque la
  salida del build mostraba un `error CS9113`.
- **Regla:** en una rotura a propósito, el resultado de las pruebas solo vale si **ese** build terminó bien. Encadenar
  con `&&` o comprobar el código de salida del build antes de correr las pruebas, y tratar «no compila» como resultado
  inválido, no como verde. Con advertencias como errores, romper con `if (false)` o dejando un parámetro sin usar
  tampoco compila: usar una condición que el compilador no pueda descartar.
- **Cómo verificarlo:** el script de roturas imprime «NO COMPILA» y no corre las pruebas si el build falla; a mano,
  `dotnet build … && dotnet test --no-build …`.
- Relacionada: L-151 (binario mutado por la fecha), L-059, L-060.
- Origen: Gestión para casas de repuestos, bloque 7 (Inventario), 2026-12-10.
- Temas: pruebas, dotnet, proceso
- **Se repitió (Gestión para casas de repuestos, Auditoría, bloque 47, 2026-12-22):** un guion de roturas mostraba los
  errores de compilación pero seguía con `dotnet test --no-build`. Dos roturas dejaron una directiva y un parámetro sin
  usar, no compilaron, y las dos tandas dieron verde con los binarios viejos. **Regla extendida:** el guion corta si
  `dotnet build` sale con error, y compila las roturas con `-p:TreatWarningsAsErrors=false`. Un verde en una tanda de
  roturas se investiga siempre antes de creerle.

### L-175 · Editar un documento con `Path.write_text` en Windows lo pasó entero a CRLF
- **Error:** para un reemplazo de texto en dos documentos Markdown se usó un script de Python con `read_text` /
  `write_text`. En Windows, `write_text` traduce cada `\n` a `\r\n`: los dos archivos quedaron con finales CRLF
  enteros. Git avisó «CRLF will be replaced by LF» y el diff parecía chico porque normaliza al comparar, pero la copia
  de trabajo había cambiado completa. Además rompía la regla de editar documentos con la herramienta de edición.
- **Regla:** los documentos y el código se editan con la herramienta de edición (L-054/L-058). Si un script tiene que
  escribir texto, abrir con `newline=""` (o `write_text(..., newline="")` desde Python 3.13) para conservar los finales
  de línea, y comprobar después con `file` o `git diff --stat`.
- **Cómo verificarlo:** después de cualquier escritura por script, `git status` sin avisos de CRLF y `file <archivo>`
  sin «with CRLF line terminators».
- Relacionada: L-054, L-058.
- Origen: Gestión para casas de repuestos, bloque 9 (Compras), 2026-12-10.
- Temas: windows, proceso
- **Se repitió (Gestión para casas de repuestos, bloque 15, 2026-12-12):** un ayudante de Python para reemplazar texto
  leía con `read_text` y escribía con `write_text`. Intentaba conservar los finales de línea mirando si había `\r\n`,
  pero `read_text` ya los había convertido a `\n`, así que la comprobación nunca daba verdadero, y `write_text` dejó en
  CRLF 30 archivos de un repositorio con `eol=lf`. Git normaliza al comparar, así que el diff se veía bien y las
  pruebas pasaban. Se notó porque el script de roturas a propósito no encontró su primer texto (buscaba `\n` en un
  archivo CRLF) y no rompió nada. Se pasaron a LF con `read_bytes`/`write_bytes`. Al aplicar la regla: en scripts de
  edición, leer y escribir **bytes** (o `newline=""` en los dos lados), y después de una tanda de ediciones correr
  `git ls-files --eol | grep w/crlf`.
  Pasó también por otra vía en el bloque 16: `dotnet sln add` reescribió `Repuestos.slnx` en CRLF. La comprobación vale
  después de cualquier herramienta que reescriba archivos, no solo de los scripts propios.
- **Se repitió (Gestión para casas de repuestos, bloque 17, Caja, 2026-12-13):** `dotnet ef migrations add` escribió la
  migración nueva y el snapshot en CRLF, en un repositorio con `eol=lf`. Al corregirlo, el barrido «todo lo que
  `git ls-files --eol` marque `w/crlf` → LF» pasó también a LF `tests/Planillas/lista-norte.csv`, una planilla de
  prueba guardada byte a byte en CRLF a propósito (`tests/Planillas/** binary`). Se restauró con `git checkout`. Al
  aplicar la regla: el barrido toma solo los archivos con atributo de texto (`attr/text`), nunca los `-text` o
  `binary`, y se mira la lista antes de convertir.
- **Se repitió (Gestión para casas de repuestos, bloque 32, 2026-12-19):** para renombrar unas constantes en un archivo
  de pruebas se escribió un script de Python con `read_text`/`write_text` (en vez de la herramienta de edición, como
  pide L-054): el archivo quedó entero en CRLF en un repositorio con `eol=lf`. Compiló y las pruebas pasaron; lo
  detectó `dotnet format --verify-no-changes` (errores `ENDOFLINE`) antes de confirmar. El script de roturas a
  propósito, escrito antes, tenía el mismo defecto al restaurar los archivos y se corrigió a bytes antes de correrlo.
  **Regla reforzada:** para cambios en un solo archivo, la herramienta de edición siempre; un script de edición solo
  para muchos archivos, y entonces con `read_bytes`/`write_bytes` desde la primera línea (nunca `read_text`/`write_text`).
  En .NET, `dotnet format --verify-no-changes` antes de cada commit lo detecta aunque Git normalice el diff.
- **Se repitió (Gestión para casas de repuestos, equivalencias y compatibilidad, 2026-12-21):** `dotnet ef migrations
  add` escribió la migración, su Designer y el snapshot en CRLF. La revisión con un bucle de `grep -c $'\r'` dentro de
  `$(…)` dio números que no eran los CR y no lo mostró; `git ls-files --eol` (columna `w/crlf`) sí. Se pasaron a LF
  los tres archivos, conservando el BOM (L-198).

### L-176 · Un `CHECK (columna > 0)` sobre una columna que admite `NULL` deja pasar el `NULL`
- **Error:** la tabla de cambios masivos de precios tenía `CHECK (tipo <> 'Aumento' OR (porcentaje > 0 AND …))` con
  `porcentaje` anulable (otros tipos de cambio no lo llevan). La intención era «un aumento siempre tiene porcentaje
  positivo». Con `porcentaje = NULL`, `NULL > 0` da `NULL`, el `OR` da `NULL` y un `CHECK` que da `NULL` **no rechaza**
  la fila (solo rechaza el `FALSE`). Lo detectó la prueba de esquema con SQL crudo que insertaba un aumento sin
  porcentaje y esperaba el código 275 (`SQLITE_CONSTRAINT_CHECK`).
- **Regla:** en un `CHECK` sobre columnas anulables, escribir el `IS NOT NULL` explícito junto a cada comparación que
  debe exigir valor (`porcentaje IS NOT NULL AND porcentaje > 0`), o usar formas que nunca dan `NULL` (`IS`, `IS NOT`,
  `(x IS NULL) = (y IS NULL)`). Pasa igual en PostgreSQL: es la lógica de tres valores del estándar.
- **Cómo verificarlo:** por cada restricción que exige un valor en una columna anulable, una prueba con SQL crudo que
  inserta esa columna en `NULL` y espera el rechazo del `CHECK`.
- Relacionada: L-123 (restricciones con nombre).
- Origen: Gestión para casas de repuestos, bloque 11 (aumentos masivos), 2026-12-10.
- Temas: datos, sqlite, postgresql, pruebas
- **Se repitió (Gestión para casas de repuestos, bloque 14, 2026-12-12):** `CASE WHEN tipo = 'Pago' THEN medio IN
  (...)` con `medio` anulable dejaba guardar un pago sin medio: `NULL IN (...)` da `NULL` y el `CHECK` no rechaza.
  Pasó dos bloques después de escribir la lección, porque la forma era distinta (un `IN` dentro de un `CASE`, no una
  comparación `>`). Lo detectó la prueba de esquema con SQL crudo que insertaba el pago con `medio = NULL`. Se agregó
  `medio IS NOT NULL AND` y se regeneró la migración. Al aplicar la regla, buscar también `IN (...)`, `LIKE` y
  `BETWEEN` sobre columnas anulables, no solo `>` o `=`.
- **Se repitió (Gestión para casas de repuestos, restricciones de equivalencias, 2026-12-21):** el `CHECK`
  `(motor IS NULL AND motor_normalizado IS NULL) OR (motor IS NOT NULL AND length(motor_normalizado) BETWEEN 1 AND 60)`
  aceptaba un motor con el normalizado en NULL (`length(NULL)` da NULL y el `OR` también). Lo detectó la prueba de
  esquema que inserta ese caso; se agregó el `IS NOT NULL` explícito.

### L-177 · Una sección nueva insertada a mitad de otra deja huérfanas las líneas que seguían
- **Error:** en un registro de decisiones con una sección por decisión, dos decisiones nuevas se insertaron después de
  una viñeta de la última sección y no al final de esa sección. Las líneas que seguían (una de esa decisión y otra que
  ya estaba fuera de lugar desde una inserción anterior) quedaron debajo de la última decisión nueva, como si fueran
  suyas. Se notó días después, al leer la decisión para el bloque siguiente.
- **Regla:** al insertar una sección en un documento por secciones, el texto de anclaje es el final completo de la
  sección anterior (o el encabezado de la siguiente), no una viñeta intermedia. Después de insertar, leer las líneas
  que quedaron justo debajo de lo nuevo.
- **Cómo verificarlo:** `git diff` de la inserción: no debe haber líneas de contexto de la sección anterior debajo del
  bloque agregado; y cada sección termina con viñetas de su propio tema.
- Relacionada: L-054.
- Origen: Gestión para casas de repuestos, `decisiones.md` (D-30/D-31 dentro de D-29), corregido en el bloque 11, 2026-12-10.
- Temas: proceso

### L-178 · Una simulación con un método que modifica el objeto, y después se lee el objeto como si fuera el original
- **Error:** la vista previa de una lista de precios calculaba el precio que quedaría llamando a
  `precio.Redefinir(...)` sobre una copia leída sin seguimiento (no se guarda nada). Después decidía la situación de la
  fila preguntando «¿el precio de hoy ya es de la lista de este proveedor?» sobre esa misma copia, que la simulación
  acababa de convertir en precio de esa lista. Todo artículo manual salía como «se actualiza» en vez de «se reemplaza
  si se elige», y al aplicar se habría pisado sin preguntar. Lo detectó la prueba de integración que espera
  «reemplaza» para un precio manual.
- **Regla:** cuando se simula con un método que muta el objeto, todo lo que dependa del estado original (situación,
  comparaciones, valores «de antes») se calcula y se guarda **antes** de simular, o la simulación trabaja sobre una
  copia separada de la que se usa para decidir. Nombrar la variable de forma que no invite a leerla después (por
  ejemplo, `copiaParaSimular`).
- **Cómo verificarlo:** una prueba por cada rama de la decisión que use un estado de partida distinto del resultado de
  la simulación (acá: manual → «reemplaza»); y una rotura que mueva la decisión después de la simulación tiene que
  hacerla fallar.
- Relacionada: L-129 (reparar el estado después de la acción tapa el efecto).
- Origen: Gestión para casas de repuestos, bloque 12 (importación de listas), 2026-12-10.
- Temas: diseno, pruebas

### L-179 · Un archivo de prueba armado con Office lleva el nombre de quien lo creó
- **Error:** para probar un importador se armaron planillas con Excel por COM (`.xlsx`, `.xls`, `.csv`). Excel escribió
  autor y «guardado por» con el nombre de la cuenta de Office en `docProps/core.xml` del `.xlsx` y en las propiedades
  del `.xls`. Iban a quedar en el repositorio. Se vio con `file lista.xls` antes de confirmar.
- **Regla:** todo archivo binario generado con Office (u otra aplicación con cuenta) se revisa antes de agregarlo:
  `file <archivo>` para `.xls`/`.doc`, y `docProps/core.xml` dentro de los `.xlsx`/`.docx`. Al generarlo por COM,
  `RemovePersonalInformation = $true` en el libro antes de guardar (no cambiar el `UserName` de la aplicación: es la
  configuración de la persona).
- **Cómo verificarlo:** `grep -a -i "<nombre>"` sobre los binarios y sobre el `core.xml` descomprimido no encuentra
  nada.
- Relacionada: HIGIENE-DE-PROCEDENCIA.md.
- Origen: Gestión para casas de repuestos, bloque 12 (planillas de prueba del importador), 2026-12-10.
- Temas: proceso, pruebas, windows

### L-180 · Cerrar un servidor no corta las conexiones que ya tenía abiertas
- **Error:** un puerto temporal (la ventana de emparejamiento) se "cerraba" soltando el servidor, que abortaba la
  tarea que acepta conexiones. Pero cada conexión corría en su propia tarea (`tokio::spawn`) y seguía viva: un cliente
  que reutilizaba su conexión *keep-alive* seguía siendo atendido por un puerto que ya no existía. La prueba de punta a
  punta lo vio porque reintentaba con el mismo cliente.
- **Regla:** si cerrar un servidor es parte de la seguridad o del protocolo (ventanas temporales, revocar acceso,
  apagar), cerrar también las conexiones abiertas: las tareas de conexión viven en un conjunto que muere con el
  servidor (en tokio, un `JoinSet` dentro de la tarea que acepta, recogiendo las terminadas con `try_join_next`).
- **Cómo verificarlo:** prueba con el **mismo** cliente: un pedido que abre la conexión, cerrar el servidor, y el
  siguiente pedido tiene que fallar con error de conexión, no con una respuesta de la aplicación.
- Relacionada: L-163 (revisar el permiso en cada pedido: es la otra mitad del mismo problema).
- Temas: seguridad, pruebas
- Origen: Puente, Fase 4c (2026-12-11), `regresion_al_cerrar_la_ventana_tampoco_se_atiende_una_conexion_ya_abierta`.

### L-181 · El núcleo falso de las e2e tiene que emitir los eventos que el real emite como efecto de un comando
- **Error:** la pantalla volvía a pedir el estado cuando el núcleo avisaba un cambio (evento), como hace la app real
  después de confirmar u olvidar. El núcleo falso respondía el comando pero no emitía el evento: el encabezado quedaba
  con el estado viejo y las e2e fallaban por una diferencia entre el falso y el real, no por la pantalla.
- **Regla:** cuando un comando del núcleo real tiene un efecto que la UI escucha (eventos, avisos), el falso lo imita
  **después** de responder (asíncrono, como llega en la app), en un solo lugar que envuelve esos comandos.
- **Cómo verificarlo:** romper a propósito la escucha del evento en la pantalla: alguna e2e tiene que fallar.
- Relacionada: L-156 (núcleo falso inyectado).
- Temas: frontend, pruebas
- Origen: Puente, Fase 4c (2026-12-11), `ui/e2e/nucleo-falso.ts` (`yAvisar`).

### L-182 · `title` no es el nombre accesible de un botón que tiene texto
- **Error:** un botón de estado mostraba solo «Conectado» y llevaba `title="Conexión con la otra PC"`. El nombre
  accesible es el texto («Conectado»), así que un lector de pantalla no decía qué era, y la prueba que lo buscaba por
  su rol y nombre no lo encontraba.
- **Regla:** si el texto visible no alcanza para saber qué hace el control, poner `aria-label` con qué es **y** su
  estado («Conexión con la otra PC: Conectado»), no `title`.
- **Cómo verificarlo:** buscar el control en la e2e con `getByRole('button', { name: ... })` por lo que hace.
- Temas: frontend, diseno
- Origen: Puente, Fase 4c (2026-12-11), botón de estado del encabezado.

### L-183 · Conectarse a un puerto cerrado falla al momento en Linux y tarda ~2 s en Windows
- **Error:** una prueba apagaba el servidor, esperaba 500 ms y comprobaba que el cliente ya se veía "sin conexión".
  En Linux el rechazo llega al instante; en Windows el sistema reintenta la conexión unos 2 s antes de rendirse, y la
  prueba falló solo en la CI de Windows.
- **Regla:** no esperar un tiempo fijo por algo que depende de la red del sistema operativo: esperar la condición
  (sondeo cada 20 ms) con un tope holgado (varias veces lo que tarda el sistema más lento), y recién entonces
  comprobar lo demás.
- **Cómo verificarlo:** la CI corre en Windows además de Linux; una prueba nueva de red no se da por buena hasta ver
  las dos en verde.
- Relacionada: L-042 (tiempos límite propios), L-084 (nada fijo de un sistema operativo).
- Temas: pruebas, windows
- Origen: Puente, Fase 4c (2026-12-11), `si_el_par_esta_apagado_el_enlace_reintenta_y_se_pone_al_dia_cuando_vuelve`.

### L-184 · Una función síncrona que lanza tareas con `tokio::spawn` se cae si la llama un comando de Tauri que no es `async`

- **Error:** `Nodo::conectar` (síncrona) lanzaba el enlace con `tokio::spawn`, con un comentario "tiene que llamarse
  dentro del *runtime*". Las pruebas la llamaban desde `#[tokio::test]` y la app al arrancar desde
  `async_runtime::spawn`: todo dentro, CI en verde. Pero el comando IPC `confirmar_emparejamiento` no era `async`, y
  Tauri corre esos comandos en el hilo principal, fuera del *runtime*: la app se cerró con `there is no reactor
  running` recién en la prueba real, al confirmar el emparejamiento.
- **Regla:** un componente que lanza tareas guarda el `tokio::runtime::Handle` al crearse (en Tauri,
  `tauri::async_runtime::handle().inner().clone()`) y lanza con `handle.spawn`, en vez de depender del contexto de
  quien llama. Una precondición de contexto escrita solo en un comentario no la hace cumplir nadie, y las pruebas
  asíncronas la cumplen sin querer.
- **Cómo verificarlo:** buscar `tokio::spawn` en funciones no `async` alcanzables desde comandos síncronos; una prueba
  que llame a esa función desde `std::thread::scope` (un hilo sin *runtime*) y exija que no entre en pánico.
- Relacionada: L-170 (hilos del pool en pruebas asíncronas).
- Origen: Puente, prueba real entre las dos PCs (Fase 4c), Windows, 2026-12-11.
- Temas: concurrencia, pruebas

### L-185 · Integrar lecciones sin `--proyecto` deja en el proyecto la cita con el número provisorio

- **Error:** se corrió `integrar-lecciones.py --push` sin `--proyecto`; la lección pasó a L-184 en la base, pero
  `docs/lecciones-aprendidas.md` de Puente seguía citando el número provisorio, que ya no existe. Hubo que
  corregirlo a mano después de subir, porque la integración ya estaba firme y el script no tenía nada que integrar.
- **Regla:** antes de integrar, leer el «Origen» de cada pendiente, buscar `L-W<n>` en ese proyecto y pasar un
  `--proyecto RUTA` por cada uno que lo cite.
- **Cómo verificarlo:** después de integrar, buscar el número provisorio viejo en los proyectos del «Origen»: no debe
  aparecer en ningún lado.
- Origen: base de conocimiento, integración de L-184 citada por Puente, Windows, 2026-12-11.
- Temas: proceso

### L-186 · En SQLite una clave primaria repetida da 1555, no el 2067 de un índice único

- **Error:** la prueba de esquema esperaba `SQLITE_CONSTRAINT_UNIQUE` (2067) al repetir un recargo por medio de pago,
  cuya tabla tiene clave primaria compuesta (negocio, medio). SQLite respondió `SQLITE_CONSTRAINT_PRIMARYKEY` (1555):
  la clave primaria tiene su propio código extendido aunque por dentro sea un índice único. En PostgreSQL los dos casos
  dan `23505`.
- **Regla:** al afirmar el código de un rechazo (L-066), tomarlo del tipo de restricción que se viola: clave primaria
  1555, índice o `UNIQUE` 2067, `CHECK` 275, clave foránea 787. Si el código traduce errores de la base a errores de la
  app, tratar 1555 y 2067 como «repetido» en SQLite, igual que `23505` en PostgreSQL.
- **Cómo verificarlo:** cada constante de código de la prueba de esquema tiene al menos un caso que la produce; buscar
  en el traductor de errores del host que 1555 esté junto a 2067.
- Origen: Gestión para casas de repuestos, bloque 13 (Ventas), `EsquemaDeVentasTests`, Windows, 2026-12-11.
- Temas: sqlite, pruebas

### L-187 · Con un reloj fijo, «el último movimiento» por fecha es cualquiera de los que empatan

- **Error:** una prueba tomaba el último movimiento de stock ordenando por momento y después por tipo, para comprobar el
  de la venta. Con el reloj de prueba fijo, la recepción y la venta tenían el mismo momento, y el desempate por el
  nombre del enumerado devolvió la recepción. La prueba falló por cómo elegía la fila, no por el código.
- **Regla:** con un reloj fijo, elegir la fila por lo que la identifica (tipo, documento de origen), no por orden
  temporal. Si el orden importa de verdad, que el reloj de prueba avance entre operaciones, y probarlo con ese reloj.
- **Cómo verificarlo:** buscar en las pruebas `OrderBy(…Momento…).Last()` o `First()` sobre datos creados con un reloj
  fijo.
- Origen: Gestión para casas de repuestos, bloque 13 (Ventas), `VentasTests`, Windows, 2026-12-11.
- Temas: pruebas
- **Se repitió (Gestión para casas de repuestos, ABC por margen, bloque 45, 2026-12-22), con ids en lugar de reloj:**
  una prueba del corte del 80 % usaba dos márgenes iguales con `Guid.NewGuid()`, y el clasificador desempata por id.
  Pasó en la primera corrida y falló en la segunda, sin cambio de código. **Regla extendida:** si el código desempata
  por un id, una prueba con datos empatados fija los ids (`00000000-…-0001`) o usa valores distintos; nunca deja el
  empate a ids al azar. Para verificarlo: correr la prueba nueva varias veces seguidas antes de confirmarla.

### L-188 · Un proyecto de pruebas que no está en la solución no corre, y el total sigue en verde

- **Error:** el proyecto `Repuestos.CuentasCorrientes.Tests` existía en disco, pero no estaba en `Repuestos.slnx`.
  `dotnet test` sobre la solución lo salteó sin avisar: el resumen dio 484 de 484 en verde, y una revisión de código
  lo tomó como «todo probado». En realidad, el módulo nuevo no tenía ninguna prueba corriendo.
- **Regla:** al crear un proyecto de pruebas, agregarlo a la solución en el mismo paso y confirmar que su nombre
  aparece en el resumen de `dotnet test` y que el total subió. Además, una prueba de arquitectura que recorra los
  `.csproj` de `src/` y `tests/` y falle si alguno no está en la solución.
- **Cómo verificarlo:** sacar a propósito una línea `<Project>` de la solución: la prueba de arquitectura tiene que
  fallar nombrando ese proyecto.
- Relacionada: L-101 (una protección se prueba rompiéndola).
- Origen: Gestión para casas de repuestos, bloque 14 (cuentas corrientes), Windows, 2026-12-12.
- Temas: pruebas, dotnet, proceso

### L-189 · Una regla de ArchUnitNET que lee `Target.Namespace` se cae con los parámetros genéricos

- **Error:** la regla «el dominio no conoce infraestructura» recorría `tipo.Dependencies` y leía
  `d.Target.Namespace.FullName`. Un `string.Join` con cuatro argumentos hizo que el compilador (.NET 9+) generara un
  ayudante `<PrivateImplementationDetails>.InlineArrayAsReadOnlySpan<TBuffer, TElement>`. Sus parámetros genéricos
  son dependencias sin espacio de nombres, y la regla se cayó con `NullReferenceException` en vez de informar. La falla
  no fue silenciosa, pero tapaba los hallazgos reales de esa regla hasta arreglarla.
- **Regla:** en una regla que recorre dependencias, tratar `Namespace` como anulable (`?.FullName` y descartar los
  nulos). Un genérico no es un tipo prohibido: lo que se le pasa en concreto aparece como otra dependencia. Para
  averiguar qué tipo es, hacer que la regla lo informe un momento en vez de adivinar.
- **Cómo verificarlo:** una clase del dominio con `string.Join(sep, a, b, c, d)` o una expresión de colección; la regla
  tiene que pasar y seguir fallando con una dependencia prohibida de verdad.
- Origen: Gestión para casas de repuestos, bloque 15 (Identidad), `HashDeSecreto`, Windows, 2026-12-12.
- Temas: dotnet, diseno, pruebas

### L-190 · Windows PowerShell 5.1: el cuerpo de una petición no sale en UTF-8 y la salida de un programa se suma a lo que devuelve la función

- **Error 1:** un script de prueba creaba un usuario con `Invoke-RestMethod -Body ($datos | ConvertTo-Json)
  -ContentType "application/json"`. El nombre llevaba «ñ» y el servidor respondió 400 `entrada_invalida`: la 5.1 manda
  un cuerpo de texto en ISO-8859-1, que no es JSON UTF-8 válido. El servidor tenía razón; el error era del cliente.
- **Error 2:** una función hacía `& programa.exe ...; return $LASTEXITCODE`. Lo que el programa escribe en la consola
  también es salida de la función, así que devolvía `[líneas..., 0]`. `$codigo -eq 0` sobre un arreglo filtra y da
  `@(0)`, que vale falso: la prueba marcó FALLA en una actualización que había salido bien. Con el código 4 dio OK por
  casualidad (`@(4)` vale verdadero). Además, `Get-Content` leyó como ANSI una bitácora UTF-8 sin BOM («FallÃ³»).
- **Regla:** en Windows PowerShell 5.1: (1) los cuerpos se mandan en bytes, `-Body ([Text.Encoding]::UTF8.GetBytes($json))`
  con `-ContentType "application/json; charset=utf-8"`; (2) un programa externo dentro de una función va con
  `| Out-Host` (o `| Out-Null`) si la función devuelve un valor; (3) los archivos UTF-8 se leen con
  `Get-Content -Encoding UTF8`. Ante un 400 del propio servidor, reproducir la petición fuera del entorno difícil (sin
  servicio, sin administrador) y probar las variantes antes de tocar el servidor.
- **Cómo verificarlo:** incluir un texto no ASCII («ñ», tildes) en los datos de prueba; comprobar el tipo de lo que
  devuelve la función (`$codigo.GetType().Name` debe ser `Int32`, no `Object[]`); buscar `Ã` en lo que el script muestra.
- Relacionada con L-167 (la 5.1 lee un `.ps1` UTF-8 sin BOM como ANSI).
- Origen: Gestión para casas de repuestos, bloque 16 (T-02, prueba real del nodo como servicio de Windows), 2026-12-13.
- Temas: proceso, pruebas

### L-191 · Un PR apilado que se une después de su base termina en una rama cerrada, no en `development`

- **Error:** tres PR en cadena: #9 (`feat/aumentos-masivos` → `development`), #10 (`feat/importacion-listas` →
  `feat/aumentos-masivos`) y #11 (`feat/ventas` → `feat/importacion-listas`). Se unieron en ese orden, en dos
  segundos. GitHub cambia la base de un PR apilado a `development` solo si la rama base **se borra** al unir; como no se
  borraba, #10 y #11 se unieron a ramas ya cerradas. Los tres figuraban «MERGED», pero importación y ventas no estaban
  en `development`. Se notó dos días después, al querer unir el trabajo siguiente.
- **Regla:** en una cadena de PR, unir de a uno y, **antes** de unir el siguiente, cambiarle la base a `development`
  (`gh pr edit N --base development`) o borrar la rama ya unida para que GitHub lo haga solo. «MERGED» no prueba nada:
  comprobar que el último commit de cada rama está en `development`.
- **Cómo verificarlo:** `gh pr list --state merged --json number,baseRefName` (ninguno debe tener como base una rama
  `feat/…` ya cerrada) y `git merge-base --is-ancestor <commit> origin/development` con la punta de cada rama unida.
- Origen: Gestión para casas de repuestos, PR #9 a #11 (2026-12-12), corregido con los PR #12 a #15 el 2026-12-13.
- Temas: proceso, ci

### L-192 · Una rotura a propósito que no compila no prueba que las pruebas la detecten

- **Error:** para comprobar las pruebas de Caja se rompió el código a propósito con `if (false)` y reemplazando una
  llamada por un valor fijo. En un proyecto que trata las advertencias como errores, `if (false)` da CS0162 (código
  inalcanzable) y un parámetro del constructor sin usar da CS9113: 5 de 12 roturas no compilaron y el script las contó
  como «detectadas». Hubo que reescribirlas.
- **Regla:** una rotura tiene que compilar y cambiar solo el comportamiento: una condición que nunca se cumple pero el
  compilador no puede probar (`importe < Dinero.Cero` donde ya se validó que es positivo), o llamar a la dependencia e
  ignorar su resultado en vez de no llamarla. El script de roturas separa «no compila» de «la detectó» y trata la
  primera como rotura inválida, no como éxito.
- **Cómo verificarlo:** el informe de roturas tiene que mostrar cuántas pruebas fallaron en cada una; un «0 pruebas
  fallan (no compila)» no cuenta. Repetir hasta que todas compilen.
- Relacionada con L-101 (las reglas se prueban rompiéndolas) y L-060.
- Origen: Gestión para casas de repuestos, bloque 17 (Caja), 2026-12-13.
- Temas: pruebas, dotnet
- **Se repitió (Gestión para casas de repuestos, rutas de Ventas, 2026-12-14):** el script de roturas volvió a usar
  `if (false)` (CS0162) y a dejar una variable sin usar (CS8602 al reescribir); además, quitar un atributo dejó
  `using` sobrantes (IDE0005, también error con `EnforceCodeStyleInBuild`). El script buscaba solo `error CS` y contó
  una rotura que no compilaba como «sin resumen». Hay que buscar `error [A-Z]+\d+` (CS e IDE) y escribir las roturas
  como condiciones que compilan (`valor == decimal.MinValue`) desde el primer intento, no después.
- **Se repitió (Gestión para casas de repuestos, rutas de Inventario, 2026-12-14):** una rotura que invertía
  `articulo is null` dejó una desreferencia posiblemente nula (CS8602, error con `Nullable` y advertencias como
  errores). El script ya la marcó como «no compila» y se reescribió cambiando un valor (versión 1 en vez de 0). Al
  escribir una rotura, preferir cambiar un valor o un permiso antes que invertir una comprobación de nulo.
- **Se repitió (Gestión para casas de repuestos, rutas de Compras, 2026-12-14):** de 10 roturas, 4 no compilaban
  como estaban escritas; 2 se vieron al releer el script y 2 las marcó el script (CS0165 por una variable de un patrón
  que dejó de asignarse, CS8602 por quitar un `is null`). Todas tocaban comprobaciones de nulo o patrones `is { } x`.
  Reescritas con `??` o `??=` (cambiar el valor, no la comprobación) compilaron y fueron detectadas.

### L-193 · Git Bash reescribe los argumentos que parecen rutas al llamar a un programa de Windows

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
- **Se repitió (Gestión para casas de repuestos, rutas de la importación de artículos, 2026-12-21):** el script de
  roturas pasaba `"/api/importaciones-de-articulos"` como argumento a `python -c` y llegó como
  `C:/Program Files/Git/api/...`. Dos roturas no se aplicaron (el `assert` de reemplazo único lo mostró). Se agregó
  `export MSYS_NO_PATHCONV=1` al principio del script.

### L-194 · Una colección leída sin `ORDER BY` no tiene orden: la prueba no puede suponer el de inserción
- **Error:** una prueba de integración comparaba los egresos de caja de una venta anulada (efectivo y débito) como
  lista ordenada. Los egresos salen de los pagos de la venta, que EF carga con `Include` sin `ORDER BY`: SQLite los
  devolvió en otro orden y la prueba falló aunque el código estaba bien. Se corrigió la prueba.
- **Regla:** si la lectura no ordena, la prueba compara como conjunto (o ordena ella antes de comparar). Si el orden
  importa al usuario, lo fija la consulta con `ORDER BY` y la prueba lo verifica a propósito. Nunca se depende del
  orden de inserción o del plan del motor.
- **Cómo verificarlo:** en cada aserción sobre una lista leída de la base, buscar el `OrderBy` en la consulta; si no
  está, la aserción tiene que ser independiente del orden.
- Origen: Gestión para casas de repuestos, bloque 23 (anulación de ventas), 2026-12-14.
- Temas: pruebas, datos, sqlite, dotnet

### L-195 · En SQLite, EF reconstruye la tabla desde el `.Designer.cs`: el SQL de `Up()` no es lo que queda
- **Error:** para probar que la base defiende las restricciones nuevas se rompió a propósito el SQL de
  `AddCheckConstraint` en el `Up()` de la migración. Ninguna de las 3 roturas se detectó. En SQLite, cambiar un
  `CHECK` obliga a reconstruir la tabla, y EF la vuelve a crear con el **modelo de destino** de la migración
  (`.Designer.cs`), no con el texto de `Up()`. Rompiendo el `.Designer.cs`, las 3 se detectaron.
- **Regla:** en SQLite, una restricción cambiada por migración vale lo que dice el `.Designer.cs` (y el snapshot para
  la próxima). Revisar la migración generada mirando los dos archivos; una corrección a mano de un `CHECK` se hace
  en la configuración de la entidad y se regenera la migración, nunca editando solo `Up()`. Las roturas de base se
  hacen en el `.Designer.cs` (o en la configuración, regenerando).
- **Cómo verificarlo:** después de migrar una base de prueba, leer el `CREATE TABLE` de `sqlite_master` y comparar el
  `CHECK` con la configuración; una rotura en `Up()` que no hace fallar nada es la señal.
- Origen: Gestión para casas de repuestos, bloque 23 (anulación de ventas), 2026-12-14.
- Temas: sqlite, dotnet, datos, pruebas

### L-196 · Un multipart cortado en ASP.NET Core lanza `IOException`, no `InvalidDataException`
- **Error:** la lectura a mano de un formulario `multipart/form-data` atrapaba `InvalidDataException` para responder
  400. Una prueba con el cuerpo cortado (sin el separador de cierre) dio **500**: `ReadFormAsync` lanzó
  `IOException` («Unexpected end of Stream»). La forma rota de un multipart no es una sola excepción.
- **Regla:** al leer un formulario a mano, atrapar `InvalidDataException` (separadores o encabezados mal puestos) **y**
  `IOException` (cuerpo cortado) como entrada inválida; `BadHttpRequestException` con 413 (es una `IOException`) va
  antes, como «demasiado grande». Cada forma rota lleva su prueba: separadores mal puestos, cuerpo cortado, sin
  archivo y con dos.
- **Cómo verificarlo:** una prueba HTTP con `Content-Type: multipart/form-data; boundary=x` y un cuerpo que abre una
  parte y no la cierra: tiene que dar 400 con la forma única, nunca 500.
- Relacionada: L-031.
- Origen: Gestión para casas de repuestos, bloque 24 (importación de listas por HTTP), 2026-12-14.
- Temas: dotnet, seguridad, pruebas

### L-197 · EF Core no borra un hijo quitado de la colección si la relación no es en cascada
- **Error:** editar un artículo reemplazando su lista de códigos (`_codigos.Clear()` y volver a cargar) lanzó al
  guardar «The association between entity types … has been severed, but the relationship is … required». La FK
  hijo→padre estaba en `DeleteBehavior.Restrict` a propósito (los artículos no se borran), y con `Restrict` EF no
  borra los huérfanos: intenta poner la FK en nulo y no puede.
- **Regla:** al quitar hijos de una colección de un agregado, o la relación borra en cascada (y entonces EF borra el
  huérfano), o el caso de uso los marca para borrar explícitamente (`RemoveRange`) en la misma operación. No cambiar
  la FK de la base a `CASCADE` solo por esto si el padre nunca se borra: alcanza con borrarlos a mano. Conservar la
  entidad del hijo que sigue (misma clave natural) en vez de borrarlo e insertarlo, para no depender del orden de los
  comandos contra un índice único.
- **Cómo verificarlo:** una prueba de integración contra la base real que edite quitando un hijo y luego lo busque:
  ya no está, y el que siguió conserva su Id.
- Origen: Gestión para casas de repuestos, bloque 25 (editar artículos), 2026-12-14.
- Temas: dotnet, datos

### L-198 · Antes de normalizar un archivo generado, mirar la convención de los que ya están en el repo
- **Error:** `dotnet ef migrations add` escribió la migración nueva en CRLF y con BOM. Para dejarla «como las demás»
  se le quitó el CRLF y también el BOM, sin mirar: las 27 migraciones del repo tienen BOM, y el barrido le sacó el
  BOM también al snapshot del modelo, que quedó con un diff de todo el archivo en vez de 4 líneas. Se devolvió el BOM.
- **Regla:** normalizar un archivo generado hacia lo que ya tienen sus pares en git (`git show HEAD:<par> | head -c
  3`), no hacia una idea de cómo debería ser. Lo que diga `.gitattributes` manda sobre los fines de línea; el BOM no lo
  toca git y hay que mirarlo aparte.
- **Cómo verificarlo:** después de normalizar, `git diff --stat` del archivo existente tiene que mostrar solo el
  cambio real (un snapshot con una columna nueva son pocas líneas, no el archivo entero).
- Origen: Gestión para casas de repuestos, bloque 26 (historial de aumentos), 2026-12-14.
- Temas: dotnet, proceso

### L-199 · En xUnit, una tupla que contiene una colección se compara por referencia
- **Error:** `Assert.Equal(([id], false), (lista.Select(…).ToList(), hayMas))` falló con «Values differ» mostrando
  los dos lados iguales. `Assert.Equal` compara colecciones elemento por elemento solo cuando el valor de afuera es
  la colección; dentro de una tupla, la tupla usa `Equals` de cada miembro, y un arreglo contra una lista se compara
  por referencia.
- **Regla:** las tuplas en las aserciones, solo con valores (números, textos, Id, enumerados, `Dinero`). Una colección
  va en su propio `Assert.Equal` (o `Assert.Single`) para que se compare por contenido.
- **Cómo verificarlo:** buscar en las pruebas tuplas de `Assert.Equal` con `[`, `ToList()`, `ToArray()` o `Select(`
  adentro; un «Values differ» con los dos lados que se ven iguales es la señal.
- Origen: Gestión para casas de repuestos, bloque 26 (historial de aumentos), 2026-12-14.
- Temas: pruebas, dotnet

### L-200 · Una rotura «no detectada» puede ser equivalente en los datos de prueba: comprobarlo antes de agregar pruebas

- **Error:** para romper el chequeo «el evento está en `Contratos`» de una regla de arquitectura se cambió
  `!ns.EndsWith(".Contratos")` por `!(ns.EndsWith(".Alfa.Dominio") == false)`. En las muestras, el único evento fuera
  de `Contratos` era justo el de `Alfa.Dominio`: la regla rota señalaba lo mismo que la buena y el script informó
  «NO DETECTADA». Parecía un hueco de las pruebas y era una rotura mal escrita.
- **Regla:** ante una rotura no detectada, primero se razona qué resultado da la regla rota **sobre los datos de la
  prueba**. Si da el mismo, la rotura es equivalente y se reescribe para que apague el chequeo entero (`|| true`, un
  valor que nunca aparece), no para que lo cambie por otro que casualmente coincide. Solo si la rotura cambia el
  resultado y nadie lo nota falta una prueba.
- **Cómo verificarlo:** en el informe del bloque, cada «no detectada» lleva al lado por qué (equivalente o hueco) y,
  si era equivalente, el resultado de la rotura reescrita.
- Relacionada con L-192 (la rotura tiene que compilar) y L-059.
- Origen: Gestión para casas de repuestos, bloque 27 (Outbox), 2026-12-15.
- Temas: pruebas

### L-201 · Las pruebas de arquitectura van en el ciclo corto, no solo en la suite completa

- **Error:** para publicar eventos se inyectó un colaborador más en dos casos de uso que ya tenían 4. Las pruebas del
  módulo pasaron, y la regla «un caso de uso tiene como máximo 4 dependencias» falló recién en la suite completa, que
  con la PC cargada tardó más de 10 minutos. Hubo que rediseñar y volver a correrla. En la misma corrida falló otra
  prueba que ya se podía prever: una del Outbox de Ventas que fijaba la lista completa de eventos, y el alta de la
  cuenta ahora deja uno antes (el bloque anterior había pasado lo mismo con los movimientos de stock).
- **Regla:** en cada vuelta rojo-verde se corren, junto con las pruebas del módulo, las de arquitectura (son rápidas y
  miran toda la solución). Antes de agregar un parámetro al constructor de una clase, se cuentan los que tiene contra
  el límite de la regla. Antes de sumar escrituras a un registro compartido y ordenado (Outbox, auditoría, numeración),
  se buscan las pruebas que fijan su contenido completo (`Outbox.Eventos(` sin filtro) y se corrigen en el mismo paso.
- **Cómo verificarlo:** el filtro de pruebas del ciclo corto incluye el proyecto de arquitectura, y la suite completa
  no encuentra fallas que una de esas dos búsquedas habría mostrado.
- Origen: Gestión para casas de repuestos, bloque 29 (eventos de Cuentas Corrientes), 2026-12-18.
- Temas: pruebas, proceso
- **Se repitió (Gestión para casas de repuestos, bloque 32, 2026-12-19):** en los eventos de Catálogo y Precios se
  sumó `CambiosDe…` al constructor de seis casos de uso sin contar sus dependencias, y la primera corrida fue la suite
  completa: falló R5 (cuatro casos de uso con 5) junto con 13 pruebas del Outbox que fijaban la lista entera. La
  búsqueda de `Outbox.Eventos(` sin filtro se hizo, pero no se corrigió en el mismo paso. Causa de fondo: al empezar
  la sesión no se leyeron las lecciones del tema (CLAUDE.md §1 del proyecto), y el bloque anterior del mismo tipo ya
  lo había dejado escrito. **Regla reforzada:** antes de repetir un tipo de bloque que ya se hizo (otro módulo con los
  mismos eventos, otra pantalla igual), leer la entrada de ese bloque en el historial y las lecciones que cita; y el
  ciclo corto es «pruebas del módulo + arquitectura», nunca directo a la suite completa.
- **Se repitió (Gestión para casas de repuestos, bloque 35, 2026-12-20):** la importación de stock y saldos agregó
  tablas a Inventario y Cuentas Corrientes, y las dos pruebas de esquema que fijan la lista exacta de tablas de cada
  módulo (`EsquemaDelInventarioTests`, `EsquemaDeCuentasTests`) fallaron recién en la suite completa. **Regla
  reforzada:** al agregar una tabla, buscar antes de la suite las pruebas que listan las tablas del prefijo del módulo
  (`grep -rn "LIKE 'inv_%'"`) e incluirlas en las pruebas filtradas.
- **Se repitió (Gestión para casas de repuestos, reposición de Predicción, 2026-12-21):** el ciclo corto corrió solo
  las pruebas del módulo (306 verdes) y el remuestreo del stock de seguridad quedó con cuatro parámetros públicos. Lo
  vio la suite completa (R4). Se pasó a `(serie, pronóstico, parámetros)`. Tercera vez: el ciclo corto encadena los dos
  proyectos (`dotnet test <módulo> && dotnet test <arquitectura>`; con los dos en un solo `dotnet test` no corre
  ninguna prueba y da «total: 0»), no confiar en acordarse.

### L-202 · Una rotura cuenta como detectada solo si corrieron pruebas y una falló, no por el código de salida

- **Error:** para gastar menos memoria se agregó `-nodeReuse:false` al `dotnet test` del script de roturas a propósito.
  Con Microsoft Testing Platform, `dotnet test` le pasa esa opción a cada ejecutable de pruebas, que la rechaza y sale
  con código 5 sin correr ninguna. El script daba por «detectada» toda rotura con código distinto de 0: informó 8 de
  8 detectadas sin haber corrido una sola prueba. Se descubrió recién porque la suite completa dio «total: 0».
- **Regla:** el veredicto de una rotura sale de la salida de las pruebas, no del código de salida: hubo pruebas
  (`total` mayor que 0) **y** al menos una falló por su aserción. Si no corrió ninguna, el resultado es «sin
  pruebas» y se investiga. Una opción nueva en el comando de pruebas se prueba primero sola, sobre el código sin
  romper, y se mira que el total sea el de siempre.
- **Cómo verificarlo:** el script de roturas distingue «detectada», «no detectada», «no compila» y «sin pruebas», y la
  corrida en verde previa con el mismo comando muestra el total esperado.
- Relacionada con L-200 y L-192 (la rotura tiene que compilar).
- Origen: Gestión para casas de repuestos, bloque 30 (contrato de nombres de Identidad, D-49), 2026-12-18.
- Temas: pruebas, dotnet

### L-203 · Con dos sesiones en paralelo, el número de una decisión se mira también en lo que la otra no confirmó
- **Error:** la segunda sesión escribió «D-54» en los comentarios de 15 archivos de código y 4 de pruebas mientras
  implementaba, porque era el siguiente número del remoto. Al ir a confirmar, la primera sesión ya tenía su propia
  D-54 escrita en la carpeta compartida de documentación, sin confirmar ni subir: hubo que renumerar a D-55 los 19
  archivos y rehacer el commit. Mirar solo el remoto no alcanza cuando la otra sesión escribe en la misma carpeta.
- **Regla:** mientras se implementa, el código cita la decisión con un marcador (`D-nn`) o no la cita; el número se
  toma al confirmar, mirando el remoto **y** `git diff` de la carpeta compartida (lo que la otra sesión escribió y
  todavía no confirmó). Si la otra ya tomó un número, se usa el siguiente. Si la carpeta compartida tiene cambios
  ajenos sin confirmar, los documentos propios se escriben en un worktree temporal y aparte del remoto
  (`git worktree add --detach … origin/<rama>`), para no meter en el commit los cambios de la otra sesión.
- **Cómo verificarlo:** antes de confirmar, `git grep -n "D-nn"` no encuentra nada, y el número elegido no aparece
  ni en el remoto ni en `git diff` de la carpeta compartida.
- Relacionada con L-201.
- Origen: Gestión para casas de repuestos, bloque 33 (eventos de Compras e Identidad), 2026-12-19.
- Temas: proceso

### L-204 · Una rotura a propósito se deshace con los bytes guardados, no con `git checkout`
- **Error:** el script de roturas restauraba cada archivo con `git checkout -- archivo`. Las roturas caían sobre clases
  nuevas (`CambiosDe…`, `EventosDe…`) que todavía no estaban en git: `checkout` habría fallado y la rotura habría
  quedado puesta, con las corridas siguientes midiendo dos roturas a la vez. Además, los patrones con `\n` no
  coincidían con los archivos de trabajo en CRLF (Windows con `eol=lf` en el repo). Se vio al revisar el script,
  antes de correrlo.
- **Regla:** el script lee los bytes del archivo antes de romperlo y los vuelve a escribir en un `finally`. Adapta los
  patrones a los fines de línea del archivo (`\r\n` si los tiene), y una rotura cuyo texto no aparece exactamente una
  vez se informa, no se salta en silencio. Al terminar, otra corrida en verde con el mismo filtro y el mismo total.
- **Cómo verificarlo:** el informe termina con «verde final» con el total de siempre y 0 errores, y `git diff` del
  código queda igual al de antes de las roturas.
- Relacionada con L-202 y L-175.
- Origen: Gestión para casas de repuestos, bloque 33 (eventos de Compras e Identidad), 2026-12-19.
- Temas: pruebas, windows

### L-205 · Una rotura a propósito tiene que compilar, y la que se escapa puede tener una segunda capa
- **Error:** en un proyecto con las advertencias tratadas como errores, 4 de 18 roturas no compilaron: `if (false)`
  (código inalcanzable), borrar la única línea que usaba un parámetro del constructor primario (parámetro sin usar) y
  cambiar el tipo de lo que devolvía una lambda. El script las informó como «no compila», pero no midieron nada y hubo
  que rehacerlas. Otra rotura (sacar la comprobación de versión de un caso de uso) «se escapó»: la protegía también el
  token de concurrencia de EF, una segunda capa, así que no era un hueco de las pruebas.
- **Regla:** la rotura mantiene contento al compilador: condiciones que no sean constantes (`&& fila < 0` en lugar de
  `false`), `_ = parametro;` en lugar de borrar su único uso, el mismo tipo de retorno. El script distingue «no
  compila» de «detectada» y la primera se rehace, nunca se cuenta. Una rotura que se escapa se investiga antes de
  escribir una prueba: si hay otra capa que protege lo mismo, se rompen las dos juntas y esa combinación tiene que
  quedar detectada.
- **Cómo verificarlo:** el informe no tiene ninguna línea «no compila» ni «se escapó» sin una rotura combinada
  detectada que la explique.
- Relacionada con L-202 y L-204.
- Origen: Gestión para casas de repuestos, bloque de la importación de stock y saldos (D-57), 2026-12-19.
- Temas: pruebas
- **2026-12-21:** una rotura que reemplazaba la única línea que usaba el reloj por `_ = sesion;` dejó un parámetro del
  constructor primario sin usar y no compiló. Reescrita para cambiar la condición (`if (reloj.Ahora() ==
  DateTimeOffset.MinValue)`), fue detectada.
- **2026-12-21, otra vez, con la segunda capa puesta por uno mismo:** la rotura `if (!await SigueComoSeVio(...) && false)`
  escapó porque la llamada se seguía ejecutando, y por dentro usaba `ObtenerParaModificar`, que fija la versión original
  de EF: con otra versión, el guardado fallaba solo y daba el mismo error. La comprobación «de solo lectura» tenía un
  efecto. Se cambió a una lectura pura y la rotura a `if (false && ...)`, que no ejecuta la llamada. Regla: para anular
  una condición, ponerla en corto (`false &&`) para que no corra; si con eso cambia el resultado, la condición tenía
  efectos que hay que quitar.

### L-206 · Un script de bash se edita solo cuando no está corriendo, y un `cat >` sin entrada se queda esperando

- **Error:** con un script de roturas corriendo en segundo plano, se le agregaron dos líneas al principio para
  corregir otra cosa. Bash lee el script de a pedazos mientras lo ejecuta: siguió leyendo desde la posición vieja del
  archivo nuevo, cortó una línea por la mitad y terminó con `unexpected EOF while looking for matching '"'` después de
  tres roturas. Antes, el primer intento de la misma tanda no hizo nada durante 10 minutos: el comando empezaba con un
  `cat > archivo` sobrante, sin heredoc, que se quedó esperando la entrada estándar y nunca llegó al resto.
- **Regla:** un script que está corriendo no se toca. Si hay que corregirlo, se espera a que termine o se lo detiene,
  y se lo vuelve a lanzar entero. Los scripts se escriben con la herramienta de archivos, no con un `cat >` dentro del
  mismo comando que los ejecuta, y los comandos largos en segundo plano se lanzan con `< /dev/null`: si algo pide
  entrada, falla enseguida en lugar de colgarse.
- **Cómo verificarlo:** si un comando en segundo plano no escribió nada en varios minutos, buscar un proceso esperando
  (`ps aux | grep cat`). Después de detener o romper un script que modifica archivos del proyecto, comparar con
  `git status` y con un respaldo de los archivos sin versionar (`cmp`) antes de seguir.
- Relacionada con L-192 (el script de roturas) y L-193 (Git Bash cambia los argumentos).
- Origen: Gestión para casas de repuestos, rutas de la importación de artículos (2026-12-21).
- Temas: windows, pruebas, proceso

### L-207 · El candado, la rotura y la restauración van en un solo comando; si el que espera el candado pasa a segundo plano, no se sigue

- **Error:** para una rotura a propósito se mandaron tres comandos seguidos: el primero esperaba el candado de la suite
  (`until mkdir …lock; do sleep 30; done`) y respaldaba el archivo; el segundo rompía el código; el tercero corría la
  prueba, restauraba desde el respaldo y borraba el candado. Otra sesión tenía el candado: a los 600 s el primero pasó
  a segundo plano sin haberlo tomado y los otros dos corrieron igual. La prueba corrió sin candado, `cp` del respaldo
  falló («No such file») y el archivo quedó roto; el `rmdir` final pudo haber borrado el candado de la otra sesión, y
  el primero, al tomarlo más tarde, habría respaldado la versión rota.
- **Regla:** tomar el candado, romper, probar y restaurar va en **un solo comando**, con
  `trap 'cp respaldo archivo; rmdir lock' EXIT` puesto justo después de tomarlo, y sin tiempo límite de la herramienta
  (en segundo plano si puede tardar). Un comando que espera un candado y pasa a segundo plano se detiene antes de
  seguir; el `rmdir` del candado solo lo hace quien lo tomó.
- **Cómo verificarlo:** después de cada rotura, `grep` de la marca de la rotura en el código (debe dar 0) y
  `git diff` del archivo contra lo esperado; `ls` del candado para ver de quién es antes de borrarlo.
- Relacionada con L-206 (scripts en segundo plano) y L-060 (probar la rotura).
- Origen: Gestión para casas de repuestos, equivalencias y compatibilidad (2026-12-21).
- Temas: windows, pruebas, proceso

### L-208 · Al subir la versión de un evento, una prueba lee un JSON literal de la versión anterior

- **Error:** un evento de sincronización pasó a la versión 2 con dos campos nuevos al final, y el comentario del
  contrato decía «la 1 se lee con grupo nulo y sin vehículos». Pero los campos nuevos eran `required`: System.Text.Json
  rechaza un JSON de la versión 1 (`missing required properties`). Solo había prueba del JSON de la versión 2, así
  que la lectura hacia atrás nunca se ejecutó. Lo encontró la revisión con agentes, después de fusionar.
- **Regla:** al subir `VersionDeEsquema`, se agrega una prueba que lee un JSON **literal** de la versión anterior con
  el tipo nuevo (o con el convertidor) y comprueba los valores por defecto. Los campos agregados no son `required`, o
  tienen un convertidor probado. Si la lectura todavía no existe, el comentario dice «pendiente», no «se lee» (L-050).
- **Cómo verificarlo:** por cada evento con versión mayor que 1, buscar en las pruebas un JSON fijo de cada versión
  aceptada. Romperlo a propósito: volver `required` un campo nuevo y ver que la prueba falla.
- Relacionada con L-050 (verificar antes de afirmar).
- Origen: Gestión para casas de repuestos, revisión del bloque de equivalencias (2026-12-21).
- Temas: pruebas, proceso

### L-209 · Reiniciar la clave de otro es entrar en su nombre: nunca sobre un par ni sobre un rol superior

- **Error:** el dueño podía darle una clave provisoria a cualquier usuario menos a sí mismo, con el mismo permiso
  (`GestionarUsuarios`) que suspender o cambiar el rol. Se razonó que «un administrador ya puede todo sobre otro». Pero
  suspender o cambiar un rol deja rastro con el nombre de quien lo hizo; reiniciar la clave le da a uno la identidad
  del otro: con dos Administradores, uno entraba como el otro y sus acciones quedaban firmadas con el nombre ajeno. Lo
  marcó una revisión automática de seguridad, no las pruebas.
- **Regla:** toda acción que entrega una credencial de otro usuario (clave provisoria, enlace de recuperación, token de
  acceso, «entrar como») se limita a usuarios de un rol **inferior** al de quien la ejecuta. Los pares y los superiores
  recuperan la suya por un canal propio (correo, soporte con verificación). Con la regla, una prueba de regresión que
  intenta hacerlo entre dos usuarios del rol más alto.
- **Se repitió el mismo día, por un rodeo:** el arreglo miraba solo el rol **del momento**. Un Administrador bajaba al
  otro a Encargado, le reiniciaba la clave, entraba como él y lo volvía a subir. Se cerró pidiendo el PIN del afectado
  para bajarle el rol, **en el mismo pedido**: una autorización de un solo uso que no dice para qué se dio (la de un
  descuento en el mostrador) no sirve como consentimiento para otra cosa.
- **Cómo verificarlo:** listar los casos de uso que escriben un secreto de otro usuario y, en cada uno, buscar la
  comprobación del rol del destino y su prueba con un par. Después, buscar los caminos que **cambian** ese rol
  (degradar, suspender y reactivar, mover de negocio) y escribir la prueba del rodeo completo. Romperlas a propósito.
- Relacionada con L-021 (sesión revocable) y L-025 (matriz de permisos).
- Origen: Gestión para casas de repuestos, clave provisoria del nodo (2026-12-21).
- Temas: seguridad, diseno

### L-210 · El valor por defecto de un enum en un pedido es el primero: nunca el más privilegiado

- **Error:** `PedidoDeCambioDeRol(int Version, Rol Rol, string? Pin)` con `enum Rol { Administrador, Encargado,
  Vendedor }`. System.Text.Json deja en su valor por defecto un parámetro que falta, así que un cuerpo sin `rol`
  llegaba como `Administrador` y promovía al usuario. El pedido vecino (`bool?`, `int?`) sí devolvía 400. Lo encontró
  la revisión con agentes, no las pruebas: ninguna mandaba el cuerpo incompleto.
- **Regla:** en los pedidos de la API, todo campo obligatorio que sea enum o número va anulable (`Rol?`, `int?`) y la
  ruta responde 400 si falta. Además, el primer valor (el 0) de un enum de permisos, estados o tipos no es el más
  privilegiado ni el más destructivo: o se deja un valor inválido en 0, o se ordena de menor a mayor permiso. Una
  prueba por ruta manda el cuerpo sin cada campo obligatorio.
- **Cómo verificarlo:** buscar records de pedido con enums o enteros no anulables (`grep -E "record Pedido.*\((int|[A-Z][a-z]+) "`)
  y, por cada uno, la prueba con el campo ausente. Romperla volviendo el campo no anulable.
- Relacionada con L-031 (entrada inválida nunca decide el negocio).
- **Se repitió (2026-12-22):** después de corregir el cambio de rol (un pedido sin `rol` promovía a Administrador), la invitación
  tenía el mismo defecto: `PedidoDeInvitacion(Rol Rol)` emitía una invitación de Administrador con un cuerpo vacío. La
  corrección se había hecho en un solo pedido sin buscar los demás. Regla agregada: al corregir un caso de L-210, buscar
  todos los pedidos con enums o enteros no anulables del proyecto (`grep -E "record Pedido\w*\(.*\b(Rol|int) "`), no
  solo el que reportó la revisión.
- Origen: Gestión para casas de repuestos, revisión con agentes de los bloques 34 a 39 (2026-12-21).
- Temas: seguridad, dotnet

### L-211 · Un estado restringido de la sesión se aplica en la política por defecto, no en cada permiso

- **Error:** con la clave provisoria la sesión no tenía acciones, y eso cerraba toda ruta que pide un permiso. Pero las
  que pedían «solo sesión» (cambiar el PIN, pedir una autorización con el PIN de otro, ver la caja) seguían abiertas.
  Quien dio la provisoria la conocía: entraba, le elegía un PIN al Encargado y autorizaba descuentos a su nombre. Se
  había anotado como «decisión pendiente» sin medir el efecto.
- **Regla:** cuando una sesión puede estar en un estado restringido (clave provisoria, cuenta sin verificar, segundo
  factor pendiente, suscripción vencida), la restricción va en la política por defecto y en la de respaldo, y las pocas
  rutas que sirven en ese estado lo declaran con una política propia. Así una ruta nueva queda cerrada salvo que diga
  lo contrario. Una prueba recorre las rutas de «solo sesión» con la sesión restringida.
- **Cómo verificarlo:** listar las rutas con `RequireAuthorization()` sin política y probar cada una con la sesión
  restringida; romper la política por defecto (que no mire el estado) y ver que la prueba falla.
- Relacionada con L-025 (matriz de permisos) y L-209 (reiniciar la clave de otro).
- Origen: Gestión para casas de repuestos, revisión con agentes de los bloques 34 a 39 (2026-12-21).
- Temas: seguridad, dotnet

### L-212 · Una promo con fecha se contrasta con el plazo de entrega antes de escribir el mensaje

- **Error:** la primera versión de una campaña de Navidad (21 de diciembre) prometía el servicio funcionando «el 24 a la
  noche». La propuesta comercial vigente decía 15 días hábiles de puesta en marcha: nadie que comprara lo iba a tener.
- **Regla:** antes de redactar una promo se piden o buscan la lista de precios y las condiciones vigentes (plazo, límites
  por plan, costos aparte). El mensaje usa la fecha como motivo para comprar, no como fecha de uso, si el plazo no llega.
- **Cómo verificarlo:** fecha de publicación + plazo de entrega ≤ fecha que promete la pieza; cada beneficio figura en
  las condiciones del plan más barato que se anuncia.
- Origen: Videos-Reels, campaña Navidad 2026 (2026-12-21).
- Temas: proceso

### L-213 · Una tolerancia de coma flotante se prueba inyectando el valor ruidoso, no esperando que el caso lo produzca

- **Error:** el redondeo hacia arriba al bulto recorta a 3 decimales para que `3.0000000000000004` no pida un bulto de
  más. La prueba armaba un caso completo (serie de 3, SES da 3 + 4e-16) y la rotura que quitaba el recorte escapó dos
  veces: en la cuenta `s + Q − stock` el ruido se perdía al restar números más grandes, y el resultado daba 3 justo.
- **Regla:** la tolerancia o el recorte se prueban sobre la función que los aplica, con el valor ruidoso escrito en la
  prueba (`3.0000000000000004`, `2.9999999999999996`) y uno apenas por encima del umbral que sí cuenta (`3.001`). Si la
  función es privada, se expone como `internal`. El caso de punta a punta queda como ejemplo, no como prueba del recorte.
- **Cómo verificarlo:** la rotura que quita la tolerancia (o la reemplaza por la comparación exacta) hace fallar una
  prueba cuyo dato de entrada es el valor ruidoso literal.
- Origen: Gestión para casas de repuestos, reposición de Predicción (bloque 43), 2026-12-21.
- Temas: pruebas

### L-214 · Un tope que depende del formato se decide por el contenido, no por la extensión

- **Error:** el tope de descompresión del lector de planillas se aplicaba si el nombre terminaba en `.xlsx`. Pero
  ExcelDataReader reconoce el formato por los bytes: el mismo zip enorme con el nombre `lista.xls` se leía igual y se
  saltaba el control. Lo encontró la revisión de seguridad automática del commit, no las pruebas.
- **Regla:** cuando la biblioteca que va a leer el archivo detecta el formato por el contenido, toda validación propia
  de ese formato (tamaño descomprimido, cantidad de partes, firma) se decide igual: por la firma de los bytes (`PK\x03\x04`
  para zip/xlsx/docx, `%PDF`, OLE `D0 CF 11 E0`), o se rechaza el archivo si la firma no coincide con la extensión. La
  extensión solo sirve para el mensaje al usuario.
- **Cómo verificarlo:** buscar condiciones sobre la extensión antes de una validación (`grep -n 'extension == "\.'`) y,
  por cada una, una prueba que mande el archivo peligroso con el nombre de otro formato aceptado.
- Relacionada con L-031 (entrada inválida nunca es un 500).
- Origen: Gestión para casas de repuestos, bloque 44 (2026-12-22).
- Temas: seguridad, dotnet

### L-215 · Una expresión de proyección compartida no siempre se traduce dentro de un Join de EF

- **Error:** para no repetir la proyección del resumen de artículo, se usó `Articulos.Select(AResumen)` como lado
  interno de un `Join`. Compiló, pero EF no lo tradujo: `InvalidOperationException` en tres pruebas de integración.
- **Regla:** una `Expression<Func<…>>` compartida se usa en un `Select` final; dentro de un `Join`, `GroupJoin` o de un
  tipo anónimo intermedio, escribir la proyección a mano con un comentario del porqué, o partir la consulta en dos (ids y
  después `Where(ids.Contains).Select(expresión)`). Toda consulta nueva o cambiada corre contra la base real antes de
  darla por buena.
- **Cómo verificarlo:** las pruebas de integración de esa consulta, no solo la compilación.
- Origen: Gestión para casas de repuestos, bloque 44 (2026-12-22).
- Temas: dotnet, datos

### L-216 · `[AsParameters]` ignora en silencio lo que está fuera del constructor

- **Error:** los filtros de una consulta eran un record con cuatro parámetros en el constructor y `Pagina` como propiedad
  `init` aparte. ASP.NET Core usa el constructor con parámetros y no enlaza el resto: `?pagina=2` devolvía siempre la
  primera página, sin error ni advertencia.
- **Regla:** en un tipo con `[AsParameters]`, o todo va en el constructor, o todo son propiedades `init` sin constructor
  con parámetros. Nunca mezclado.
- **Cómo verificarlo:** por cada parámetro de la consulta, una prueba **por HTTP** que cambie el resultado o que mande un
  valor inválido y espere 400. Una prueba que llama directo al caso de uso no pasa por el enlace.
- Origen: Gestión para casas de repuestos, bloque 47 (2026-12-22).
- Temas: dotnet

### L-217 · Una regla que se activa al llegar a un extremo se prueba en el camino, no solo en el extremo

- **Error:** «si el pronóstico es cero, no se pide» se probó con 40 semanas sin ventas, donde el pronóstico es cero. Los
  modelos de suavizado bajan de forma geométrica y casi nunca llegan: entre la semana 8 y la 24 el pronóstico era 0,002 y
  se seguía sugiriendo comprar un artículo que ya no se vendía. La regla cumplía la decisión al pie de la letra.
- **Regla:** si una condición compara con cero (o con otro extremo) un valor que se acerca de a poco, la prueba recorre el
  camino: varios puntos entre «todavía no» y «ya sí», con el resultado que espera el negocio en cada uno. Si en el medio da
  algo absurdo, falta una regla en unidades del negocio (tiempo sin ventas), no un umbral numérico más grande.
- **Cómo verificarlo:** una prueba con parámetros que cubre antes, justo en el corte y varios puntos posteriores; quitar la
  regla hace fallar los puntos intermedios, no solo el último.
- Origen: Gestión para casas de repuestos, revisión de Predicción (bloque 48), 2026-12-22.
- Temas: pruebas

### L-218 · `JsonStringEnumConverter` acepta varios nombres separados por coma y los combina

- **Error:** la API leía los enumerados con `JsonStringEnumConverter(allowIntegerValues: false)`. Igual aceptaba
  `"Garantia,Fallada"`: combinaba los números de los dos y guardaba un tercer valor que nadie eligió, o uno sin definir que
  recién frenaba el `CHECK` de la base. Ninguna prueba lo miraba, porque probaban un nombre inexistente y un número.
- **Regla:** en .NET, un enumerado sin `[Flags]` se lee de la entrada comparando el texto con la lista de nombres, no con
  `Enum.Parse`, `Enum.TryParse` ni el convertidor de fábrica: los tres combinan. Un convertidor propio, registrado una sola vez,
  que también sirva para claves de objeto (`ReadAsPropertyName`).
- **Cómo verificarlo:** una prueba HTTP que manda dos nombres válidos separados por coma y espera 400.
- Origen: Gestión para casas de repuestos, revisión de Devoluciones (bloque 51), 2026-12-22.
- Temas: dotnet, seguridad

### L-219 · Dos GUID v7 creados seguidos no conservan el orden de creación

- **Error:** un evento ordenaba sus renglones por `Id` (`Guid.CreateVersion7`) y la prueba esperaba el orden de carga. Los dos
  renglones nacían en el mismo milisegundo, donde el resto del GUID es al azar: la prueba pasaba o fallaba según la corrida.
- **Regla:** un GUID v7 ordena entre milisegundos, no dentro del mismo. Si el orden de carga importa, se guarda en una columna de
  posición; si no importa, la prueba compara sin orden.
- **Cómo verificarlo:** buscar `OrderBy(x => x.Id)` sobre elementos creados en un mismo bucle, y las pruebas que comparan esa
  lista contra una secuencia fija.
- Origen: Gestión para casas de repuestos, revisión de Devoluciones (bloque 51), 2026-12-22.
- Temas: dotnet, pruebas

### L-220 · Un «nunca» se prueba en el valor de al lado, afirmando el motivo y por la salida que ve el usuario

- **Error:** una prueba afirmaba que lo inmovilizado nunca salía en rojo, con 25 semanas sin venta. Con 24 salía casi siempre, y
  dos de sus tres casos pasaban por otro motivo que el que decía el comentario. Además, la regla «un repuesto lento espera 78
  semanas» tenía su prueba en verde en la función que la calcula, pero un paso anterior ya daba cero a las 25 y no se cumplía.
- **Regla:** si una propiedad vale «siempre» o «nunca», la prueba recorre un rango que incluye el valor anterior y el siguiente al
  límite, y afirma también el motivo (un campo que lo diga, no solo un nulo). Una regla de producto se prueba además por el
  resultado final, no solo en la función que la calcula.
- **Cómo verificarlo:** correr el límite en uno para cada lado: si la propiedad se rompe, o era falsa o le falta una regla.
  Buscar aserciones de nulo sobre un campo que puede ser nulo por más de una causa.
- Origen: Gestión para casas de repuestos, revisión del semáforo de Predicción (bloque 52), 2026-12-22.
- Temas: pruebas
