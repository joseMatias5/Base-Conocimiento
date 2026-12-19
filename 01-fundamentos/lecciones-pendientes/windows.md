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

### L-W24 · Una rotura «no detectada» puede ser equivalente en los datos de prueba: comprobarlo antes de agregar pruebas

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

### L-W25 · Las pruebas de arquitectura van en el ciclo corto, no solo en la suite completa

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

### L-W26 · Una rotura cuenta como detectada solo si corrieron pruebas y una falló, no por el código de salida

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
- Relacionada con L-W24 y L-192 (la rotura tiene que compilar).
- Origen: Gestión para casas de repuestos, bloque 30 (contrato de nombres de Identidad, D-49), 2026-12-18.
- Temas: pruebas, dotnet
