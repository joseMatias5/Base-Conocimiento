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

### L-L5 · Recorrer una lista vacía «sale bien» sin hacer nada, y si la lista viene del sistema nadie lo prueba
- **Error:** `escuchar_en(&ips)` abre un servidor por cada dirección y devuelve `Ok`. Con la lista vacía devuelve `Ok`
  sin escuchar en ninguna parte. Lo único que evitaba que la app diera la escucha por hecha cuando arranca antes que
  Tailscale era una guarda `!ips.is_empty()`, y ninguna prueba la sostenía: las direcciones salían directo de las
  interfaces del sistema y en las pruebas no hay Tailscale. Lo mostró `cargo mutants` (guarda en `true` o en `false`:
  ninguna prueba falló). La prueba real tampoco lo vio, porque Tailscale ya estaba conectado.
- **Regla:** una operación que recorre una colección y responde «listo» tiene que decidir qué hace con la colección
  vacía: un error explícito o una guarda con su prueba. Si la colección viene del sistema (interfaces de red,
  archivos, dispositivos), la fuente se recibe como parámetro (una función) para que la prueba pase la lista vacía y
  después la llena. Con un reintento largo, tiempo pausado (`tokio::test(start_paused = true)`).
- **Cómo verificarlo:** buscar los `for x in lista { … } Ok(…)` cuyo llamador da el `Ok` por éxito; romper la guarda
  a mano o con `cargo mutants` y ver que alguna prueba falle.
- Relacionada: L-059, L-147.
- Origen: Puente, cierre de la Fase 4 (mutación de `nodo.rs`, `escuchar_en_tailscale`), 2026-12-17.
- Temas: pruebas, diseno

### Se repitió L-059
- **Se repitió (Puente, cierre de la Fase 4, 2026-12-17):** la mutación de la fase dejó 29 mutantes vivos en 380.
  23 eran huecos reales: bordes de plazo (`<` → `<=` en un compromiso vencido), el borde del tope de una respuesta
  (`>` → `>=`), topes fijados solo por su constante (L-147), un límite por omisión y los `Display` de cuatro errores.
  Uno de esos `Display` mostraba el nombre interno de la variante (`{e:?}`) en vez del mensaje. Todos tienen ahora su
  prueba y se repitió la mutación sobre ellos.
