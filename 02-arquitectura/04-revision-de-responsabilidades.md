# Revisión de responsabilidades: el diseño se revisa aparte de las pruebas

> **Regla madre:** que las pruebas pasen demuestra que el código *hace lo que se pidió*, no que *esté bien organizado*.
> Un diseño con responsabilidades mezcladas pasa todas las pruebas hasta el día en que hay que cambiarlo.
> Por eso la revisión de responsabilidades es una compuerta propia, con criterios medibles, y **nunca se omite
> argumentando que «los tests ya protegen el comportamiento»**.

Origen: Gestion-canchas (2026-10-16). Ante la pregunta «¿las clases tienen demasiada responsabilidad?», la primera respuesta
dejó `Reserva` sin dividir con el argumento *«dividirla más sería sobre-ingeniería, y los 279 tests ya protegen su
comportamiento»*. Era un error de razonamiento (L-101): los tests son la red de seguridad **para poder** refactorizar, no la
razón para no hacerlo. Al revisar con criterios, aparecieron además problemas que nadie había señalado (un servicio con seis
agregados, una interfaz de lecturas con 15 métodos, once firmas con más de tres parámetros).

## 1. Dos preguntas distintas, dos controles distintos

| Pregunta | La responde | Si falla |
|---|---|---|
| ¿Hace lo que se pidió? | Pruebas funcionales (unitarias, integración, e2e) | Bug |
| ¿Está bien repartido el trabajo entre las clases? | **Revisión de responsabilidades** (esta guía) + pruebas de arquitectura | Deuda de diseño: cada cambio futuro toca más de lo necesario |

Pasar la primera **no dispensa** la segunda. Frases que NO son un argumento válido para no revisar o no corregir:
«los tests pasan», «funciona», «ya está probado», «es más trabajo», «después se refactoriza» (sin fecha ni criterio),
«sería sobre-ingeniería» (sin haber medido nada).

## 2. Cómo se mide (no se opina)

Una clase tiene demasiadas responsabilidades cuando se cumple **cualquiera** de estas señales. Se miden con la lista de §3.

1. **Más de una razón para cambiar.** Escribir, para la clase, «cambia si cambia…» y contar. Más de una → dividir.
   Ej.: `Usuario` cambiaba si cambiaba *qué es un usuario* **y** si cambiaba *la política de bloqueo por intentos*.
2. **Mezcla de niveles.** Una operación que orquesta (casos de uso) y a la vez decide reglas de otro tema.
   Ej.: `Completar reserva` también calculaba puntos y emitía cupones de racha.
3. **Un servicio por varios agregados.** Un servicio de aplicación atiende **un** agregado o **un** flujo. Seis ABM en una
   clase (`CatalogoServicio`) es un servicio dios.
4. **Interfaz ancha.** Un puerto con métodos de temas distintos obliga a depender de lo que no se usa (ISP).
   Ej.: `IConsultas` con 15 métodos para catálogo, personas y reservas.
5. **Datos que viajan sueltos.** Más de 3 parámetros (regla del `CLAUDE.md`): los parámetros que siempre van juntos son un
   concepto del dominio que falta (`Turno`, `DesglosePrecio`, `CondicionesDeCupon`…).
6. **Invariantes sin dueño.** Dos campos que deben ir «ambos o ninguno» (`ReglaId` + `MesDeRacha`) sin que ningún tipo ni
   restricción lo imponga.
7. **Un archivo, varias clases.** Abrir el archivo debe mostrar una sola responsabilidad.

## 3. Compuertas automáticas (pruebas de arquitectura)

Lo que se puede medir se vuelve prueba: no depende de que alguien se acuerde. Plantilla en C#
(`Gestion-canchas/tests/Club.Integracion.Tests/ArquitecturaTests.cs`; en otros stacks: `ArchUnit`, `import-linter`,
`dependency-cruiser`, `eslint-plugin-boundaries`):

| Regla | Umbral | Cómo se prueba |
|---|---|---|
| Dependencias entre capas | el dominio no referencia nada; aplicación solo el dominio | `Assembly.GetReferencedAssemblies()` |
| Parámetros por método público | ≤ 3 (excepto `CancellationToken`) | reflexión sobre el ensamblado del dominio; **incluir clases estáticas** |
| Colaboradores por servicio | ≤ 10 en el constructor | reflexión sobre `*Servicio` |
| Métodos por interfaz de lecturas | ≤ 8 | reflexión sobre `IConsultas*` |
| Clases por archivo del dominio | 1 (con sus enums y registros auxiliares) | regex sobre `src/Dominio/**/*.cs` |
| Controladores sin acceso a datos | no reciben el contexto de la base | reflexión sobre los constructores |

