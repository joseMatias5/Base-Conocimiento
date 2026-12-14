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

### Se repitió L-175

- **Se repitió (Gestión para casas de repuestos, bloque 17, Caja, 2026-12-13):** `dotnet ef migrations add` escribió la
  migración nueva y el snapshot en CRLF, en un repositorio con `eol=lf`. Al corregirlo, el barrido «todo lo que
  `git ls-files --eol` marque `w/crlf` → LF» pasó también a LF `tests/Planillas/lista-norte.csv`, una planilla de
  prueba guardada byte a byte en CRLF a propósito (`tests/Planillas/** binary`). Se restauró con `git checkout`. Al
  aplicar la regla: el barrido toma solo los archivos con atributo de texto (`attr/text`), nunca los `-text` o
  `binary`, y se mira la lista antes de convertir.

### L-W16 · Una rotura a propósito que no compila no prueba que las pruebas la detecten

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
