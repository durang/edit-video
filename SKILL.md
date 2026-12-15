---
name: edit-video
description: Professional editing machine for video that ALREADY EXISTS, in levels — 1 Recorte (fast clean clips with captions and logo), 2 Editorial (studio typography, palette, details), 3 Estudio (advanced motion design with an approved proposal), 4 Director (proposed — generated inserts, 3D, music). Includes clipper to turn a long video (or a whole folder) into many short clips, ranked by a clipability rubric, with a thumbnail per clip and automatic face and active-speaker vertical reframing. Captions, cutting dead air, punch-in zooms, title cards, lower thirds, graphic overlays, pop-ups, music and SFX, 16:9 to 9:16 reframing, background removal, 3D objects, a named style (movie trailer, Vox explainer), or assembling several clips (for example shots generated with Seedance, Grok, Veo or Kling) into one finished MP4. Works in any agent that reads SKILL.md (Claude Code, OpenClaw, Hermes Agent, Codex, Cursor…) on top of the HyperFrames skills. Triggers on /edit-video, "edita mi video", "shotgun de estilo", "cambio de diseño", "explora direcciones", "sácame clips", "clips de esta entrevista", "los mejores momentos", "toda esta carpeta", "sigue al que habla", "miniaturas", "hazme un video desde cero", "dónde estamos editando", "where are we editing", "dónde se renderiza", "anima este audio", "promo de mi producto", "nivel 1/2/3", "nivel 3 intensidad 2", "cárgalo más de efectos", "recetario", "ponle subtítulos", "córtale los silencios", "hazlo vertical para Reels", "monta estos clips", "edit my video", "add captions", "cut the pauses", or a video file plus an edit request. Also builds narrated documentaries from a script plus archive footage (word timings from the TTS voice, the client's own render engine allowed, render on the machine the user picks). NOT for generating new footage from a text prompt, and NOT for re-filming one take from new camera angles.
metadata:
  version: 3.15.1
  author: Sergio Duran
  method: "Let Claude Edit Your Videos — @pauloshimas / The Creator Stack"
  engine: heygen-com/hyperframes
---

# /edit-video — la máquina de edición

> **Para el usuario:** `GUIA.md` dice qué pedir en cada nivel, con frases de ejemplo, comandos y qué
> se recibe. Cuando pida **"la guía"**, "¿qué puedo hacer?" o "¿cómo pido X?": corre
> `python3 SKILL_DIR/scripts/guia.py resumen` y dale ese resumen + el link a la guía completa
> (https://github.com/durang/edit-video/blob/main/GUIA.md); si pregunta algo concreto, responde desde GUIA.md.
> **Si un cambio toca lo que el usuario pide o recibe** (nivel, comando, herramienta, tiempos), actualiza
> `GUIA.md` en el mismo commit. `sync.sh push` regenera la guía rápida del README y la descripción del repo
> en GitHub desde GUIA.md (`scripts/guia.py`); nunca se editan a mano.

**Cuatro niveles, un solo skill.** El nivel decide el motor, la línea de diseño y la aprobación:

| Nivel | Qué es | Motor | Aprobación |
|---|---|---|---|
| **1 · Recorte** | Clips limpios: subtítulo, palabra activa, gancho, logo | `clipper/` (FFmpeg) | sale directo |
| **2 · Editorial** | Tipografía de estudio, paleta, caja en la palabra, rótulo, barra, grade | `clipper/` (FFmpeg) | sale directo |
| **3 · Estudio** | Motion design avanzado, **siempre**, en 3 intensidades: 1 Profesional · 2 Dinámico · 3 Extremo (`references/nivel-3.md` §0) | HyperFrames | **propuesta aprobada** antes |
| **4 · Director** *(propuesto)* | Lo del 3 + planos generados, 3D, música a la imagen | HyperFrames + Seedance/Higgsfield | tratamiento + animatic + cada inserto |

Detalle, comandos y quién puede correr cada uno: `references/niveles.md`.

**Otro video del mismo cliente** → su kit y su plantilla, sin preguntas. **Cambio de diseño, cliente
nuevo, o propuesta de nivel 3 sin concepto claro** → **shotgun de estilo**: 3 direcciones de verdad
distintas, cuadros de estilo reales sobre el metraje, el director elige en un tablero, y lo elegido
se vuelve la plantilla del cliente y alimenta su gusto. Detalle: `references/shotgun.md`. Si el usuario no dijo el
nivel, **una** pregunta: *"¿Nivel 1, 2 o 3? ¿O todos en 1–2 y los mejores en 3?"*

**Nivel 3 en tres intensidades** (tabla en `references/nivel-3.md` §0). Se pide *"nivel 3 ·
intensidad 2 · énfasis recortes"*; sin intensidad es la **1 · Profesional**. **2 · Dinámico** carga
más cambios, sonido y recortes; **3 · Extremo** es la de *"¿qué es eso?"* y exige una prueba animada
de 5–10 s aprobada antes. Efectos probados, con tiempos exactos: `references/recetario-3.md`; si el
director pide uno por su nombre, se construye con esa receta. Al cerrar un video de nivel 3, lo
nuevo que funcionó se añade como receta.

**Tiempos reales, siempre.** Antes de lanzar un trabajo: `python3 scripts/tiempos.py estimar --nivel N
--intensidad I --tipo nuevo|largo|subida|ronda|detalles --duracion S` y se le dice al director *"estimado
X–Y min; referencias: …"* (los 2–3 trabajos parecidos más recientes, con lo que tardaron). Si pregunta
cómo va: `tiempos.py avance --log <stream-json del constructor> …` (fase, %, hora estimada de fin).
Al terminar: `tiempos.py registrar …` (clipper registra solo). Sin historia parecida se dice que es la
primera vez y se registra.

Tú (el agente) no reproduces video. Así que antes de editar nada te das **oídos** (transcripción
con el tiempo de cada palabra) y **ojos** (fotogramas). Con eso planeas el montaje, lo enseñas,
esperas el OK, y le pasas la construcción a los skills de **HyperFrames**, que escriben el video
como una página web y lo renderizan en MP4.

**Cada efecto se ancla a una PALABRA, no a un segundo.** Eso es lo que hace que parezca hecho a mano.

Este skill **no reimplementa HyperFrames**: pone el método, las reglas y el idioma, y enruta.

---

## Paso 0 · ¿Editar o crear?

| El usuario tiene… | Qué hacer |
|---|---|
| Un video grabado, o clips ya generados | **Seguir aquí** |
| Solo una idea, un guion o un audio, **sin filmar** — y lo quiere animado (tipografía, formas, datos, collage) | **Desde cero** (`GUIA.md` §5): beat sheet → **OK** → 2–3 cuadros → HyperFrames (`/motion-graphics`, `/faceless-explainer`, `/product-launch-video`, `/music-to-video`, `/general-video`) → `.mp4` + `.html`. Con audio, cada animación se ancla a la palabra. Pide solo duración y formato |
| Solo una idea y quiere **escenas filmadas** que no existen (personas, lugares) | Se generan primero (Seedance, Grok, Veo, Kling…) y el montaje entra al final. Ver `references/pipeline.md` |
| **Un video largo** (entrevista, podcast, charla) → **varios clips cortos** | `clipper/` (viene dentro): niveles 1–2 en volumen; los mejores en nivel 3 → propuesta, OK, y se construyen aquí. Los candidatos salen con la **rúbrica de clipeabilidad** (`references/clipeabilidad.md`): el agente los lee, ajusta y propone; decide el humano. Cada clip sale con su miniatura. Ver `references/niveles.md` y `references/clipper.md` |
| **Una carpeta de grabaciones** | `clipper.py lote <carpeta>` → propuesta por video → **OK** → `lote <carpeta> --render` |
| Entrevista horizontal que va a vertical | `--fit auto`: sigue la cara y al hablante activo (MediaPipe en entorno aislado; sin él, `blur`) |
| Un video corto que quiere **nivel 3** | Propuesta según `references/nivel-3.md` → **PARADA** → Pasos 3–9 |
| Un **guion** + **material de archivo** (dominio público, CC, propio) + **narración** (grabada o TTS) → pieza larga 16:9 y Shorts | **Documental narrado** (`references/documental.md`): guion → fuentes y licencias → voz → beat sheet → **OK** → construir con el kit del cliente (HyperFrames o su motor propio) → QA |

Si no está claro, **una** pregunta de una línea.

## Paso 1 · Todo instalado — el skill se instala lo que le falta

`SKILL_DIR` es la carpeta donde está este `SKILL.md`. Normalmente una de estas:
`~/.agents/skills/edit-video` · `~/.claude/skills/edit-video` · `~/.openclaw/skills/edit-video` ·
`~/.hermes/skills/edit-video`. Si no la sabes: `ls -d ~/.*/skills/edit-video ~/.agents/skills/edit-video`.

```bash
bash SKILL_DIR/scripts/check.sh
```

- **Sale en verde** → sigue al Paso 2.
- **Falta algo** → corre `bash SKILL_DIR/scripts/setup.sh`. **Sin `--yes` no instala nada**: solo
  imprime el plan exacto (qué falta y con qué comando) y sale con código 2. **Enséñale ese plan al
  usuario tal cual, pide permiso**, y con su sí vuelve a correr `bash SKILL_DIR/scripts/setup.sh --yes`.
  Instala FFmpeg, Node, whisper-cpp, los skills de HyperFrames en este agente y el modelo de Whisper
  multilingüe, y termina con `check.sh`.
- **Nunca instales sin permiso. Nunca trabajes alrededor de lo que falta.**

Una vez en verde, no se vuelve a instalar: las siguientes sesiones pasan directo.

**Versión al día.** El repo cambia seguido. `check.sh` compara la versión instalada con la de GitHub;
si hay una nueva, **díselo al usuario** con lo que cambió (CHANGELOG) y actualiza con su permiso
(`npx skills update edit-video -g -y`) antes de empezar. Mejoras que sirvan a todos y no seas el dueño
del repo: issue o PR (`CONTRIBUTING.md`).

## Paso 1b · ¿Dónde se renderiza? — una pregunta, se recuerda

Antes de construir nada, busca `render:` en el `AGENTS.md` del proyecto → en el `CLIENTE.md` del
cliente → en `~/.config/edit-video/config` (`EDIT_VIDEO_RENDER`). Si no está en ninguno, pregunta **una**
vez y guárdalo en el `CLIENTE.md` (o en el `AGENTS.md` si no hay cliente):

> ¿Dónde lo renderizo?
> 1) **Servidor / VM del agente**: rápido, pero gasta la cuota del agente y una VM puede borrar archivos grandes
> 2) **Tu computadora**: gratis; tiene que estar prendida
> 3) **Tu computadora con disco externo**: todo, incluidos temporales y cachés, en el disco
> (Se guarda para este cliente; se cambia diciendo "esta vez en la 2".)

