# Lecciones pendientes de integrar — Linux

**Solo escribe aquí la PC con Linux** (la otra tiene su propio archivo): así las dos PC nunca editan las mismas
líneas. Al subir, `python3 -I herramientas/integrar-lecciones.py --push` les da número definitivo, las pasa a
`LECCIONES-APRENDIDAS.md` y deja este archivo vacío otra vez.

- **Lección nueva:** `### L-L<n> · título`, con `<n>` el que da `python3 -I herramientas/verificar-lecciones.py`.
  Cuerpo como en LECCIONES (**Error** → **Regla** → **Cómo verificarlo** → Relacionada → Origen) más una línea
  `- Temas: clave, clave` (claves: ci, concurrencia, datos, diseno, dinero, dotnet, frontend, postgresql, pruebas,
  proceso, seguridad, sqlite; entornos: windows, linux, arduino). El proyecto puede citarla ya como `L-L<n>`:
  `integrar-lecciones.py --proyecto RUTA` corrige la cita.
- **Lección que se repitió:** `### Se repitió L-nnn` y debajo la viñeta `- **Se repitió (origen, fecha):** …`.

Debajo de esta línea, los bloques pendientes.

### L-L1 · Cerrar un servidor no corta las conexiones que ya tenía abiertas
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

### L-L2 · El núcleo falso de las e2e tiene que emitir los eventos que el real emite como efecto de un comando
- **Error:** la pantalla volvía a pedir el estado cuando el núcleo avisaba un cambio (evento), como hace la app real
  después de confirmar u olvidar. El núcleo falso respondía el comando pero no emitía el evento: el encabezado quedaba
  con el estado viejo y las e2e fallaban por una diferencia entre el falso y el real, no por la pantalla.
- **Regla:** cuando un comando del núcleo real tiene un efecto que la UI escucha (eventos, avisos), el falso lo imita
  **después** de responder (asíncrono, como llega en la app), en un solo lugar que envuelve esos comandos.
- **Cómo verificarlo:** romper a propósito la escucha del evento en la pantalla: alguna e2e tiene que fallar.
- Relacionada: L-156 (núcleo falso inyectado).
- Temas: frontend, pruebas
- Origen: Puente, Fase 4c (2026-12-11), `ui/e2e/nucleo-falso.ts` (`yAvisar`).

### L-L3 · `title` no es el nombre accesible de un botón que tiene texto
- **Error:** un botón de estado mostraba solo «Conectado» y llevaba `title="Conexión con la otra PC"`. El nombre
  accesible es el texto («Conectado»), así que un lector de pantalla no decía qué era, y la prueba que lo buscaba por
  su rol y nombre no lo encontraba.
- **Regla:** si el texto visible no alcanza para saber qué hace el control, poner `aria-label` con qué es **y** su
  estado («Conexión con la otra PC: Conectado»), no `title`.
- **Cómo verificarlo:** buscar el control en la e2e con `getByRole('button', { name: ... })` por lo que hace.
- Temas: frontend, diseno
- Origen: Puente, Fase 4c (2026-12-11), botón de estado del encabezado.

### Se repitió L-054
- **Se repitió (Puente, 2026-12-11):** imports y una línea de módulo editados con `python3`/`sed`, y pruebas
  agregadas al final de un archivo con heredoc. Sin daño (compiló y se revisó el diff); la regla sigue siendo Edit.

