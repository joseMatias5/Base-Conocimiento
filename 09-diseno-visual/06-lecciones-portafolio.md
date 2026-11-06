# Lecciones aprendidas del portafolio (Enterprice) — diseño visual

Origen: sesión del 2026-10-09 en `D:\Proyecto\Enterprice-portafolio` (Next.js 16 + Tailwind 4). Se agregó a la portada un
**mazo de cartas** (carrusel de proyectos) y se lo adaptó al celular. Lo que no se probó se marca *(sin probar)*.

## 1. Cuándo usar «Naranja señal» y cuándo no

- **Error evitado:** aplicar `tokens.css` («Naranja señal») a un portafolio comercial.
- **Regla:** «Naranja señal» es para paneles y apps de gestión (sobrio, sin sombras, radio de 4 px). Un portafolio de cara al
  cliente ya tiene su identidad (naranja de marca, tipografía Jakarta, bordes redondeados, sombras suaves): se respeta esa
  y de la base se toman solo las **reglas de calidad** (foco visible, `prefers-reduced-motion`, contraste AA, capturas).
- **Cómo verificarlo:** antes de usar los tokens, preguntar «¿es un panel de trabajo o una pantalla de presentación?».

## 2. Mazo de cartas (carrusel con apilado)

- **Estructura que funcionó:** todas las cartas en la **misma celda de una grilla** (`col-start-1 row-start-1`). El contenedor
  toma la altura de la más alta y no hay saltos de layout; cada carta se posiciona con `transform` según su profundidad.
- **Animación:** al avanzar, la carta del frente sale hacia un costado y recién ahí cambia el orden; las demás suben un
  lugar solas gracias a una `transition` sobre `transform`. Al retroceder, se trae la última del fondo al frente.
  Las cartas con profundidad mayor a 3 se acumulan en el último lugar visible, con opacidad 0.
- **Cartas de atrás siempre opacas.** Con opacidad < 1 se les ve el texto fantasma asomando por debajo de la del frente.
  El efecto de profundidad se logra con escala, desplazamiento, inclinación y un poco menos de brillo, no con transparencia.
- **Accesibilidad mínima del carrusel:** `role="group"` + `aria-roledescription="carrusel"`, flechas del teclado,
  botones con `aria-label`, cartas de atrás con `inert` y `aria-hidden` (si no, se puede entrar con Tab a un enlace oculto),
  contador visible («1 de 8») y reducción de movimiento respetada (cambio sin animar).
- **Deslizar con el dedo:** `touch-action: pan-y` para no pelear con el scroll vertical, umbral de ~50 px y suprimir el clic
  del enlace si fue un arrastre. *(Probado solo por código y capturas; no con un dedo real.)*
- **Verificación:** capturas con Edge headless (§4 de `01-diseno-sin-aspecto-generico.md`).

## 3. «Más chico» no es «más angosto»

- **Error:** ante «hacé las cartas más chicas», se angostó el mazo (`max-w-3xl`) y las cartas quedaron **más altas**, porque el
  texto se reacomodaba en menos ancho y la carta más alta fija la altura de todas.
- **Regla:** cuando se pide reducir un componente, medir **el alto**, no solo el ancho. Reducir relleno, tamaños de título y
  espacio de la ilustración; el ancho máximo ayuda poco.
- **Cómo verificarlo:** captura antes y después, comparando el alto de la carta (aquí 366 px → ~300 px en escritorio).
- Se agregó una variante `compact` al componente de la tarjeta en vez de tocar la versión que usan otras pantallas.

## 4. Mobile first de verdad

- **Error:** diseñar para escritorio y «hacer que entre» en el celular. En 500 px la carta medía ~700 px y los botones de
  navegación quedaban fuera de la pantalla.
- **Regla:** escribir primero las clases base para el celular y añadir `md:` / `lg:` solo para ampliar. En una pieza con
  ilustración, definir una altura fija chica para la ilustración en móvil y dejar que crezca desde `md`.
- **Receta que funcionó para reducir una ilustración sin rehacerla:** contenedor de altura fija con `overflow-hidden`; adentro,
  un envoltorio `w-[160%] scale-[.625]` centrado, y `md:w-full md:scale-100`. Así se reutiliza el mismo mockup.
- **Descubribilidad:** en el celular nadie sabe que se puede deslizar; agregar un texto corto («Deslizá para ver más»)
  oculto en pantallas grandes (`md:hidden`).
- **Tamaño de toque:** botones de 48 × 48 px.
- **Cómo verificarlo:** Edge headless tiene un ancho mínimo de ~500 px (ver `01`, nota a); probar a 500 px y mirar que la
  acción principal esté visible sin hacer scroll dentro del componente.

## 5. No repetir un elemento que otra sección ya muestra

- **Error:** la ilustración de AKROS Café aparecía en el inicio (debajo de los botones, en móvil) y otra vez al comienzo de
  los proyectos: parecía una imagen «colgada» entre dos secciones.
- **Regla:** en móvil las columnas se apilan; lo que en escritorio es un acompañante lateral pasa a ser un bloque más en la
  columna. Si el contenido ya aparece justo debajo, ocultarlo en móvil (`hidden lg:block`) y reducir el espacio inferior.
- **Cómo verificarlo:** recorrer la página completa en 500 px y preguntar, en cada bloque, «¿esto ya lo vi dos pantallas más arriba?».

## 6. Proceso

- **Leer la base antes de diseñar** (`09-diseno-visual`) sí aportó: evitó usar los tokens equivocados y dio la lista de
  verificación (foco, movimiento reducido, estados).
- **Mirar el resultado siempre:** los tres problemas (cartas altas, texto fantasma, imagen colgada) se vieron en la
  captura, no en el código. El mensaje «no funciona» del usuario no decía qué fallaba; la captura en móvil mostró el
  problema real.
- **Cuando el pedido es ambiguo** («tapan la cabecera», «no funciona»): probar la interpretación más probable, mostrar la
  captura y decir explícitamente qué no quedó claro, en lugar de adivinar en silencio.
- **Chequeos:** `tsc --noEmit` y `eslint` tras cada cambio de componente. En esta sesión el `tsc` tardó más de 2 minutos en
  la primera corrida: lanzarlo con un `timeout` mayor o en segundo plano.
- **Edición con scripts:** un reemplazo de texto con Python dejó un `const art = (` mal cerrado y rompió la compilación;
  tras cualquier edición automática, compilar antes de seguir (ver L-056 y la regla de scripts de `LECCIONES-APRENDIDAS.md`).

## 7. Pendiente / sin probar

- Deslizar con un dedo real en un celular real y en iOS.
- Carrusel con lector de pantalla (el `aria-live` sobre la grilla podría ser verboso; medir).
- Prueba automática de accesibilidad (axe) y de movimiento reducido en este proyecto: no existen todavía. Si se agregan,
  congelar animaciones antes de medir (L-078).
- Comportamiento con una sola carta o con muchas (más de ~12): no se probó.
