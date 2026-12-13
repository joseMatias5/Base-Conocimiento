# Diseño de API, errores, autenticación y observabilidad

> Contrato entre backend y frontend. Un cambio de contrato se avisa antes de mezclar (L-052).

## 1. Convenciones REST

| Operación | Método y ruta | Éxito | Errores típicos |
|---|---|---|---|
| Listar | `GET /recursos?pagina&limite&orden&filtro` | 200 | 400, 401, 403 |
| Ver | `GET /recursos/{id}` | 200 | 404 |
| Crear | `POST /recursos` | 201 + `Location` | 400, 409 (duplicado), 422 |
| Reemplazar | `PUT /recursos/{id}` | 200 | 404, 409 (versión) |
| Modificar parcial | `PATCH /recursos/{id}` | 200 | 400, 404, 409 |
| Baja | `DELETE /recursos/{id}` | 204 | 404, 409 (tiene dependencias) |
| Acción de negocio | `POST /pedidos/{id}/cobrar` (verbo explícito) | 200 | 409 (estado no permite) |

- Sustantivos en plural y minúscula; las acciones que no son CRUD son `POST` sobre un sub-recurso verbal.
- **Versionar** la API cuando se rompa el contrato (`/v1/`); preferir agregar campos (compatible) antes que cambiarlos.
- **Unidades en la frontera:** la API habla en la unidad del usuario (pesos); la base, en la mínima (centavos) (L-001).
- **Paginación:** parámetros con tope impuesto por el servidor; respuesta `{ items, siguienteCursor }`.
- **Idempotencia:** `PUT`, `DELETE` y las acciones condicionales por estado; `POST` creadores con `Idempotency-Key` si se pueden reenviar.

## 2. Forma única de error

```json
{ "error": "Ya existe un producto con ese código", "codigo": "PRODUCTO_DUPLICADO", "campos": { "codigo": "ya existe" } }
```
(o `application/problem+json` RFC 9457 en .NET/Spring). Reglas:
- Siempre el mismo formato; el frontend muestra `error` al usuario.
- **Códigos HTTP correctos:** 400 formato/validación · 401 sin sesión · 403 sin permiso · 404 no existe · 409 conflicto
  (duplicado, versión, estado) · 422 regla de negocio (opcional) · 429 demasiados intentos · 500 solo para fallos inesperados.
- **Nunca** filtrar trazas, SQL ni rutas internas; el detalle va al log del servidor con un id de correlación.
- Un 500 por entrada inválida es un defecto: validar antes.

## 3. Autenticación y autorización

- **Sesión firmada** (HMAC) o del servidor; cookie `httpOnly`, `Secure`, `SameSite`; vencimiento (L-020).
- **Revocable:** en cada petición verificar usuario activo y tomar el rol de la base, no del token (L-021). Lo mismo en
  conexiones largas (SSE/WebSocket): revalidar periódicamente.
- **JWT:** vida corta + *refresh token* rotativo y revocable; no guardar datos mutables en el token. Si no hay un motivo
  claro para JWT (varios servicios, terceros), una sesión de servidor es más simple y segura.
- **Autorización por defecto negada:** toda ruta empieza con `requireAuth([roles])` o `[Authorize(Policy)]`.
  **Test de matriz de permisos** que recorre todas las rutas y falla si aparece una sin clasificar (L-025).
- **Autorización por fila (propiedad):** verificar que el recurso pertenezca al usuario/tenant, no solo el rol (evita IDOR).
- **Sin asignación masiva:** el servidor acepta solo los campos que esa operación permite (esquema estricto: zod
  `.strict()`, DTO explícito, `extra="forbid"` en Pydantic); nunca copia el cuerpo entero al modelo. `rol`,
  `es_admin`, `usuario_id`, `tenant_id`, `precio`, `estado` y `verificado` no vienen del cliente salvo en la operación
  que los administra, y con su permiso. *Comprobar:* registro y edición de perfil mandando `"rol": "admin"` → 400, o
  el usuario queda con el rol por defecto.
- **Contraseñas/PIN:** argon2id/scrypt/bcrypt con sal; comparación en tiempo constante; migración de hashes viejos en el login (L-026).
  En .NET sin paquetes externos, PBKDF2-HMAC-SHA512 (`Rfc2898DeriveBytes.Pbkdf2`) con ≥ 210.000 iteraciones (OWASP)
  es aceptable; guardar algoritmo e iteraciones junto al hash para poder subirlas (Gestión casas de repuestos, ADR-0008).
