# Referencia de estilo: se7en.com.ar (estudio oscuro, editorial, de una sola página)

Análisis del 2026-10-16 de https://www.se7en.com.ar (Se7en Studio, Patagonia, AR) para reunir **componentes, acciones y
elementos de frontend** reutilizables al construir páginas de ese estilo. Es la landing de un estudio de diseño y desarrollo.

**Cómo se obtuvo y qué NO se vio:** se descargó el HTML renderizado en servidor y los 4 CSS + JS publicados (el navegador
Playwright no pudo arrancar: falta Chrome en el equipo). Por eso: **estructura, tokens, CSS y librerías son datos
leídos del código**; el **aspecto final, la fluidez de las animaciones y los comportamientos que dependen de JS en ejecución
(cursor, carrusel, contadores, preloader) se deducen del código y NO se vieron funcionando**. Marcado *(deducido)* donde aplica.
Es una referencia de ideas, no para copiar: textos, marca, ilustraciones y casos son de terceros.

Relación con la base: es un estilo de **cara al cliente / presentación**, no de panel de gestión. Aplica lo que dice
`06-lecciones-portafolio.md` §1: no usar «Naranja señal» (`02`) aquí; de la base se toman las reglas de calidad (foco, movimiento
reducido, contraste AA, capturas). Curiosamente comparte idea con «Naranja señal»: fondo casi negro + un solo acento naranja-rojo.

## 1. Stack observado
- **Next.js** (App Router, Turbopack) + **Tailwind CSS v4** (variables `--color-*`, `--spacing`, capas `@layer`) + una capa propia de
  componentes con prefijo `rd-` dentro de `@layer components`.
- **Lenis** (scroll suave con inercia, `lerp: .1`; se enciende solo con `autoRaf`) — no hay GSAP, ni three/WebGL, ni framer-motion
  en las partes visibles; hay un portal de `motion` (`data-motion-pop`) para pequeñas animaciones de entrada.
- **View Transitions API** (`startViewTransition`, keyframes `vt-fade`/`vt-slide`) para cambios de vista/tema.
- `IntersectionObserver` para revelar al entrar en pantalla; `requestAnimationFrame` para contadores/reloj.
- Fuentes con `next/font` (autoalojadas, `font-display: swap` y fuente de respaldo con `size-adjust`/`ascent-override` para evitar saltos).
- Secciones con `id` (`estudio, trabajos, servicios, proceso, equipo, faq, contacto`), `scroll-margin-top`, enlace «Saltar al contenido».
- `data-theme` en `<html>` (tema oscuro por defecto; `color-scheme: dark`, `theme-color #0a0a0b`).

## 2. Tokens de diseño (valores reales)
```css
.rd {
  --ink:#0b0b0c; --ink-2:#151517; --ink-3:#1e1e21;     /* fondos, de más oscuro a más claro */
  --paper:#f2eee6; --paper-2:#e6e0d4;                   /* «papel» cálido: texto y secciones claras */
  --signal:#ff4d2e; --signal-2:#ff6a4f;                 /* único acento: naranja-rojo */
  --mute:#8d8982; --mute-ink:#5d5952;                   /* texto secundario */
  --line:#f2eee624; --line-ink:#0b0b0c24;               /* bordes = el color del texto al ~14 % */
  --ease-out:cubic-bezier(.16,1,.3,1); --ease-io:cubic-bezier(.76,0,.24,1);
  --gutter:clamp(16px,3.2vw,48px);                      /* margen lateral fluido */
}
/* capa global anterior (más simple): --background:#0a0a0b; --foreground:#f5f5f4; --surface:#101012;
   --surface-2:#17171a; --accent:#ff4d2e; --accent-soft:#ff4d2e1f; --ease:cubic-bezier(.22,1,.36,1);
   --dur-fast:.4s; --dur-base:.55s; --dur-slow:.7s; --dur-hero:.9s; --stagger:90ms */
```
Ideas: neutros **cálidos** (no gris azulado), acento único, bordes como transparencia del texto, `::selection` en el acento,
duraciones y curvas **como variables** (todo el sitio se mueve con el mismo «carácter»).

