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