`render: vm | local | local-externo`; con la 3, además `disco_externo: /Volumes/<DISCO>` y `carpeta_videos`
dentro del disco. **Con la 3, antes de cada render** (si algo falla: PARA y avisa; nunca caigas al disco interno):
`bash SKILL_DIR/scripts/destino.sh check <carpeta_del_proyecto>` — disco montado y escribible, espacio
suficiente, y te da los `export` de `TMPDIR`, npm, rembg y caches para que nada caiga en el disco interno.
**"¿Dónde estamos editando?"** — al dar de alta o pedir una marca, al empezar un proyecto nuevo, o cuando el
usuario lo pregunte ("¿dónde estamos editando?", "where are we editing?", "¿dónde se renderiza?"…):
`bash SKILL_DIR/scripts/destino.sh estado <cliente|carpeta_proyecto>` → enséñale la tarjeta tal cual (modo de
render, máquina, ruta del proyecto y de entregas, espacio libre, máquina y disco conectados — comprobado en vivo)
y pregunta **"¿Cambio algo?"** con opciones de un toque: **mantener · cambiar a VM · cambiar a computadora ·
cambiar disco externo o ruta** (si el entorno tiene botones/widget de opciones, úsalo). Para cambiar, nunca a mano:
`bash SKILL_DIR/scripts/destino.sh set <cliente|carpeta_proyecto> <vm|local|externo> [ruta]` — lo guarda en el
`CLIENTE.md` del repo privado (commit + push) o en el `AGENTS.md` del proyecto, y vuelve a enseñar la tarjeta.

