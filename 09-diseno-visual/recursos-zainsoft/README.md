# Kit de marca ZainSoft (logos, pie de página, enlaces y datos) para futuros frontends

Fuente: repositorio propio https://github.com/agustinamade6-dev/Enterprice-portafolio (rama `main`, commit `6c408ef`, 2026-10-16)
y el sitio publicado https://zainsoft.sofdev.workers.dev/ (el pie de página, el título y los enlaces del sitio publicado
coinciden con el repo). Copiado el 2026-10-16. **Si el repo cambia, esta copia queda atrás**: la fuente de verdad es el repo
(`src/content/site.ts` para datos, `public/` para imágenes).

## 1. Qué hay en esta carpeta
| Ruta | Qué es | Dónde va en un proyecto nuevo |
|---|---|---|
| `logos/logo.png` (647×240) | Logotipo completo para **fondo claro**: icono «ZS» (cuadrado redondeado negro, Z crema, S naranja) + «Zain» negro + «Soft» naranja | `public/logo.png` (cabecera) |
| `logos/logo-dark.png` (647×240) | Para **fondo oscuro**: mismo icono + «Soft» naranja; «Zain» está en blanco (invisible sobre fondo claro, es normal) | `public/logo-dark.png` (pie y JSON-LD) |
| `logos/logo-icon.png` (242×240) | Solo el icono «ZS» | avatares, redes |
| `logos/og.png` (1200×630) | Imagen al compartir el enlace (Open Graph) | `public/og.png` (regenerar si cambia el equipo, ver `docs/estructura.md` del repo) |
| `logos/favicon.ico`, `icon.png`, `icon.svg`, `apple-icon.png` | Favicons | `public/favicon.ico` y `src/app/icon.*`, `src/app/apple-icon.png` (Next los detecta solos). Se generan con `componentes/generate-favicons.mjs` |
| `componentes/Footer.tsx` | **Pie de página**: logo oscuro + © año + nombre, enlaces a Instagram/Facebook/GitHub, enlaces legales, botón de arrepentimiento, ubicación y correo | `src/components/Footer.tsx` |
| `componentes/Header.tsx` | Cabecera fija con logo, menú, botón «Pedir presupuesto» y menú móvil | `src/components/Header.tsx` |
| `componentes/WhatsAppButton.tsx` + `icons.tsx` | Botón flotante verde de WhatsApp y los íconos SVG (WhatsApp, check, flecha) | `src/components/` |
| `componentes/security.ts` | Validación de URLs externas (solo `https:`, bloquea `javascript:`, `data:`…) | `src/lib/security.ts` |
| `componentes/_headers` | Encabezados de seguridad para Cloudflare Pages/Workers (HSTS, CSP, etc.) | `public/_headers` |

No se copiaron a propósito: las **fotos del equipo** (son personales: pedir autorización de cada integrante), las capturas de
proyectos de clientes (≈ 3 MB, son de cada proyecto) y el video `referencia.mp4`. Están en el repo si hacen falta.

## 2. Datos de la marca y enlaces (de `src/content/site.ts`)
| Dato | Valor |
|---|---|
| Nombre | ZainSoft |
| Título del sitio | «ZainSoft \| Páginas web y sistemas a medida» (`titleSuffix`: «Páginas web y sistemas a medida») |
| Eslogan | «Páginas web y sistemas a medida para restaurantes, comercios y profesionales.» |
| Descripción (SEO) | «Somos un equipo de programadores que diseña y desarrolla páginas web y sistemas a medida para tu negocio.» |
| URL pública | https://zainsoft.sofdev.workers.dev (hay un TODO en el repo: cambiar al dominio propio cuando exista) |
| Correo | zainsoftdev@gmail.com |
| WhatsApp | `5493815100710` (formato internacional sin `+`; enlace: `https://wa.me/5493815100710?text=<mensaje codificado>`) |
| Mensaje de WhatsApp usado en el sitio | «Hola, quiero consultar por un proyecto.» |
| Instagram | https://www.instagram.com/zainsoft_/ |
| Facebook | https://www.facebook.com/profile.php?id=61595416858440 |
| GitHub | https://github.com/agustinamade6-dev |
| Ubicación | Tucumán, Argentina |
| Idioma / región | `es` / `es_AR` |
| Páginas legales | `/legal/privacidad/`, `/legal/terminos/`, `/legal/cookies/`, `/arrepentimiento/` (botón de arrepentimiento: **obligatorio y a la vista** en cada página, Res. 424/2020) |

