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

### L-L4 · Conectarse a un puerto cerrado falla al momento en Linux y tarda ~2 s en Windows
- **Error:** una prueba apagaba el servidor, esperaba 500 ms y comprobaba que el cliente ya se veía "sin conexión".
  En Linux el rechazo llega al instante; en Windows el sistema reintenta la conexión unos 2 s antes de rendirse, y la
  prueba falló solo en la CI de Windows.
- **Regla:** no esperar un tiempo fijo por algo que depende de la red del sistema operativo: esperar la condición
  (sondeo cada 20 ms) con un tope holgado (varias veces lo que tarda el sistema más lento), y recién entonces
  comprobar lo demás.
- **Cómo verificarlo:** la CI corre en Windows además de Linux; una prueba nueva de red no se da por buena hasta ver
  las dos en verde.
- Relacionada: L-042 (tiempos límite propios), L-084 (nada fijo de un sistema operativo).
- Temas: pruebas, windows
- Origen: Puente, Fase 4c (2026-12-11), `si_el_par_esta_apagado_el_enlace_reintenta_y_se_pone_al_dia_cuando_vuelve`.
