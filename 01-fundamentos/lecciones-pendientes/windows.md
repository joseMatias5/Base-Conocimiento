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

### Se repitió L-201
- **Se repitió (Gestión para casas de repuestos, bloque 32, 2026-12-19):** en los eventos de Catálogo y Precios se
  sumó `CambiosDe…` al constructor de seis casos de uso sin contar sus dependencias, y la primera corrida fue la suite
  completa: falló R5 (cuatro casos de uso con 5) junto con 13 pruebas del Outbox que fijaban la lista entera. La
  búsqueda de `Outbox.Eventos(` sin filtro se hizo, pero no se corrigió en el mismo paso. Causa de fondo: al empezar
  la sesión no se leyeron las lecciones del tema (CLAUDE.md §1 del proyecto), y el bloque anterior del mismo tipo ya
  lo había dejado escrito. **Regla reforzada:** antes de repetir un tipo de bloque que ya se hizo (otro módulo con los
  mismos eventos, otra pantalla igual), leer la entrada de ese bloque en el historial y las lecciones que cita; y el
  ciclo corto es «pruebas del módulo + arquitectura», nunca directo a la suite completa.

### Se repitió L-175
- **Se repitió (Gestión para casas de repuestos, bloque 32, 2026-12-19):** para renombrar unas constantes en un archivo
  de pruebas se escribió un script de Python con `read_text`/`write_text` (en vez de la herramienta de edición, como
  pide L-054): el archivo quedó entero en CRLF en un repositorio con `eol=lf`. Compiló y las pruebas pasaron; lo
  detectó `dotnet format --verify-no-changes` (errores `ENDOFLINE`) antes de confirmar. El script de roturas a
  propósito, escrito antes, tenía el mismo defecto al restaurar los archivos y se corrigió a bytes antes de correrlo.
  **Regla reforzada:** para cambios en un solo archivo, la herramienta de edición siempre; un script de edición solo
  para muchos archivos, y entonces con `read_bytes`/`write_bytes` desde la primera línea (nunca `read_text`/`write_text`).
  En .NET, `dotnet format --verify-no-changes` antes de cada commit lo detecta aunque Git normalice el diff.

### L-W27 · Con dos sesiones en paralelo, el número de una decisión se mira también en lo que la otra no confirmó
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

### L-W28 · Una rotura a propósito se deshace con los bytes guardados, no con `git checkout`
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

### L-W29 · Una rotura a propósito tiene que compilar, y la que se escapa puede tener una segunda capa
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
- Relacionada con L-202 y L-W28.
- Origen: Gestión para casas de repuestos, bloque de la importación de stock y saldos (D-57), 2026-12-19.
- Temas: pruebas

### Se repitió L-201
- **Se repitió (Gestión para casas de repuestos, bloque 35, 2026-12-20):** la importación de stock y saldos agregó
  tablas a Inventario y Cuentas Corrientes, y las dos pruebas de esquema que fijan la lista exacta de tablas de cada
  módulo (`EsquemaDelInventarioTests`, `EsquemaDeCuentasTests`) fallaron recién en la suite completa. **Regla
  reforzada:** al agregar una tabla, buscar antes de la suite las pruebas que listan las tablas del prefijo del módulo
  (`grep -rn "LIKE 'inv_%'"`) e incluirlas en las pruebas filtradas.