## 3. Tipografía (el sello del estilo)
| Rol | Receta |
|---|---|
| Titular «display» | Archivo **variable con eje de ancho** `font-variation-settings:"wdth" 125`, MAYÚSCULAS, peso 800, `letter-spacing:-.035em`, `line-height:.84` (muy apretado) |
| Titular condensado | misma fuente con `"wdth" 62`, peso 800, `line-height:.86` |
| Acento «serif» | Instrument Serif **cursiva**, minúsculas, intercalada dentro del titular a `1.12em` y `line-height:.7` (contraste sans ancha ↔ serif itálica) |
| Cuerpo | Archivo `"wdth" 100`, `letter-spacing:-.005em` |
| Etiquetas | **Chivo Mono** 11 px, MAYÚSCULAS, `letter-spacing:.14em` (numeración «( 02 · Trabajos )», años, categorías) |
| Extras sueltos | Silkscreen (pixel), Anton, Bricolage Grotesque, Playfair (cargadas, uso puntual) |

Titulares enormes con `clamp()`; palabras sueltas en cursiva serif y en color acento («Hacemos **webs que venden**.»).
Receta de máscara para animar líneas: `.rd-mask{display:block;overflow:hidden;margin-block:-.16em -.08em;padding-block:.16em .08em}`
(el padding compensa el `line-height` apretado para no cortar ascendentes).

## 4. Componentes (qué hay en la página, de arriba abajo)
1. **Preloader** a pantalla completa con las letras S·E·7·E·N y un contador «000»; con red de seguridad CSS
   (`.rd-preloader{animation:.3s 2.6s forwards rd-failsafe}` lo oculta aunque el JS falle). *(La animación exacta: deducida.)*
2. **Cabecera fija** con logotipo por letras, «Se7en Studio · Patagonia · AR», enlaces con efecto *roll*, indicador «2 lugares»
   (puntos de disponibilidad), botón «Hablemos» y botón **Menú** que abre un panel a pantalla completa (`aria-expanded`,
   `aria-controls="rd-menu"`).
3. **Hero**: etiqueta «( Estudio de producto digital )», «Est. 2025 · Patagonia, AR», titular gigante en 3 líneas con
   revelado por línea (`hero-line` = `clip-path: inset(0 0 100%)` → visible), bajada, **2 CTA** (principal sólido con icono en
   círculo + secundario *ghost*), **fila de prueba social** («8 proyectos en producción · Respuesta en 24 h · Código 100 % tuyo»),
   rótulo de imagen/caso, indicador «Scroll», sello giratorio (`rd-spin`, 16 s) *(deducido)*.
4. **Cintas (marquee) dobles**: lista de proyectos y lista de servicios en bucle infinito, **pausa al pasar el mouse**, y botón
   «Pausar cintas» (accesibilidad). Se duplica el contenido 4 veces y se oculta a lectores de pantalla (hay una copia en texto: «Takefyy, Apex…»).
5. **Estudio**: párrafo largo donde **cada palabra se revela** (el HTML trae cada palabra en su propio elemento, para animar por
   scroll) *(efecto: deducido)*; **4 contadores** con dígitos que ruedan (0→8, 2–3, 24 h, 100 %) dentro de `aria-label="El estudio en números"`.
6. **Trabajos seleccionados**: lista numerada «01 — 08». Cada caso: número, categoría, año, «gancho» (ej. «Pedidos en tiempo real»),
   nombre, titular, «Qué hicimos», rol («Startup de Franco»), descripción y **etiquetas de tecnología** (Next.js, TypeScript…).
   Imágenes con `next/image` (carga diferida, `data-loaded-src`). Cierre con llamada «¿Y el tuyo? El próximo puede ser el tuyo».
7. **Servicios**: 4 columnas/tarjetas numeradas (título, subtítulo, lista de 4 ítems) bajo un titular «Todo lo que tu marca necesita…».
8. **Proceso**: 4 pasos con etiqueta de tiempo («Semana 1», «Semanas 3-4», «Lanzamiento»), título, párrafo y 3 viñetas de entregables.
9. **Clientes / testimonios**: **carrusel con pestañas** (`role="tab"`, `aria-selected`, `aria-roledescription="carrusel"`):
   una pestaña por cliente; cita grande con comillas, métrica destacada («+120 % en tasa de conversión»), autor, cargo y enlace «Ver caso».
