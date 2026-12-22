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

### L-W30 · Un script de bash se edita solo cuando no está corriendo, y un `cat >` sin entrada se queda esperando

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

### Se repitió L-193

- **Se repitió (Gestión para casas de repuestos, rutas de la importación de artículos, 2026-12-21):** el script de
  roturas pasaba `"/api/importaciones-de-articulos"` como argumento a `python -c` y llegó como
  `C:/Program Files/Git/api/...`. Dos roturas no se aplicaron (el `assert` de reemplazo único lo mostró). Se agregó
  `export MSYS_NO_PATHCONV=1` al principio del script.

### L-W31 · El candado, la rotura y la restauración van en un solo comando; si el que espera el candado pasa a segundo plano, no se sigue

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
- Relacionada con L-W30 (scripts en segundo plano) y L-060 (probar la rotura).
- Origen: Gestión para casas de repuestos, equivalencias y compatibilidad (2026-12-21).
- Temas: windows, pruebas, proceso

### Se repitió L-175

- **Se repitió (Gestión para casas de repuestos, equivalencias y compatibilidad, 2026-12-21):** `dotnet ef migrations
  add` escribió la migración, su Designer y el snapshot en CRLF. La revisión con un bucle de `grep -c $'\r'` dentro de
  `$(…)` dio números que no eran los CR y no lo mostró; `git ls-files --eol` (columna `w/crlf`) sí. Se pasaron a LF
  los tres archivos, conservando el BOM (L-198).

### Se repitió L-176

- **Se repitió (Gestión para casas de repuestos, restricciones de equivalencias, 2026-12-21):** el `CHECK`
  `(motor IS NULL AND motor_normalizado IS NULL) OR (motor IS NOT NULL AND length(motor_normalizado) BETWEEN 1 AND 60)`
  aceptaba un motor con el normalizado en NULL (`length(NULL)` da NULL y el `OR` también). Lo detectó la prueba de
  esquema que inserta ese caso; se agregó el `IS NOT NULL` explícito.

### L-W32 · Al subir la versión de un evento, una prueba lee un JSON literal de la versión anterior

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

### L-W33 · Reiniciar la clave de otro es entrar en su nombre: nunca sobre un par ni sobre un rol superior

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

### Se repitió L-054

- **2026-12-21:** ediciones con un script de Python (`read_text(encoding="utf-8-sig")` y `write_text`) agregaron BOM y
  CRLF a archivos C# y Markdown que no los tenían. Lo marcó `dotnet format` (`CHARSET`, `ENDOFLINE`). Si se edita con
  un script, leer y escribir bytes y conservar el BOM y el fin de línea del original; comparar contra `HEAD` antes de
  confirmar.

### Se repitió L-205

- **2026-12-21:** una rotura que reemplazaba la única línea que usaba el reloj por `_ = sesion;` dejó un parámetro del
  constructor primario sin usar y no compiló. Reescrita para cambiar la condición (`if (reloj.Ahora() ==
  DateTimeOffset.MinValue)`), fue detectada.
- **2026-12-21, otra vez, con la segunda capa puesta por uno mismo:** la rotura `if (!await SigueComoSeVio(...) && false)`
  escapó porque la llamada se seguía ejecutando, y por dentro usaba `ObtenerParaModificar`, que fija la versión original
  de EF: con otra versión, el guardado fallaba solo y daba el mismo error. La comprobación «de solo lectura» tenía un
  efecto. Se cambió a una lectura pura y la rotura a `if (false && ...)`, que no ejecuta la llamada. Regla: para anular
  una condición, ponerla en corto (`false &&`) para que no corra; si con eso cambia el resultado, la condición tenía
  efectos que hay que quitar.

### L-W34 · El valor por defecto de un enum en un pedido es el primero: nunca el más privilegiado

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
  corrección se había hecho en un solo pedido sin buscar los demás. Regla agregada: al corregir un caso de L-W34, buscar
  todos los pedidos con enums o enteros no anulables del proyecto (`grep -E "record Pedido\w*\(.*\b(Rol|int) "`), no
  solo el que reportó la revisión.