Si el agente que orquesta no es la máquina que renderiza, le pasa el trabajo con **`PEDIDO.md`**
(`references/pedido.md`); si esa máquina no está conectada: **no se renderiza en otro lado ni se borra nada**,
se espera y se reintenta. Detalle: `references/donde-renderizar.md`.

## Paso 2 · Reglas del proyecto — onboarding la primera vez

Busca en la carpeta del video un `AGENTS.md` (o `CLAUDE.md`) con una sección `## edit-video`.

- **Si existe**, léela y aplícala en todo: idioma, nombres, colores, tipografías, safe zone, ritmo.
- **Si no existe**, haz el onboarding de `references/onboarding.md`: seis preguntas cortas, y
  escribe el archivo de reglas desde `templates/AGENTS.md.template`. Una sola vez; las siguientes
  sesiones ya lo encuentran.

**Cliente y aprendizaje.** Antes de seguir:

```bash
bash SKILL_DIR/scripts/sync.sh pull      # lo último de edit-video y del área de clientes
```

Si el video es de un cliente (`cliente: <slug>` en el `AGENTS.md`, o el usuario lo nombra), lee su
carpeta del área privada **antes del beat sheet**: `CLIENTE.md`, `APRENDIZAJES.md`, `kit/`. Sus reglas
mandan sobre los valores por defecto, y se parte de su `kit/plantilla.html` si existe. Cliente nuevo:
`sync.sh new-client <slug>`. Sin área de clientes instalada, dilo en una línea y sigue.
Detalle: `references/aprendizaje.md`.