10. **Fundadores**: dos fichas (rol, nombre, biografía de 2 líneas, **etiquetas de habilidades**, enlace a LinkedIn) y CTA «Hablá con los dos».
11. **FAQ**: acordeón de 7 preguntas numeradas con `button[aria-expanded][aria-controls]`; primera abierta por defecto; botón «¿Otra duda? Escribinos».
12. **Contacto**: titular partido «¿Habla|mos?» (con efecto), WhatsApp + mail, y **formulario** con `fieldset/legend`: **chips seleccionables**
    («¿Qué necesitás?» multiopción con `aria-pressed`; «¿Con qué presupuesto?» rangos), nombre, mail, textarea «Tu idea, en dos líneas», botón «Enviar consulta».
13. **Pie**: logotipo gigante por letras, «Hecho a mano en la Patagonia», **reloj en vivo** de la ciudad (`--:--:--`, se completa en el cliente),
    columnas Navegación / Casos / Contacto, © y «Volver arriba ↑».
14. **Capas globales**: **ruido de película** (`.rd::after`, SVG `feTurbulence` embebido, opacidad .05, fijo, `pointer-events:none`),
    **cursor personalizado** con `[data-cursor]` solo si `(pointer:fine)` *(deducido)*, orbes de «aurora» animados (`aurora-a/b`, 18 s y 22 s) detrás del hero.

## 5. Acciones / interacciones (CSS probado en el código)
```css
/* Botón principal: relleno que sube desde abajo + icono que gira -45° */
.rd-btn{height:3.5rem;border-radius:999px;padding:0 .5rem 0 1.6rem;display:inline-flex;align-items:center;gap:.75rem;
  background:var(--btn-bg);color:var(--btn-fg);text-transform:uppercase;font-weight:700;position:relative;overflow:hidden;isolation:isolate}
.rd-btn::before{content:"";position:absolute;inset:0;z-index:-1;border-radius:inherit;background:var(--paper);
  transform:translateY(101%);transition:transform .55s var(--ease-io)}
.rd-btn:hover::before,.rd-btn:focus-visible::before{transform:translateY(0)}
.rd-btn__icon{width:2.5rem;height:2.5rem;border-radius:999px;display:grid;place-items:center;background:var(--btn-fg);color:var(--btn-bg)}
.rd-btn:hover .rd-btn__icon{transform:rotate(-45deg)}
/* Variantes: --ink (fondo oscuro, relleno acento), --ghost (borde inset 1px var(--line), sin icono) */

/* Enlace con «roll»: el texto sube y entra una copia desde abajo (dos <span> apilados) */
.rd-roll{display:inline-block;position:relative;overflow:hidden;line-height:1.2}
.rd-roll>span{display:block;transition:transform .55s var(--ease-io)}
.rd-roll>span+span{position:absolute;inset:0;transform:translateY(105%)}
a:hover>.rd-roll>span:first-child{transform:translateY(-105%)}   a:hover>.rd-roll>span+span{transform:translateY(0)}

/* Subrayado que crece */
.rd-link{background:linear-gradient(currentColor,currentColor) 0 100%/0% 1px no-repeat;transition:background-size .5s var(--ease-out)}
.rd-link:hover{background-size:100% 1px}

/* Entrada de hero: por línea con clip-path, resto con fade+rise y escalonado (--stagger:90ms) */
@keyframes hero-line{from{clip-path:inset(0 0 100%)}}   @keyframes hero-rise{from{opacity:0;transform:translateY(16px)}}
/* Cinta infinita con pausa al hover */
.marquee-track{width:max-content;animation:marquee var(--marquee-duration,40s) linear infinite}
.marquee:hover .marquee-track{animation-play-state:paused}
/* Panel de vidrio */
.glass-panel{backdrop-filter:blur(16px);border:1px solid var(--border);background:#101012bf}
.glass-panel-hover:hover{background:#17171ad9;border-color:#ff4d2e4d;transition:all .3s var(--ease-out)}
/* Foco y selección con la marca */
.rd a:focus-visible,.rd button:focus-visible{outline:2px solid var(--signal);outline-offset:3px}  ::selection{background:var(--signal);color:var(--ink)}
/* Latido «en vivo» */
@keyframes rd-ping{0%{opacity:.7;transform:scale(1)}80%,to{opacity:0;transform:scale(2.6)}}
@media (prefers-reduced-motion:reduce){.rd-spin,.rd-ping{animation:none}.rd-btn,.rd-btn::before,.rd-roll>span,.rd-btn__icon{transition:none}}
```
Otras acciones: scroll suave con inercia (Lenis; `data-lenis-prevent` en contenedores con scroll propio como el menú/modales);
menú a pantalla completa; pausa de cintas; pestañas de testimonios; acordeón; chips del formulario; transiciones de vista
entre temas; reloj y contadores en el cliente; «Volver arriba».