**Equipo (enlaces públicos de LinkedIn, tal como están publicados en el sitio):**
| Integrante | Rol | LinkedIn |
|---|---|---|
| Agustín | Programador: frontend, backend y diseño | https://www.linkedin.com/in/leandro-agustin-amade-a33a0239a/ |
| José | Programador: backend, pruebas y auditoría | https://www.linkedin.com/in/jose-matias-64194520b/ |
| Nicolás | Programador: frontend y backend | https://www.linkedin.com/in/nicolas-baz%C3%A1n-9315653b3/ |
| Fabrizio | Programador: frontend, backend, diseño y desarrollo web | https://www.linkedin.com/in/fabrizio-andrada-0b70532a1 |

**Navegación de la cabecera:** Proyectos (`/#proyectos`) · Servicios (`/#servicios`) · Cómo trabajamos (`/#proceso`) · Nosotros (`/#nosotros`) · botón «Pedir presupuesto».

## 3. Tokens de la marca (de `src/app/globals.css`)
```css
@theme inline {
  --font-sans: var(--font-jakarta), ui-sans-serif, system-ui, sans-serif;   /* Plus Jakarta Sans (next/font/google) */
  --color-ink: #0f1115;        /* texto y fondos oscuros */
  --color-paper: #faf8f5;      /* fondo claro cálido */
  --color-brand: #f05a28;      /* naranja ZainSoft */
  --color-brand-dark: #c8431a; /* naranja oscuro (hover) */
}
/* cambio de tema por scroll: body[data-theme="light|warm"] fondo #faf8f5; "services" fondo #111318; "dark" fondo #0f1115 */
/* sobre fondo oscuro el logo claro va en una «píldora» blanca: .logo-badge{background:rgba(255,255,255,.95);border-radius:9999px;padding:3px 10px} */
```
Nota: es **otra** marca que «Naranja señal» (`../02-sistema-naranja-senal.md`): ZainSoft usa `#f05a28`, bordes redondeados y sombras suaves
(ver `../06-lecciones-portafolio.md` §1). Usar estos tokens en los proyectos de ZainSoft y «Naranja señal» en los paneles de gestión.

## 4. Cómo agregar el pie y la cabecera en un producto nuevo (Next.js + Tailwind 4)
1. Copiar `logos/*` a `public/` (y los íconos a `src/app/`), y `componentes/*` a `src/components/` (`security.ts` a `src/lib/`, `_headers` a `public/`).
2. Pegar los tokens de §3 en `globals.css`; cargar `Plus_Jakarta_Sans` en `layout.tsx`.
3. **Desacoplar el pie del panel de admin:** `Footer.tsx` original lee `contentRepo.getSiteData()` y `getPageTexts()` (el panel de Nicolás).
   En un proyecto sin ese repositorio, reemplazar esas dos líneas por constantes:
   ```tsx
   const name = "ZainSoft", instagram = "https://www.instagram.com/zainsoft_/",
         facebook = "https://www.facebook.com/profile.php?id=61595416858440",
         github = "https://github.com/agustinamade6-dev", email = "zainsoftdev@gmail.com", note = "";
   ```
   y quitar el `import { site }` si ya no se usa. Lo mismo en `Header.tsx` (recibe `siteName` por props: no depende del repositorio).
4. Crear las 4 páginas legales y `/arrepentimiento/` (el pie las enlaza; sin ellas hay 404). Plantillas: repo, `src/app/legal/*` y `docs/legal.md`.
5. Para que Google reconozca la marca, copiar el bloque JSON-LD `Organization` de `layout.tsx` del repo (usa `logo-dark.png`, `sameAs`, dirección Tucumán, `contactPoint`).
6. Enlaces externos con `target="_blank" rel="noopener noreferrer"`; validar con `security.ts` cualquier URL que venga de un panel (ver `02-arquitectura/03-diseno-de-api-y-seguridad.md`).
7. Verificación: capturas del pie en 500 px y escritorio (`../01-diseno-sin-aspecto-generico.md` §4), foco visible en los enlaces, y que el botón de arrepentimiento se vea en todas las rutas.

## 5. Observaciones de la revisión (para no repetirlas)
- `logo-dark.png` tiene «Zain» en blanco: solo se ve sobre fondo oscuro; en el pie (`bg-ink`) se ve completo. No usarlo en fondo claro.
- El pie tiene `hover:text-paper` sobre `text-paper/60`: contraste de reposo no medido (AA sin comprobar).
- `Footer.tsx` y `Header.tsx` son del proyecto real y dependen de `@/lib/content` y `@/content/site`; copiarlos tal cual **no compila** sin el paso 3.
- Los enlaces de redes y el número de WhatsApp son datos reales de la empresa: si se usan en un cliente/demo ajeno, reemplazarlos.