### Dónde viven los videos — regla fija

- **Nunca dentro de un repositorio de código** (pesa en git, se sube a GitHub, frena los deploys). En el
  repo de una marca solo va una línea que dice dónde están sus videos.
- Cada marca tiene **su carpeta de videos**, escrita en su `CLIENTE.md` como `carpeta_videos:`. Por
  defecto: `~/Desktop/IA VIDEO/<Marca>/`; con `render: local-externo`, **dentro del disco externo**
  (p. ej. `/Volumes/<DISCO>/<ruta>/<Marca>/`), nunca en el disco interno. Dentro:
  - `FINALES/` — solo lo listo para subir, con nombres claros (`<Marca>-<pieza>-<formato>.mp4`).
  - `<AAAA-MM> <proyecto>/` — el proyecto de edición: clips, transcripciones, versiones, entregas.
- Si el `CLIENTE.md` no tiene `carpeta_videos`, se pregunta **una vez** y se guarda ahí.
- Al cerrar una versión, las carpetas de trabajo de versiones superadas (renders, frames, `reel_vN`
  viejos) se borran; se quedan los MP4 finales. El disco se llena rápido.

## Paso 3 · Oídos y ojos

```bash
bash <SKILL_DIR>/scripts/ingest.sh TOMA.mp4          # detecta el idioma (o pásalo: es, en, pt…)
```

Deja en `TOMA.edit/`: `metadata.json`, `transcript.json` (palabras con `start`/`end`),
`transcript.txt` legible con tiempos, y `frames/` (2 fps si dura ≤10 s, 1 fps si más).

- **Idioma**: sin argumento lo detecta con 30 s de audio. Si lo pasas y el audio dice otra cosa,
  **se detiene** (código 3): repite con el idioma que dice. Nunca el modelo `small.en` por defecto de
  HyperFrames si no es inglés — el español sale destrozado.
- **Diccionario permanente**: antes de que nadie lea nada, aplica las correcciones guardadas (global →
  cliente → proyecto), incluidas las de varias palabras ("near Turing" → "nearshoring") a nivel de
  palabra. Revisa `diccionario.log` y los nombres propios que falten. **Cada corrección nueva se
  guarda**, para que no vuelva a pasar:
  `python3 SKILL_DIR/scripts/diccionario.py agregar "Columbia" "Colombia" --cliente <slug>`
  (marcas y nombres del cliente → `--cliente`; términos generales → sin opción).
- **Lee TODOS los frames junto con las palabras.** Luego cuéntale al usuario, breve: qué dice,
  cuándo, qué hay en el plano, dónde están la cara, las manos y los huecos libres.

## Paso 4 · Beat sheet, y PARADA

```
| inicio | fin | palabras exactas | qué aparece en pantalla | dónde | sonido |
```

Declara formato (9:16 / 16:9 / 1:1 / 4:5), safe zone y duración estimada.
**Espera el OK explícito. No construyas nada antes.** Cambiar en papel es gratis.

## Paso 5 · Rough cut

Fuera las pausas de más de 0.3 s y las respiraciones, **nunca dentro de una palabra**, con un beat
corto antes de cada remate. Reporta la duración nueva. Efectos, después.

## Paso 6 · Construir — enrutar al skill de HyperFrames

