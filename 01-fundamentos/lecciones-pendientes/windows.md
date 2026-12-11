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


### L-W1 · Filtrar por «todavía sin hash» cuando el `DbContext` ya aplica el hash al guardar: el filtro no encuentra a nadie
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

### L-W2 · La rotura no compiló y `dotnet test --no-build` corrió el binario anterior: un verde falso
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

### L-W3 · Editar un documento con `Path.write_text` en Windows lo pasó entero a CRLF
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

### L-W4 · Un `CHECK (columna > 0)` sobre una columna que admite `NULL` deja pasar el `NULL`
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

### L-W5 · Una sección nueva insertada a mitad de otra deja huérfanas las líneas que seguían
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

### L-W6 · Una simulación con un método que modifica el objeto, y después se lee el objeto como si fuera el original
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

### L-W7 · Un archivo de prueba armado con Office lleva el nombre de quien lo creó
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