- Origen: Gestión para casas de repuestos, revisión con agentes de los bloques 34 a 39 (2026-12-21).
- Temas: seguridad, dotnet

### L-W35 · Un estado restringido de la sesión se aplica en la política por defecto, no en cada permiso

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
- Relacionada con L-025 (matriz de permisos) y L-W33 (reiniciar la clave de otro).
- Origen: Gestión para casas de repuestos, revisión con agentes de los bloques 34 a 39 (2026-12-21).
- Temas: seguridad, dotnet

### L-W36 · Una promo con fecha se contrasta con el plazo de entrega antes de escribir el mensaje

- **Error:** la primera versión de una campaña de Navidad (21 de diciembre) prometía el servicio funcionando «el 24 a la
  noche». La propuesta comercial vigente decía 15 días hábiles de puesta en marcha: nadie que comprara lo iba a tener.
- **Regla:** antes de redactar una promo se piden o buscan la lista de precios y las condiciones vigentes (plazo, límites
  por plan, costos aparte). El mensaje usa la fecha como motivo para comprar, no como fecha de uso, si el plazo no llega.
- **Cómo verificarlo:** fecha de publicación + plazo de entrega ≤ fecha que promete la pieza; cada beneficio figura en
  las condiciones del plan más barato que se anuncia.
- Origen: Videos-Reels, campaña Navidad 2026 (2026-12-21).
- Temas: proceso

### Se repitió L-201

- **Se repitió (Gestión para casas de repuestos, reposición de Predicción, 2026-12-21):** el ciclo corto corrió solo
  las pruebas del módulo (306 verdes) y el remuestreo del stock de seguridad quedó con cuatro parámetros públicos. Lo
  vio la suite completa (R4). Se pasó a `(serie, pronóstico, parámetros)`. Tercera vez: el ciclo corto encadena los dos
  proyectos (`dotnet test <módulo> && dotnet test <arquitectura>`; con los dos en un solo `dotnet test` no corre
  ninguna prueba y da «total: 0»), no confiar en acordarse.

### L-W37 · Una tolerancia de coma flotante se prueba inyectando el valor ruidoso, no esperando que el caso lo produzca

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

### Se repitió L-187

- **Se repitió (Gestión para casas de repuestos, ABC por margen, bloque 45, 2026-12-22), con ids en lugar de reloj:**
  una prueba del corte del 80 % usaba dos márgenes iguales con `Guid.NewGuid()`, y el clasificador desempata por id.
  Pasó en la primera corrida y falló en la segunda, sin cambio de código. **Regla extendida:** si el código desempata
  por un id, una prueba con datos empatados fija los ids (`00000000-…-0001`) o usa valores distintos; nunca deja el
  empate a ids al azar. Para verificarlo: correr la prueba nueva varias veces seguidas antes de confirmarla.

### L-W38 · Un tope que depende del formato se decide por el contenido, no por la extensión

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

### L-W39 · Una expresión de proyección compartida no siempre se traduce dentro de un Join de EF

- **Error:** para no repetir la proyección del resumen de artículo, se usó `Articulos.Select(AResumen)` como lado
  interno de un `Join`. Compiló, pero EF no lo tradujo: `InvalidOperationException` en tres pruebas de integración.
- **Regla:** una `Expression<Func<…>>` compartida se usa en un `Select` final; dentro de un `Join`, `GroupJoin` o de un
  tipo anónimo intermedio, escribir la proyección a mano con un comentario del porqué, o partir la consulta en dos (ids y
  después `Where(ids.Contains).Select(expresión)`). Toda consulta nueva o cambiada corre contra la base real antes de
  darla por buena.
- **Cómo verificarlo:** las pruebas de integración de esa consulta, no solo la compilación.
- Origen: Gestión para casas de repuestos, bloque 44 (2026-12-22).
- Temas: dotnet, datos

### L-W40 · `[AsParameters]` ignora en silencio lo que está fuera del constructor