| Lo que se pide | Skill |
|---|---|
| Subtítulos, sin tocar el metraje | `/embedded-captions` |
| Tarjetas encima: títulos, rótulos, datos, citas, panel lateral, PiP | `/talking-head-recut` |
| Varios clips, reel, sizzle, remix, montaje libre | `/general-video` |
| Pieza corta de motion: logo, contador, mapa, titular animado | `/motion-graphics` |
| Música, ducking, fades, efectos de audio | `/hyperframes-audio` |
| Recorte de fondo, TTS, SFX, música, imágenes | `/media-use` |
| No está claro | `/hyperframes` — la puerta de entrada de HyperFrames |

> **Motor propio del cliente.** Si `clients/<slug>/kit/motor/README.md` existe, se construye con ese motor
> (su README dice comandos, dependencias y workers) en lugar de HyperFrames. Beat sheet, anclaje a la palabra,
> QA y aprendizaje no cambian. `bash SKILL_DIR/scripts/check.sh --motor <kit/motor>` valida sus dependencias.

Al skill de HyperFrames le pasas: **el beat sheet aprobado, el `transcript.json` corregido, las
reglas del proyecto y el formato**. Él construye; tú vigilas que se cumpla cada regla.
Detalle: `references/routing.md`.

## Paso 7 · Preview, notas, verificar, render

```bash
npx hyperframes preview                 # el usuario lo mira en su navegador
npx hyperframes snapshot                # TÚ miras el frame antes de decir "listo"
npx hyperframes render -o final.mp4     # render local
npx hyperframes cloud render            # o en la nube de HeyGen (créditos, requiere auth login)
```

Notas del usuario: una por línea, con el tiempo. Aplica, haz snapshot del frame afectado,
míralo, y vuelve a enseñar. Guarda `v1`, `v2`, `v3`… antes de cada ronda.

## Paso 8 · Revisor final — obligatorio

El que construye no aprueba. Antes de decir "listo", revisa **el MP4 renderizado entero**:

```bash
bash SKILL_DIR/scripts/qa.sh final.mp4 2  <tiempos clave: transiciones, entradas grandes, cierre>
```

Mira **todas** las hojas de contacto (un cuadro cada 0.5 s) y los cuadros a tamaño completo con la
checklist de `references/qa.md`: ninguna palabra partida o cortada, nada sobre la cara, nada fuera de
la safe zone, nada ilegible en el teléfono, nada del original asomando, coherencia de movimiento.
Si el entorno permite subagentes, que la revisión la haga **otro agente** que solo vea el video.
Cada defecto: anotar en `SNAPSHOTS.md`, arreglar, re-renderizar, **re-revisar entero**.

**Modo muestreo** (`qa: muestreo` en el `CLIENTE.md`, o piezas de más de 3 min): mismo estándar, menos ojos
de modelo — alarmas de `qa.sh` en 0, subtítulos N/N **por código**, hojas a 0.5 fps + cuadros completos solo
en los tiempos clave, **una sola pasada** de arreglos. Lo corre la máquina que renderiza. `qa.md` §1b.

## Paso 9 · Aprender — obligatorio al entregar

Con el video entregado, clasifica cada aprendizaje (notas del director, defectos cazados, lo que
funcionó) con una pregunta: **¿serviría en un video de otro cliente?**

- **Sí** → `edit-video` (este repo): la referencia que toque + `CHANGELOG.md` + versión. Generalizado,
  **sin nada del cliente**.
- **No** → `edit-video-clients/clients/<slug>/`: `CLIENTE.md`, `APRENDIZAJES.md`, `HISTORIAL.md`, `kit/`.

```bash
bash SKILL_DIR/scripts/sync.sh push "resumen en una línea"
```

Sube los dos repos; un guardia bloquea el público si se cuela algo privado. Reporta en una línea qué
fue a cada sitio. Procedimiento completo: `references/aprendizaje.md`.

**Retro (sin buscar en internet), tres líneas:** ¿qué corrigió el director? ¿qué cazó el revisor que
el constructor no vio? ¿qué no pudimos hacer o salió peor de lo querido? Lo tercero, si no tiene
arreglo hoy, va a `LIMITACIONES.md`: es lo que el **radar quincenal** (días 1 y 15) vigila. Se busca en internet
durante un trabajo **solo** con razón (fallo desconocido, defecto repetido, pedido que no sabemos
hacer). Detalle: `references/mejora-continua.md`.

---

## Reglas duras

