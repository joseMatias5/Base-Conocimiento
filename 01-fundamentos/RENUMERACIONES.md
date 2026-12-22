# Renumeraciones de lecciones

Cada fila: un número provisorio (`L-W<n>` de Windows, `L-L<n>` de Linux) y el definitivo que recibió al integrarse.
La escribe solo `herramientas/integrar-lecciones.py`; sirve para corregir citas viejas en los proyectos
(`--proyecto RUTA`). Los provisorios no se reutilizan.

| Fecha | Equipo | Provisorio | Definitivo | Título |
|---|---|---|---|---|
| 2026-12-11 | Windows | L-W1 | L-173 | Filtrar por «todavía sin hash» cuando el `DbContext` ya aplica el hash al guardar: el filtro no encuentra a nadie |
| 2026-12-11 | Windows | L-W2 | L-174 | La rotura no compiló y `dotnet test --no-build` corrió el binario anterior: un verde falso |
| 2026-12-11 | Windows | L-W3 | L-175 | Editar un documento con `Path.write_text` en Windows lo pasó entero a CRLF |
| 2026-12-11 | Windows | L-W4 | L-176 | Un `CHECK (columna > 0)` sobre una columna que admite `NULL` deja pasar el `NULL` |
| 2026-12-11 | Windows | L-W5 | L-177 | Una sección nueva insertada a mitad de otra deja huérfanas las líneas que seguían |
| 2026-12-11 | Windows | L-W6 | L-178 | Una simulación con un método que modifica el objeto, y después se lee el objeto como si fuera el original |
| 2026-12-11 | Windows | L-W7 | L-179 | Un archivo de prueba armado con Office lleva el nombre de quien lo creó |
| 2026-12-11 | Linux | L-L1 | L-180 | Cerrar un servidor no corta las conexiones que ya tenía abiertas |
| 2026-12-11 | Linux | L-L2 | L-181 | El núcleo falso de las e2e tiene que emitir los eventos que el real emite como efecto de un comando |
| 2026-12-11 | Linux | L-L3 | L-182 | `title` no es el nombre accesible de un botón que tiene texto |
| 2026-12-11 | Linux | L-L4 | L-183 | Conectarse a un puerto cerrado falla al momento en Linux y tarda ~2 s en Windows |
| 2026-12-11 | Windows | L-W8 | L-184 | Una función síncrona que lanza tareas con `tokio::spawn` se cae si la llama un comando de Tauri que no es `async` |
| 2026-12-13 | Windows | L-W9 | L-185 | Integrar lecciones sin `--proyecto` deja en el proyecto la cita con el número provisorio |
| 2026-12-13 | Windows | L-W10 | L-186 | En SQLite una clave primaria repetida da 1555, no el 2067 de un índice único |
| 2026-12-13 | Windows | L-W11 | L-187 | Con un reloj fijo, «el último movimiento» por fecha es cualquiera de los que empatan |
| 2026-12-13 | Windows | L-W12 | L-188 | Un proyecto de pruebas que no está en la solución no corre, y el total sigue en verde |
| 2026-12-13 | Windows | L-W13 | L-189 | Una regla de ArchUnitNET que lee `Target.Namespace` se cae con los parámetros genéricos |
| 2026-12-13 | Windows | L-W14 | L-190 | Windows PowerShell 5.1: el cuerpo de una petición no sale en UTF-8 y la salida de un programa se suma a lo que devuelve la función |
| 2026-12-13 | Windows | L-W15 | L-191 | Un PR apilado que se une después de su base termina en una rama cerrada, no en `development` |
| 2026-12-13 | Windows | L-W16 | L-192 | Una rotura a propósito que no compila no prueba que las pruebas la detecten |
| 2026-12-14 | Windows | L-W17 | L-193 | Git Bash reescribe los argumentos que parecen rutas al llamar a un programa de Windows |
| 2026-12-15 | Windows | L-W18 | L-194 | Una colección leída sin `ORDER BY` no tiene orden: la prueba no puede suponer el de inserción |
| 2026-12-15 | Windows | L-W19 | L-195 | En SQLite, EF reconstruye la tabla desde el `.Designer.cs`: el SQL de `Up()` no es lo que queda |
| 2026-12-15 | Windows | L-W20 | L-196 | Un multipart cortado en ASP.NET Core lanza `IOException`, no `InvalidDataException` |
| 2026-12-15 | Windows | L-W21 | L-197 | EF Core no borra un hijo quitado de la colección si la relación no es en cascada |
| 2026-12-15 | Windows | L-W22 | L-198 | Antes de normalizar un archivo generado, mirar la convención de los que ya están en el repo |
| 2026-12-15 | Windows | L-W23 | L-199 | En xUnit, una tupla que contiene una colección se compara por referencia |
| 2026-12-18 | Windows | L-W24 | L-200 | Una rotura «no detectada» puede ser equivalente en los datos de prueba: comprobarlo antes de agregar pruebas |
| 2026-12-18 | Windows | L-W25 | L-201 | Las pruebas de arquitectura van en el ciclo corto, no solo en la suite completa |
| 2026-12-18 | Windows | L-W26 | L-202 | Una rotura cuenta como detectada solo si corrieron pruebas y una falló, no por el código de salida |
| 2026-12-20 | Windows | L-W27 | L-203 | Con dos sesiones en paralelo, el número de una decisión se mira también en lo que la otra no confirmó |
| 2026-12-20 | Windows | L-W28 | L-204 | Una rotura a propósito se deshace con los bytes guardados, no con `git checkout` |
| 2026-12-20 | Windows | L-W29 | L-205 | Una rotura a propósito tiene que compilar, y la que se escapa puede tener una segunda capa |
| 2026-12-22 | Windows | L-W30 | L-206 | Un script de bash se edita solo cuando no está corriendo, y un `cat >` sin entrada se queda esperando |
| 2026-12-22 | Windows | L-W31 | L-207 | El candado, la rotura y la restauración van en un solo comando; si el que espera el candado pasa a segundo plano, no se sigue |
| 2026-12-22 | Windows | L-W32 | L-208 | Al subir la versión de un evento, una prueba lee un JSON literal de la versión anterior |
| 2026-12-22 | Windows | L-W33 | L-209 | Reiniciar la clave de otro es entrar en su nombre: nunca sobre un par ni sobre un rol superior |
| 2026-12-22 | Windows | L-W34 | L-210 | El valor por defecto de un enum en un pedido es el primero: nunca el más privilegiado |
| 2026-12-22 | Windows | L-W35 | L-211 | Un estado restringido de la sesión se aplica en la política por defecto, no en cada permiso |
| 2026-12-22 | Windows | L-W36 | L-212 | Una promo con fecha se contrasta con el plazo de entrega antes de escribir el mensaje |
| 2026-12-22 | Windows | L-W37 | L-213 | Una tolerancia de coma flotante se prueba inyectando el valor ruidoso, no esperando que el caso lo produzca |
| 2026-12-22 | Windows | L-W38 | L-214 | Un tope que depende del formato se decide por el contenido, no por la extensión |
| 2026-12-22 | Windows | L-W39 | L-215 | Una expresión de proyección compartida no siempre se traduce dentro de un Join de EF |
| 2026-12-22 | Windows | L-W40 | L-216 | `[AsParameters]` ignora en silencio lo que está fuera del constructor |
| 2026-12-22 | Windows | L-W41 | L-217 | Una regla que se activa al llegar a un extremo se prueba en el camino, no solo en el extremo |
| 2026-12-22 | Windows | L-W42 | L-218 | `JsonStringEnumConverter` acepta varios nombres separados por coma y los combina |
| 2026-12-22 | Windows | L-W43 | L-219 | Dos GUID v7 creados seguidos no conservan el orden de creación |
| 2026-12-22 | Windows | L-W44 | L-220 | Un «nunca» se prueba en el valor de al lado, afirmando el motivo y por la salida que ve el usuario |