**Toda prueba de arquitectura se prueba rompiéndola** (L-059): agregar una violación a propósito, comprobar que falla,
retirarla. Una regla que nunca falló no demuestra nada. (En Gestion-canchas la primera versión ignoraba las clases estáticas:
se vio al romperla, no al leerla.)

## 4. Procedimiento de revisión (cuándo y cómo)

1. **Cuándo:** al cerrar cada funcionalidad (Fase 3) y siempre antes de entregar (Fase 5). También ante la pregunta de
   cualquier persona del equipo «¿esto no tiene demasiada responsabilidad?»: se contesta **revisando**, no defendiendo.
2. **Cómo:** recorrer las 7 señales de §2 sobre cada clase tocada; correr las pruebas de arquitectura; anotar hallazgos.
3. **Qué se hace con un hallazgo:** se corrige, en pasos chicos, con las pruebas funcionales como red de seguridad.
   Si no se corrige ahora, se registra en `docs/deuda-tecnica.md` con el motivo **de negocio o de riesgo** (no «los tests
   pasan») y una fecha de revisión. «No lo hago» es una decisión del dueño del producto, no del implementador.
4. **Refactorización segura:** un paso = un cambio de estructura sin cambiar comportamiento; compilar con
   `-warnaserror` y correr las pruebas después de cada paso; no mezclar con cambios funcionales (L-053).
5. **Honestidad del informe:** al contestar «¿hay demasiada responsabilidad?» se informa todo lo encontrado, también lo
   que nadie preguntó; no solo lo que se está dispuesto a arreglar.

## 5. Cómo se arregla cada señal (recetas probadas en Gestion-canchas)

| Señal | Receta | Ejemplo real |
|---|---|---|
| Servicio que orquesta y decide otro tema | Extraer un colaborador que NO abre transacción (corre dentro de la del caso de uso) | `OtorgadorDeRecompensas` fuera de `CompletarAsync`; `PlanificadorDeElementos` fuera de `CrearAsync` |
| Política dentro de una entidad | Objeto/función de política aparte; la entidad conserva el estado | `PoliticaDeBloqueo` (de `Usuario`), `PoliticaDeCancelacion` (de `Reserva`) |
| Regla de transiciones en `if`s | Tabla de transiciones como datos, en su propio tipo | `MaquinaDeEstadosDeReserva` |
| Total compuesto de varias columnas | Objeto de valor inmutable que lo calcula | `DesglosePrecio` |
| Parámetros que van juntos | Objeto de parámetros / concepto del dominio | `Turno`, `ContextoDePrecio`, `DatosDeCancha`, `CondicionesDeCupon` |
| Dos campos «ambos o ninguno» | Fábrica única + objeto de valor + `CHECK` en la base | `Cupon.EmitirPorRacha(OrigenDeRacha, …)` + `ck_cupon_origen_racha` |
| Servicio con varios agregados | Un servicio por agregado | `CanchasServicio`, `PromocionesServicio`, `PremiosServicio`… |
| Interfaz ancha | Una interfaz por tema | `IConsultasDeCatalogo / DePersonas / DeReservas` |

## 6. Lo que NO es una violación (para no sobre-dividir)

- Un agregado con **varios métodos** que protegen **sus propias** reglas (`Reserva.Confirmar/Cancelar/Completar`).
- Registros auxiliares y enums en el archivo de su dueño.
- Un colaborador por dependencia real: un constructor con 8–10 puertos en un caso de uso que orquesta es normal;
  con 15 hay que dividir (se mide, §3).
- CRUD sin reglas: ruta → validación → repositorio (`CLAUDE-arquitectura-base.md` §2).

La diferencia con el error original: **se decide midiendo contra estas señales, no por intuición ni por el estado de las pruebas.**

## 7. Checklist de cierre de bloque

- [ ] Recorrí las 7 señales de §2 sobre cada clase que toqué o creé.
- [ ] Las pruebas de arquitectura de §3 existen, pasan y **se vio que pueden fallar**.
- [ ] Ningún hallazgo quedó sin corregir ni sin entrada en `docs/deuda-tecnica.md` con motivo y fecha.
- [ ] En ningún informe usé «los tests pasan» como argumento sobre el diseño.
- [ ] Compilación con `-warnaserror` y suite completa en verde después de la refactorización.