1. **Beat sheet antes de construir.** Siempre.
2. **Rough cut primero, efectos después.**
3. **Nunca cortar dentro de una palabra.**
4. **El idioma se detecta o se verifica** antes de transcribir. Nunca el modelo `.en` por defecto si no es inglés.
5. **Nombres propios corregidos**, y cada corrección nueva **al diccionario**: el mismo error no se corrige dos veces.
6. **Safe zone** según formato: en 9:16 nada de texto en el 20% inferior ni pegado al borde derecho (botones de la app); en 16:9 de YouTube, nada importante en el 10% inferior (barra del reproductor), esquina de la marca de agua libre, y los últimos 5–20 s con hueco para la pantalla final.
7. **Una nota = un cambio**, con el tiempo. Qué, dónde, cuándo — nunca cómo.
8. **Versionar** antes de cada ronda.
9. **Revisor final antes de decir "listo"** (Paso 8): el MP4 entero, cuadro cada 0.5 s (o modo muestreo §1b de `qa.md`). Decir "listo" sin haberlo revisado es mentir.
10. **La voz de una persona nunca se sustituye ni se re-sintetiza.** Si el `CLIENTE.md` declara `voz: tts <proveedor/voz>`, esa narración sintética ES la voz del canal y se usa tal cual.
11. **Máximo un zoom cada cinco segundos.** Lo raro es lo que impacta.
12. **El director es el usuario.** El gusto no se delega.
13. **Cada entrega deja aprendizaje** (Paso 9): lo general al público, lo del cliente al privado. Nunca datos de un cliente en `edit-video`.
14. **Imágenes fijas: orden de respaldo, nunca quedarse sin imágenes.** (1) El generador conectado (revisar saldo antes; tope por pieza en `CREDITS.md`) → (2) el respaldo que el usuario haya aprobado (cuál y cómo, en sus reglas privadas: `edit-video-clients/REGLAS-PRIVADAS.md` o el `CLIENTE.md`) → (3) si todo falla, seguir buscando cómo resolverlo. Nunca escribir, guardar ni imprimir contraseñas o llaves. El origen de cada imagen va en `CREDITS.md`.
15. **Animación de personajes y detalles dentro de una ilustración: un generador de imagen a video (p. ej. Grok Imagine), nunca imagen fija. Motion graphics y cámara: HyperFrames/GSAP.** El generador anima lo que vive dentro de la pintura (gestos, respiración, manos, pelo, objetos); texto, tarjetas, contadores, cámara, transiciones y UI van en código. Las imágenes de partida van en el estilo aprobado del cliente, con sus referencias y en el formato de la pieza. Si la herramienta está ocupada, otra instancia u otro agente con acceso; nunca se omite.
16. **Nunca se renderiza donde el usuario no eligió** (Paso 1b), y nunca se borra trabajo que no esté copiado y verificado en su destino.

## Dónde corre

**Donde corre el agente.** Necesita el disco con los videos, Node, FFmpeg y whisper-cpp.

- Agente en tu ordenador (Claude Code, OpenClaw o Hermes en tu Mac) → **el ordenador tiene que
  estar prendido**.
- Agente en un servidor (OpenClaw o Hermes en un VPS, hablándole por Telegram o WhatsApp) → corre
  en el servidor; **tu ordenador puede estar apagado**. `setup.sh` funciona igual en Linux.
- El render pesado puede irse a la nube de HeyGen con `npx hyperframes cloud render` (solo si el usuario lo elige).
- **Orquestador + renderizador** (p. ej. un agente en la nube que prepara guion, voz y clips, y Claude Code en la
  computadora del usuario que edita, renderiza y revisa): el primero escribe `PEDIDO.md` en la carpeta del
  proyecto y el segundo lo ejecuta y actualiza `ESTADO.md` (`references/pedido.md`). Así el trabajo pesado gasta
  la cuota de la máquina elegida, no la del orquestador.
- Un chat sin terminal ni disco (una app de chat en la nube) no puede correrlo.

## Referencias

