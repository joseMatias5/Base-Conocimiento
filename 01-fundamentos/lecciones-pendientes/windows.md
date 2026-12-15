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

### L-W18 · Una colección leída sin `ORDER BY` no tiene orden: la prueba no puede suponer el de inserción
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

### L-W19 · En SQLite, EF reconstruye la tabla desde el `.Designer.cs`: el SQL de `Up()` no es lo que queda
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

### L-W20 · Un multipart cortado en ASP.NET Core lanza `IOException`, no `InvalidDataException`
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

### L-W21 · EF Core no borra un hijo quitado de la colección si la relación no es en cascada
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

### L-W22 · Antes de normalizar un archivo generado, mirar la convención de los que ya están en el repo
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

### L-W23 · En xUnit, una tupla que contiene una colección se compara por referencia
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