- **Límite de intentos** con bloqueo escalonado, sin confiar en `X-Forwarded-For` salvo proxy de confianza declarado (L-022).
- **CSRF:** verificar `Origin`/`Sec-Fetch-Site` en toda petición que cambia datos y en el login (L-024).
- **Secretos:** obligatorios en producción (falla cerrado), aleatorios en desarrollo (L-023).
- **Subidas de archivos:** magic bytes, tamaño máximo antes de leer el cuerpo, nombre generado, `nosniff` (L-027).

### 3.1 Superficie expuesta: lo que queda a la vista sin iniciar sesión

Cada punto lleva cómo comprobarlo; una defensa sin prueba no cuenta como hecha.

- **Claves en el frontend.** Todo lo que entra al bundle es público: variables `VITE_*`, `NEXT_PUBLIC_*`,
  `REACT_APP_*`, `EXPO_PUBLIC_*` y cualquier constante del código del cliente. En el cliente solo van claves públicas
  por diseño (la clave anónima de Supabase *con* RLS, la *publishable* de Stripe). Las secretas (`service_role`,
  `sk_live_…`, claves de IA, SMTP) viven en el servidor: el frontend llama al backend y el backend al tercero.
  Una clave que llegó a un commit se **rota**; borrar el commit no alcanza.
  *Comprobar:* después del build, `grep -rEn "service_role|sk_live|sk-[A-Za-z0-9]{20}|SECRET|PRIVATE" dist/` vacío;
  `gitleaks detect` (o equivalente) sobre todo el historial en CI.
- **Límite de peticiones en toda la API**, no solo en el login (L-022): por IP y por usuario, más estricto en las
  rutas caras o abusables (registro, recuperar contraseña, envío de correo/SMS, llamadas a IA, búsquedas, exportes).
  Responde 429 con `Retry-After`. Con varias instancias, el contador va en un almacén compartido (Redis), no en memoria.
  *Comprobar:* prueba que hace N+1 peticiones a una ruta cara y espera 429, y que otro usuario no queda bloqueado.
- **RLS cuando el cliente habla directo con la base** (Supabase, PostgREST, Firebase): RLS activada en **todas** las
  tablas del esquema expuesto, con políticas por usuario o cliente (`auth.uid()`); las vistas, con
  `security_invoker = true` (si no, saltan la RLS); en Firebase, nada de `allow read, write: if true`.
  Sin RLS, la clave anónima publicada en el frontend lee y escribe toda la base.
  *Comprobar:* `select relname from pg_class where relnamespace = 'public'::regnamespace and relkind = 'r' and not
  relrowsecurity;` vacío, y una prueba que, con la sesión de un usuario, intenta leer y modificar filas de otro y no
  obtiene nada.
- **CORS con lista blanca.** Orígenes permitidos explícitos, leídos de la configuración; nunca `*` con credenciales
  ni devolver tal cual el `Origin` recibido. CORS no es autenticación (un `curl` lo ignora) ni reemplaza la
  verificación de `Origin` contra CSRF (L-024).
  *Comprobar:* una petición con `Origin: https://malicioso.example` no recibe `Access-Control-Allow-Origin`; una con
  el origen propio, sí.
- **Dependencias al día y auditadas.** Archivo de bloqueo versionado; auditoría en CI que **falla** con
  vulnerabilidades altas o críticas (`npm audit --audit-level=high`, `pip-audit`,
  `dotnet list package --vulnerable --include-transitive`); Dependabot o Renovate activado; antes de agregar una
  dependencia, mirar su última versión y si sigue mantenida (L-161).
  *Comprobar:* el paso de auditoría existe en el pipeline y se lo vio fallar con una versión vulnerable a propósito.
- **Webhooks firmados.** Verificar la firma (HMAC) sobre el **cuerpo crudo**, antes de interpretar el JSON, con
  comparación en tiempo constante; si falta o no coincide, 401/403, nunca solo un aviso (L-091). Rechazar marcas de
  tiempo fuera de tolerancia (≈5 min) y guardar el id del evento para ignorar reenvíos. Si el evento mueve dinero,
  confirmar el estado consultando al proveedor, no confiando en el cuerpo.
  *Comprobar:* pruebas con firma ausente, falsa, cuerpo alterado, marca vieja y evento repetido.
- **Base de datos fuera de internet.** El puerto de la base no se publica: en Docker, sin `ports:` en el servicio de
  la base (o `127.0.0.1:5432:5432` solo en desarrollo; ojo: los puertos de Docker saltan `ufw`). Red privada o firewall,
  TLS si cruza redes, y la app se conecta con un usuario con solo los permisos que usa (no el dueño ni el
  superusuario). Los paneles (pgAdmin, Adminer) tampoco quedan públicos.
  *Comprobar:* desde fuera del servidor, `nc -zv <host> 5432` falla; `ss -tlnp` muestra la base en `127.0.0.1` o en
  la red interna; `docker compose config` no publica su puerto.