| Archivo | Cuándo |
|---|---|
| `scripts/guia.py` | Resumen de la guía (`resumen`), bloque del README y descripción de GitHub desde GUIA.md (`todo`, `check`) |
| `GUIA.md` | **Guía de uso**: cada nivel y herramienta con descripción → cómo se pide (ejemplos) → qué recibes, tiempo y comando; desde cero; notas de corrección |
| `references/onboarding.md` | Primera vez en una carpeta: las seis preguntas |
| `references/donde-renderizar.md` · `scripts/destino.sh` | **Dónde se renderiza** (VM / computadora / computadora + disco externo), checks de disco y espacio, temporales y cachés al destino, plan B |
| `references/pedido.md` · `templates/PEDIDO.md.template` · `templates/ESTADO.md.template` | **Pasar trabajo** de un agente orquestador a la máquina que renderiza |
| `references/documental.md` | **Documental narrado**: guion + archivo + voz (TTS con tiempos por palabra), pieza larga 16:9 y Shorts, motor propio del cliente |
| `references/setup.md` | Instalación en cualquier agente |
| `references/routing.md` | Qué skill de HyperFrames construye cada cosa |
| `references/pipeline.md` | Combinar con modelos generativos: generar → montar |
| `references/film-it-right.md` | **Antes de grabar** |
| `references/prompts.md` | Pedidos listos, de diario y para lucirse |
| `references/styles.md` | Copiar un estilo |
| `references/motion-design.md` | **Nivel estudio**: sistema de coherencia, mapas, palabras detrás de la persona, cierre con personaje, diseño sonoro |
| `references/mejora-continua.md` | **Cuándo se investiga**: retro por video, búsqueda dirigida, radar quincenal (días 1 y 15) con revisión profunda de los niveles 2 y 3 |
| `LIMITACIONES.md` · `references/radar.md` | Lo que aún no sale bien (lo vigila el radar) · bitácora de cada radar |
| `references/shotgun.md` | **Cambiar el diseño**: direcciones, cuadros de estilo, tablero, memoria de gusto |
| `references/niveles.md` | **Los niveles**: motor, línea de diseño, comandos, aprobación |
| `references/nivel-3.md` | **Contrato del nivel 3** (siempre avanzado), tiempos, técnicas de HyperFrames, lo que ya no se hace |
| `references/recetario-3.md` | **Recetario del nivel 3**: efectos probados con tiempos exactos (R1 cierre congelado con recorte · R2 palabra detrás · R3 subtítulos de palabra activa · R4 carrusel de fichas con datos reales · R5 el logo como cerradura · R6 cierre de marca con catálogo en tiras · R7 música de dominio público sintetizada) y ejemplos por probar |
| `references/logo-motion-tejido.md` | **Logo motion "Tejido"**: isotipo segmentado en piezas → tejido → snap con brillo → crossfade al logo real → wordmark → tagline → destejido → cierre "powered by"; lockup validado contra el PNG original |
| `scripts/tiempos.py` | Tiempos reales: estimar con trabajos parecidos (`--tipo largo` para piezas > 3 min), avance en %, registrar al terminar |
| `scripts/subcov.py` | Subtítulos N/N por código: cada palabra dicha contra lo que el motor pinta (QA modo muestreo) |
| `scripts/onset.py` | Tiempos por palabra pegados a la voz real (inicio al golpe de voz, finales recortados sobre silencio) antes de armar subtítulos |
| `references/nivel-4.md` | Nivel 4 · Director (propuesto) |
| `references/pintado-a-mano.md` | **Película con personaje pintado** (gouache + crayón, nivel 4): hoja de modelo, una base por plano, animar editando la pintura, fijar dibujos, hoja de exposición, intercalados, prompts exactos, costos, trampas y revisor |
| `scripts/pintado/` | `composite_frames.py` (fijar dibujos), `flow_inbetween.py` (intercalados), `exposure_sheet.js` (hoja de exposición + boil) |
| `clipper/` | Motor de los niveles 1–2 y del corte del 3 (`clipper.py`, `studio.py`, plantillas, fuentes) |
| `references/clipper.md` | Video largo → muchos clips: cuándo clipper, cuándo aquí, y juntos; lote, miniaturas y `--fit auto` |
| `references/clipeabilidad.md` | **Qué momento merece ser clip**: rúbrica 0–10 (gancho, dato, remate, autonomía, emoción) y lo que el agente hace encima |
| `references/aprendizaje.md` | **Los dos repos**: área de clientes, qué va a cada uno, `sync.sh` |
| `references/qa.md` | **Revisor final**: la checklist que decide si se entrega |
| `references/troubleshooting.md` | Defecto → arreglo |
| `scripts/check.sh` · `scripts/setup.sh` · `scripts/ingest.sh` · `scripts/qa.sh` | Comprobar · auto-instalar · oídos y ojos · revisor final |
| `templates/AGENTS.md.template` | Reglas del proyecto del usuario |