- **Error:** los filtros de una consulta eran un record con cuatro parámetros en el constructor y `Pagina` como propiedad
  `init` aparte. ASP.NET Core usa el constructor con parámetros y no enlaza el resto: `?pagina=2` devolvía siempre la
  primera página, sin error ni advertencia.
- **Regla:** en un tipo con `[AsParameters]`, o todo va en el constructor, o todo son propiedades `init` sin constructor
  con parámetros. Nunca mezclado.
- **Cómo verificarlo:** por cada parámetro de la consulta, una prueba **por HTTP** que cambie el resultado o que mande un
  valor inválido y espere 400. Una prueba que llama directo al caso de uso no pasa por el enlace.
- Origen: Gestión para casas de repuestos, bloque 47 (2026-12-22).
- Temas: dotnet

### Se repitió L-174

- **Se repitió (Gestión para casas de repuestos, Auditoría, bloque 47, 2026-12-22):** un guion de roturas mostraba los
  errores de compilación pero seguía con `dotnet test --no-build`. Dos roturas dejaron una directiva y un parámetro sin
  usar, no compilaron, y las dos tandas dieron verde con los binarios viejos. **Regla extendida:** el guion corta si
  `dotnet build` sale con error, y compila las roturas con `-p:TreatWarningsAsErrors=false`. Un verde en una tanda de
  roturas se investiga siempre antes de creerle.

### L-W41 · Una regla que se activa al llegar a un extremo se prueba en el camino, no solo en el extremo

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

### Se repitió L-115

- **Se repitió (Gestión para casas de repuestos, Devoluciones, bloque 49, 2026-12-22):** la migración generada por EF daba 0
  a las columnas nuevas de una configuración que ya existía: plazo de 0 días y tope de $0 en vez de 7 y $30.000. Se vio al
  leer la migración, antes de confirmarla. **Regla extendida:** en EF, los valores por defecto del dominio no llegan a la
  migración: se escriben a mano en el `AddColumn` y una prueba migra desde la versión anterior con una fila cargada.

### L-W42 · `JsonStringEnumConverter` acepta varios nombres separados por coma y los combina

- **Error:** la API leía los enumerados con `JsonStringEnumConverter(allowIntegerValues: false)`. Igual aceptaba
  `"Garantia,Fallada"`: combinaba los números de los dos y guardaba un tercer valor que nadie eligió, o uno sin definir que
  recién frenaba el `CHECK` de la base. Ninguna prueba lo miraba, porque probaban un nombre inexistente y un número.
- **Regla:** en .NET, un enumerado sin `[Flags]` se lee de la entrada comparando el texto con la lista de nombres, no con
  `Enum.Parse`, `Enum.TryParse` ni el convertidor de fábrica: los tres combinan. Un convertidor propio, registrado una sola vez,
  que también sirva para claves de objeto (`ReadAsPropertyName`).
- **Cómo verificarlo:** una prueba HTTP que manda dos nombres válidos separados por coma y espera 400.
- Origen: Gestión para casas de repuestos, revisión de Devoluciones (bloque 51), 2026-12-22.
- Temas: dotnet, seguridad

### L-W43 · Dos GUID v7 creados seguidos no conservan el orden de creación

- **Error:** un evento ordenaba sus renglones por `Id` (`Guid.CreateVersion7`) y la prueba esperaba el orden de carga. Los dos
  renglones nacían en el mismo milisegundo, donde el resto del GUID es al azar: la prueba pasaba o fallaba según la corrida.
- **Regla:** un GUID v7 ordena entre milisegundos, no dentro del mismo. Si el orden de carga importa, se guarda en una columna de
  posición; si no importa, la prueba compara sin orden.
- **Cómo verificarlo:** buscar `OrderBy(x => x.Id)` sobre elementos creados en un mismo bucle, y las pruebas que comparan esa
  lista contra una secuencia fija.
- Origen: Gestión para casas de repuestos, revisión de Devoluciones (bloque 51), 2026-12-22.
- Temas: dotnet, pruebas

### L-W44 · Un «nunca» se prueba en el valor de al lado, afirmando el motivo y por la salida que ve el usuario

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