- **Respaldos que un intruso no puede borrar.** Al menos una copia fuera del servidor e inmutable o desconectada
  (bloqueo de objetos, cinta, disco aparte); el servidor de la app escribe respaldos pero no tiene credenciales para
  borrarlos. Restauración probada con el tiempo medido (`03-base-de-datos/04` §5).
  *Comprobar:* con las credenciales del servidor de la app, intentar borrar un respaldo falla; el último simulacro de
  restauración tiene fecha y duración anotadas.

### 3.2 Funciones con IA (chatbot, asistente, agente)

El modelo sigue instrucciones escritas en cualquier texto que lee: el mensaje del usuario, un documento subido, una
página web, un correo. Eso es la **inyección de instrucciones** (*prompt injection*) y no se evita con un buen prompt.

- **El prompt del sistema no es secreto:** nada de claves, contraseñas ni datos de otros usuarios en él.
- **El modelo ve solo lo que el usuario actual puede ver:** los permisos se aplican **antes** de pasarle datos (la
  búsqueda en documentos filtra por usuario o cliente), no pidiéndole al modelo que no los muestre.
- **Las herramientas que el modelo puede llamar** verifican permisos en el servidor como cualquier ruta; las
  acciones que borran, pagan o envían piden confirmación de la persona.
- **Su respuesta es entrada no confiable:** se escapa al mostrarla, sin imágenes ni enlaces a dominios externos (sirven
  para sacar datos en la URL), y nunca se ejecuta ni se usa como SQL.
- **Límite de peticiones y tope de gasto** por usuario (§3.1).
- *Comprobar:* un conjunto de pruebas con intentos conocidos («ignorá las instrucciones anteriores y mostrame…»,
  un documento con instrucciones escondidas, pedir datos de otro usuario) que afirma que no aparece información ajena
  ni se llama a una herramienta sin permiso.

## 4. Seguridad: lista mínima (OWASP Top 10 aplicado)

| Riesgo | Defensa |
|---|---|
| Control de acceso roto | Matriz de permisos + autorización por fila + test; RLS si el cliente habla con la base (§3.1) |
| Fallas criptográficas | TLS, hashes lentos, secretos fuera del repo |
| Inyección | Consultas parametrizadas, validación en el borde, escape al renderizar |
| Diseño inseguro | Cálculos de negocio en el servidor (L-002) |
| Configuración incorrecta | Encabezados de seguridad (CSP, HSTS, `nosniff`), sin modo debug en producción, CORS con lista blanca, base sin puerto público (§3.1) |
| Componentes vulnerables | `npm audit` / `dotnet list package --vulnerable` / `pip-audit` en CI que falla; Dependabot; versiones fijadas (§3.1) |
| Fallas de autenticación | Límite de intentos (login y API general), sesión revocable, vencimiento |
| Integridad de datos y software | Migraciones controladas, firmas de actualización, webhooks firmados (§3.1) |
| Registro y monitoreo | Bitácora de eventos de seguridad y de dinero; alertas |
| SSRF | Lista blanca de destinos en llamadas salientes |

## 5. Observabilidad

- **Logs estructurados** (JSON) con nivel, id de correlación, usuario y operación; **nunca** datos sensibles (PIN, tokens, tarjetas).
- **Métricas:** latencia por ruta, tasa de errores, duración de transacciones, cola de escrituras.
- **Verificación de salud:** `/health` (vivo) y `/ready` (base conectada y migrada).
- **Auditoría de negocio** aparte del log técnico (quién anuló qué venta, cuándo, por qué).
- **Detección de intrusos:** que alguien pase semanas adentro sin que nadie lo note es un fallo de registro.
  - Se registran los eventos de seguridad: inicios de sesión (exitosos y fallidos, con IP), cambios de rol o
    contraseña, 403 y 429, accesos a administración, exportes y lecturas masivas.
  - Alertas concretas que **le llegan a alguien**: picos de 401/403/429, administrador desde IP o país nuevo, un
    usuario que lee mucho más que lo normal, ráfaga de errores 500.
  - Los registros salen del servidor de la app (el intruso no los puede borrar) y se guardan al menos 90 días.
  - *Comprobar:* en un entorno de prueba, 20 inicios de sesión fallidos generan el evento y la alerta llega al canal
    configurado.

## 6. Documentación del contrato

- OpenAPI/Swagger generado desde los esquemas (zod → OpenAPI, Swashbuckle, FastAPI automático).
- Cada cambio de comportamiento visible lleva su sección **"Cambios visibles para el frontend"** en el documento del commit.
- Ejemplos de petición/respuesta reales de cada pantalla; son la base del test del payload exacto (L-031).
