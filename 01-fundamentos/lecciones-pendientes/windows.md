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

### Se repitió L-192

- **Se repitió (Gestión para casas de repuestos, rutas de Compras, 2026-12-14):** de 10 roturas, 4 no compilaban
  como estaban escritas; 2 se vieron al releer el script y 2 las marcó el script (CS0165 por una variable de un patrón
  que dejó de asignarse, CS8602 por quitar un `is null`). Todas tocaban comprobaciones de nulo o patrones `is { } x`.
  Reescritas con `??` o `??=` (cambiar el valor, no la comprobación) compilaron y fueron detectadas.
