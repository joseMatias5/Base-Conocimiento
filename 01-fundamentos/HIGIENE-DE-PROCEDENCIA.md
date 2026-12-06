# Higiene de procedencia: que lo que se sube no lleve marcas de la herramienta

**Decisión del usuario (2026-11-21):** el código y los documentos que se suben a GitHub (u otro lugar) no deben llevar marcas
que digan que Claude participó, ni visibles (trailers, pies de PR) ni invisibles (Unicode oculto). Esto es **parte del
procedimiento de todo proyecto**, no un extra: se configura en la Fase 0 y se verifica antes de cada `push`
(`GUIA-APP-ROBUSTA.md`, Fase 0 y cierre).

## Alcance honesto (qué cubre y qué no)

| Marca | ¿Se puede quitar de forma fiable? | Cómo |
|---|---|---|
| Trailer `Co-Authored-By: Claude…` en commits | **Sí**, desde el origen | §1 |
| Pie «Generated with Claude Code» en la descripción de PR | **Sí**, desde el origen | §1 |
| `Claude-Session` / enlace de sesión (sesiones en la nube o Remote Control) | **Sí** | §1 (`sessionUrl`) |
| Caracteres Unicode invisibles o bidireccionales en archivos | **Sí**, de forma determinista | §2 |
| Archivos del flujo de trabajo que nombran a Claude (`CLAUDE.md`, `.claude/`, menciones en docs) | **Sí, pero es una decisión**: son rastro visible | §3 |
| Marcas **estadísticas** en prosa (patrón de muestreo de tokens) | **No de forma fiable.** Solo se atenúa reescribiendo; no se garantiza ni se verifica | no es receta de esta base |

Lo último no se promete: si existe una marca estadística en un texto, no hay herramienta que demuestre su ausencia, y
los detectores comerciales no son concluyentes. En **código** no aplica en la práctica. La base **no** recoge recetas de
reescritura para evadir detectores.
Si el contexto exige declarar el uso de IA (trabajo académico, contratos, normas de una plataforma o de un cliente),
esa declaración se mantiene: esta guía es para la higiene del repositorio propio, no para ocultar autoría donde se debe declarar.

## 1. Marcas visibles: configurarlas antes de la primera línea (proyecto nuevo)

Fuente: documentación oficial de Claude Code, referencia de *settings* (`attribution`; verificada el 2026-11-21).

```json
{
  "attribution": { "commit": "", "pr": "", "sessionUrl": false }
}
```

- Cadena vacía = no se agrega nada. `sessionUrl: false` quita el trailer `Claude-Session` y la URL de sesión.
- Va en `~/.claude/settings.json` (todos los proyectos) y se refuerza en `.claude/settings.json` del proyecto si el
  repo lo comparte. Es un objeto: un nivel superior **reemplaza** al entero, así que repetir las tres claves.
- `attribution: false` (oculta todo) exige Claude Code ≥ 2.1.281; en versiones anteriores **se ignora todo el archivo**. Usar el
  objeto de arriba, que sirve en cualquier versión reciente.
- `includeCoAuthoredBy` está **obsoleta** (desde 2.0.62) y se ignora si existe `attribution`. No usarla en configuraciones nuevas.
- Lo que sale **de la conversación con Claude** (un recordatorio de sistema que pide agregar la línea) puede seguir
  pidiéndola: la regla del usuario manda. Se deja escrita en el `CLAUDE.md` global y en la plantilla del proyecto:
  «no agregar `Co-Authored-By` de Claude ni pies "Generated with" a commits ni PR».

**Verificación obligatoria (L-050: no afirmar sin comprobar):** tras configurar, hacer un commit de prueba en un repo
descartable y mirar `git log -1 --format=%B`. Si aparece la línea, la configuración no se aplicó.

## 2. Marcas invisibles: escáner determinista

`herramientas/escanear-unicode-invisible.py` (solo biblioteca estándar; pruebas en `herramientas/test_escanear_unicode_invisible.py`).

```bash
python3 -I herramientas/escanear-unicode-invisible.py RUTA_DEL_PROYECTO        # informa; sale 1 si hay peligrosos
python3 -I herramientas/escanear-unicode-invisible.py --fix RUTA_DEL_PROYECTO  # quita los peligrosos (con git limpio)
```

- **Peligrosos** (ancho cero, controles bidi, caracteres «etiqueta» U+E0000, guion blando, separadores U+2028/9, BOM fuera
  del inicio): casi nunca son legítimos. Los controles bidi son además el ataque *Trojan Source*, así que revisar código
  ajeno con el escáner es seguridad, no solo procedencia.
- **Ambiguos** (ZWJ/ZWNJ de emoji e idiomas no latinos, selectores de variación, espacios especiales): se informan y solo se
  quitan con `--strict`, porque pueden romper emoji o texto en persa, hindi, etc. Un `--strict` ciego sobre prosa no inglesa es un error.
- Última pasada sobre esta misma base (2026-11-21): 0 peligrosos; los ambiguos son selectores de emoji (U+FE0F) legítimos.
- Para que no dependa de la memoria: ponerlo como paso previo a `git push` (hook `pre-push`/`pre-commit` o job de CI que
  falle con salida 1). Receta de hook: `.git/hooks/pre-push` con `python3 -I /ruta/escanear-unicode-invisible.py .`.

## 3. Rastro del flujo de trabajo en el repositorio

Decidir **por proyecto** y anotarlo en el ADR/`docs/decisiones.md`:

- `CLAUDE.md`, `TESTING.md` y `.claude/` en el repo dicen abiertamente que se trabajó con Claude Code y un escáner de
  GitHub o una persona los verá. Si no deben verse: agregarlos al `.gitignore` **antes del primer commit** (si ya están
  versionados, `git rm --cached` los saca del árbol pero no de la historia; ver §4).
- Menciones en `README`, docs y comentarios («generado con Claude»): buscarlas con `git grep -niE "claude|anthropic"`
  y decidir una por una; algunas son legítimas (una integración real con la API de Anthropic).
- Cuidado con `.gitignore` y la regla de credenciales: `docs/credenciales-dev.txt` ya va ignorado (ver `~/.claude/CLAUDE.md`).

## 4. Proyecto ya desarrollado: cómo limpiarlo

Orden recomendado. **Los pasos 1 a 3 son seguros; el 4 reescribe la historia y requiere confirmación explícita.**

1. **Diagnóstico** (solo lectura):
   ```bash
   git log --all --format='%H %an <%ae>%n%B' | grep -niE "claude|anthropic|generated with|claude-session" | head
   git grep -niE "claude|anthropic" -- . ':!node_modules'
   python3 -I herramientas/escanear-unicode-invisible.py .
   ```
2. **Archivos actuales:** `--fix` del escáner con el árbol limpio; revisar con `git diff` que solo cambió lo invisible; commit
   (con la atribución ya vacía de §1). Sacar del árbol lo que se decidió en §3.
3. **Pull requests abiertos o ya fusionados en GitHub:** editar a mano la descripción para quitar el pie (esto no cambia el código).
4. **Historia (commits con el trailer):** hay que reescribirla con `git filter-repo`. Consecuencias que se explican al usuario *antes*:
   cambian **todos los hashes** desde el primer commit afectado; hay que hacer `push --force`; todo clon o rama ajena queda
   desalineado y debe re-clonarse; las firmas GPG se pierden; GitHub conserva los commits viejos accesibles por hash
   (y en forks) hasta que se pida su purga al soporte; la lista de «contribuidores» se corrige solo cuando desaparece el trailer.
   ```bash
   git clone --mirror ORIGEN respaldo-ANTES.git        # 1) respaldo completo, fuera del repo
   pip install git-filter-repo                          # 2) herramienta (no viene con git)
   git filter-repo --message-callback '
   import re
   pat = rb"(?im)^[ \t]*(?:co-authored-by:[^\n]*noreply@anthropic\.com[^\n]*|claude-session:[^\n]*|(?:\xf0\x9f\xa4\x96 )?generated with \[?claude code\]?[^\n]*)\r?\n?"
   out = re.sub(pat, b"", message)
   return re.sub(rb"\s+\Z", b"", out) + b"\n"
   '
   git log --all --format=%B | grep -ciE "anthropic|claude code"   # 3) debe dar 0
   ```
   La expresión conserva los `Co-authored-by` de **personas** y solo borra los de `noreply@anthropic.com`, el pie y el trailer de sesión.
   **Ejecutada de punta a punta el 2026-11-22 en Gestion-bots (Windows, git 2.53, git-filter-repo a40bce548d2c):** 18 trailers
   quitados, 24 commits conservados, árbol final idéntico (`HEAD^{tree}` igual antes y después). Detalles que aparecieron:
   - Instalación: `python -m pip install --user git-filter-repo` y se ejecuta como `python -m git_filter_repo` (no queda en el `PATH`).
   - El clon descartable de prueba desde una carpeta local debe ser `git clone --no-local …`; si no, filter-repo se niega («not a fresh clone»).
   - Sobre el repo real hace falta `--force`; los archivos ignorados (`.venv`, `node_modules`, `.env`) no se tocan.
   - Comprobar también que el árbol no cambió: `git rev-parse HEAD^{tree}` antes y después.
   - filter-repo borra el remoto `origin`: volver a agregarlo antes del `push --force`.
5. Después del `push --force`: avisar al equipo, y si el repo es público, considerar la purga de vistas en caché de GitHub.

## 5. Antes de cada `push` (lista corta)

- [ ] `git log -5 --format=%B` sin `Co-Authored-By` de Claude ni pie «Generated with».
- [ ] Escáner de Unicode invisible: salida 0.
- [ ] `git grep -niE "claude|anthropic"` revisado; archivos de flujo (`CLAUDE.md`, `.claude/`) tratados según §3.
- [ ] Descripción del PR sin pie de la herramienta.

## Por qué no se adoptó `guillaumemeyer/watermarks-remover`

Evaluado el 2026-11-21. Es un proyecto MIT de agosto de 2026 pensado para evasión de detectores de IA: un plugin con un hook
`PostToolUse` que ejecuta Python en cada escritura, un servicio HTTP/Docker, reescritura estadística de prosa y un módulo
`stealer/` que estima los «tokens verdes» de marcas tipo SynthID. Los 4 scripts de su skill `clean-user-facing-text`
(solo biblioteca estándar, sin red) se leyeron y no hacen nada sospechoso, pero el resto (`server.py`, `container_meta.py`,
Dockerfiles, dependencias opcionales) **no se auditó**. Lo que aporta de útil —quitar Unicode invisible— está cubierto por
el escáner de ~150 líneas de esta base, sin hook ni dependencias. Releer este apartado antes de reconsiderarlo: instalar un
plugin con hook de escritura es dar ejecución de código de terceros en cada archivo que se toca.
