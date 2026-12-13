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

### L-W9 · Integrar lecciones sin `--proyecto` deja en el proyecto la cita con el número provisorio

- **Error:** se corrió `integrar-lecciones.py --push` sin `--proyecto`; la lección pasó a L-184 en la base, pero
  `docs/lecciones-aprendidas.md` de Puente seguía citando el número provisorio, que ya no existe. Hubo que
  corregirlo a mano después de subir, porque la integración ya estaba firme y el script no tenía nada que integrar.
- **Regla:** antes de integrar, leer el «Origen» de cada pendiente, buscar `L-W<n>` en ese proyecto y pasar un
  `--proyecto RUTA` por cada uno que lo cite.
- **Cómo verificarlo:** después de integrar, buscar el número provisorio viejo en los proyectos del «Origen»: no debe
  aparecer en ningún lado.
- Origen: base de conocimiento, integración de L-184 citada por Puente, Windows, 2026-12-11.
- Temas: proceso

### L-W10 · En SQLite una clave primaria repetida da 1555, no el 2067 de un índice único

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

### L-W11 · Con un reloj fijo, «el último movimiento» por fecha es cualquiera de los que empatan

- **Error:** una prueba tomaba el último movimiento de stock ordenando por momento y después por tipo, para comprobar el
  de la venta. Con el reloj de prueba fijo, la recepción y la venta tenían el mismo momento, y el desempate por el
  nombre del enumerado devolvió la recepción. La prueba falló por cómo elegía la fila, no por el código.
- **Regla:** con un reloj fijo, elegir la fila por lo que la identifica (tipo, documento de origen), no por orden
  temporal. Si el orden importa de verdad, que el reloj de prueba avance entre operaciones, y probarlo con ese reloj.
- **Cómo verificarlo:** buscar en las pruebas `OrderBy(…Momento…).Last()` o `First()` sobre datos creados con un reloj
  fijo.
- Origen: Gestión para casas de repuestos, bloque 13 (Ventas), `VentasTests`, Windows, 2026-12-11.
- Temas: pruebas

### L-W12 · Un proyecto de pruebas que no está en la solución no corre, y el total sigue en verde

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

### Se repitió L-176

- **Se repitió (Gestión para casas de repuestos, bloque 14, 2026-12-12):** `CASE WHEN tipo = 'Pago' THEN medio IN
  (...)` con `medio` anulable dejaba guardar un pago sin medio: `NULL IN (...)` da `NULL` y el `CHECK` no rechaza.
  Pasó dos bloques después de escribir la lección, porque la forma era distinta (un `IN` dentro de un `CASE`, no una
  comparación `>`). Lo detectó la prueba de esquema con SQL crudo que insertaba el pago con `medio = NULL`. Se agregó
  `medio IS NOT NULL AND` y se regeneró la migración. Al aplicar la regla, buscar también `IN (...)`, `LIKE` y
  `BETWEEN` sobre columnas anulables, no solo `>` o `=`.

### L-W13 · Una regla de ArchUnitNET que lee `Target.Namespace` se cae con los parámetros genéricos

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

### Se repitió L-175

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

### L-W14 · Windows PowerShell 5.1: el cuerpo de una petición no sale en UTF-8 y la salida de un programa se suma a lo que devuelve la función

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

### L-W15 · Un PR apilado que se une después de su base termina en una rama cerrada, no en `development`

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
