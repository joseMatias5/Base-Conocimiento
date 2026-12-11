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

### L-W8 · Una función síncrona que lanza tareas con `tokio::spawn` se cae si la llama un comando de Tauri que no es `async`

- **Error:** `Nodo::conectar` (síncrona) lanzaba el enlace con `tokio::spawn`, con un comentario "tiene que llamarse
  dentro del *runtime*". Las pruebas la llamaban desde `#[tokio::test]` y la app al arrancar desde
  `async_runtime::spawn`: todo dentro, CI en verde. Pero el comando IPC `confirmar_emparejamiento` no era `async`, y
  Tauri corre esos comandos en el hilo principal, fuera del *runtime*: la app se cerró con `there is no reactor
  running` recién en la prueba real, al confirmar el emparejamiento.
- **Regla:** un componente que lanza tareas guarda el `tokio::runtime::Handle` al crearse (en Tauri,
  `tauri::async_runtime::handle().inner().clone()`) y lanza con `handle.spawn`, en vez de depender del contexto de
  quien llama. Una precondición de contexto escrita solo en un comentario no la hace cumplir nadie, y las pruebas
  asíncronas la cumplen sin querer.
- **Cómo verificarlo:** buscar `tokio::spawn` en funciones no `async` alcanzables desde comandos síncronos; una prueba
  que llame a esa función desde `std::thread::scope` (un hilo sin *runtime*) y exija que no entre en pánico.
- Relacionada: L-170 (hilos del pool en pruebas asíncronas).
- Origen: Puente, prueba real entre las dos PCs (Fase 4c), Windows, 2026-12-11.
- Temas: concurrencia, pruebas