## 6. Patrones de composición
- **Numeración editorial** «( 03 )» + palabra en mono encima de cada titular de sección; todo en una columna `.rd-wrap` de ancho máx. 1680 px con `--gutter` fluido.
- **Alternar oscuro/claro** (`--ink` ↔ `--paper`) entre secciones para ritmo; el acento aparece pocas veces y siempre en lo accionable.
- **Texto como imagen**: titulares de 8–15 vw, interlineado .84, una palabra en serif itálica; muy poca fotografía, mucho tipo.
- **Densidad de prueba social**: cifras, plazos, métricas, garantía («30 días»), tiempo de respuesta, a la vista en hero y contacto.
- **Un CTA por pantalla** repetido (hero, tras trabajos, fundadores, FAQ, contacto) con textos distintos pero la misma acción.
- **Formulario conversacional**: chips en vez de selects, poco texto libre, presupuesto en rangos.

## 7. Accesibilidad y rendimiento que SÍ hace (a copiar) y lo que no se pudo comprobar
Sí: enlace «Saltar al contenido»; `aria-label` en regiones; copia en texto de las cintas decorativas (`aria-hidden`); `aria-expanded/controls` en
acordeón y menú; `role=tab` + `aria-selected`; `prefers-reduced-motion`; foco visible con el acento; fuentes autoalojadas con métricas de
respaldo; preloader con salida de emergencia; `lang="es"`; metadatos completos (`description`, robots, `theme-color`).
**No comprobado:** contraste real de `--mute` (#8d8982) sobre `--ink` y de las etiquetas de 11 px; si las cintas y Lenis respetan
`prefers-reduced-motion`; teclado en el carrusel; navegación con lector de pantalla del cursor propio; puntajes Lighthouse/CLS; funcionamiento
en móvil real. Antes de imitarlo, medirlo (L-059: lo no probado no se da por bueno).

## 8. Receta mínima para una página de este estilo (en Next.js + Tailwind v4)
1. Tokens en `:root` (§2) y fuentes con `next/font` (una sans variable **con eje `wdth`**, una serif itálica, una mono).
2. Clases `display / serif / label / mask / btn / roll / link` (§3 y §5) en `@layer components`.
3. `Lenis` en un componente cliente (`autoRaf:true`, `lerp:.1`; apagarlo con `prefers-reduced-motion`).
4. Hook `useInView` (IntersectionObserver) que añade la clase de revelado; escalonado con `--stagger`.
5. Secciones: hero → cintas → estudio+cifras → trabajos → servicios → proceso → testimonios → equipo → FAQ → contacto → pie.
6. Capas: ruido (`::after`), aurora, cursor (solo `pointer:fine`), preloader con tiempo máximo.
7. Cierre: capturas a 500 px y a escritorio (`01` §4), axe, teclado, `prefers-reduced-motion`; y la lista de `06-lecciones-portafolio.md` (alto de las piezas, mobile first, no repetir elementos).

## 9. Licencias y límites
Fuentes: Archivo, Chivo Mono, Instrument Serif, Silkscreen, Anton, Bricolage Grotesque y Playfair son de Google Fonts (SIL OFL; verificar en
`03-recursos-visuales-curados.md`). Lenis es MIT. No se copian textos, imágenes ni la marca del estudio.
