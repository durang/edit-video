# Defecto → arreglo

Describe qué ves y cuándo, o pega el error.

| Síntoma | Arreglo |
|---|---|
| **Nombres mal escritos** | Dar los nombres y marcas en el primer prompt. Corrige la transcripción **y** los subtítulos |
| **El texto queda tapado por los botones de la app** | Declarar la safe zone: nada en el 20% inferior ni pegado al borde derecho |
| **El efecto llega tarde** | Nombrar **la palabra** en la que debe empezar. El agente tiene el tiempo exacto de cada una |
| **Dice que está hecho pero se ve mal** | `snapshot el frame en 0:07 y revísalo tú mismo`. Entonces ve lo que ves tú |
| **El preview o el render fallan** | `npx hyperframes doctor`, y pegarle el error |
| **Un cambio rompió algo** | Guardar versión antes de cada ronda (v1, v2...) y volver atrás |
| **Los subtítulos van demasiado rápido** | `De 0:12 a 0:14 los subtítulos van muy rápido. Muestra dos palabras a la vez` |
| **El recorte tiene bordes blandos** | Movimiento demasiado rápido o poca separación de la pared. Se vuelve a grabar, no se arregla en montaje |
| **Video negro dentro de un recuadro** (el render sale negro pero el preview se ve bien) | Pre-render 1:1: FFmpeg saca `box.mp4` con lo que se ve en el recuadro, a su tamaño exacto; `<video>` sin transform ni clip-path. Grade con FFmpeg, no con CSS. Worker, GPU, caché o render por tramos **no** lo arreglan (probado) |
| **Rectángulo o astilla al final de un `clip-path` que se cierra a un punto** | Desvanecer la capa (opacity → 0) **durante** el cierre, empezando casi a la vez; nunca dejar que el inset llegue a 0 × 0 visible |
| **El clean plate no existe** | Los efectos de capas no se pueden hacer. Se graban 2 s de sala vacía y se repite |

## Hábitos que evitan casi todo

- **Un cambio por mensaje.**
- **Siempre con el tiempo:** "en 0:07".
- **Decir qué se quiere ver, no cómo programarlo.**
- **Aprobar el plan antes de construir.**

## Atajos

- Rough cut primero, efectos después.
- Previsualizar secciones cortas antes de un render completo.
- Las reglas de estilo (tipografías, colores, safe zone) en un `CLAUDE.md` en la carpeta.
  El agente lo lee cada vez.
- Cuando un efecto funcione, pedir que lo guarde como plantilla.

## Racionalizaciones que hay que rechazar

| Pensamiento | Realidad |
|---|---|
| "Lo construyo y ya lo enseño luego" | El beat sheet es más barato que un render. Siempre |
| "Está hecho, seguro que se ve bien" | Si no has mirado el frame, no lo sabes. Snapshot y mirar |
| "Le meto un efecto más y queda mejor" | Más de un zoom cada cinco segundos cansa. Lo raro es lo que impacta |
| "Grabo y ya veré si hace falta el clean plate" | Sin él, la mitad de los efectos buenos quedan fuera |

## Aprendido en piezas reales (2026-10-03)

| Defecto | Arreglo |
|---|---|
| Whisper pone tiempos falsos al inicio gritado o susurrado (dice que una palabra empieza en 0.0 s y el audio está mudo hasta 1.2 s) | Antes de cortar o subtitular, mirar la envolvente de 50 ms: `ffmpeg -ss A -t D -i toma.mp4 -vn -af "aresample=16000,asetnsamples=800,astats=metadata=1:reset=1,ametadata=print:key=lavfi.astats.Overall.RMS_level:file=-" -f null -` — los valles (< −35 dB) son los límites reales |
| Un clip de nivel raíz de HyperFrames aparece pegado arriba a la izquierda | El runtime fuerza `top:0; left:0` en los hijos directos con `data-start`: posicionarlos con `margin`, no con `top`/`left` |
| Tras pasar escenas a sub-composiciones, en el snapshot desaparecen TODOS los textos | Una llamada del script principal a una función que se movió al sub-archivo lanza un error y la línea de tiempo principal nunca se registra. Snapshot después de cada cambio estructural |
| El subtítulo tapa el elemento protagonista del plano (el círculo rojo en la pantalla de un teléfono) | Mover la franja de subtítulos durante ese plano a la zona libre (arriba, bajo la pastilla); nunca encima del protagonista |
| `"dwell"`/`fromTo` repetidos sobre el mismo elemento sin línea base (`gsap_repeated_fromto_without_baseline`) | `immediateRender: false` en todos menos el primero |

## Versión de HyperFrames (radar 2026-10-15)

Los arreglos del motor solo llegan si el proyecto usa una versión que los tenga. **Un proyecto creado con
HyperFrames fija `hyperframes@<versión>` en los scripts de su `package.json`** y esa versión no sube sola ni
avisa (skill `hyperframes-studio`). Antes de renderizar un proyecto retomado:
`grep -o 'hyperframes@[0-9.]*' package.json`.

| Defecto | Arreglo |
|---|---|
| **Franja negra de 8 px en el borde derecho** de un MP4 de 1080 de ancho (no la caza la alarma de NEGRO: es < 1 % del cuadro) | Bug de HyperFrames < 0.8.155 con FFmpeg 7.1/8.0 cuando el ancho es múltiplo de 16 + 8 (heygen-com/hyperframes#5559). Re-renderizar con ≥ 0.8.155. `qa.sh` avisa (`⚠ BORDE DERECHO NEGRO`) |
| **Grabación de pantalla que se congela a medio render** (un cuadro se queda y los demás se pierden), con FFmpeg 8 o posterior | Video de frecuencia variable (VFR): FFmpeg 8 respeta la duración de cada cuadro. Arreglado en HyperFrames 0.8.156 (#5572). Con una versión fijada más vieja, pasar el clip a frecuencia constante antes: `ffmpeg -i in.mp4 -fps_mode cfr -r 30 -c:v libx264 -crf 14 -c:a copy cfr.mp4`. Cómo saber si es VFR: `ffprobe -v error -select_streams v:0 -show_entries stream=r_frame_rate,avg_frame_rate -of csv=p=0 in.mp4` — si los dos números no coinciden, lo es (probado: `30/1,600/59` → tras convertir `30/1,30/1`) |

### Radar 2026-11-01 (HyperFrames 0.8.162 → 0.8.226; según sus notas de versión, sin probar aquí)

| Defecto | Arreglo |
|---|---|
| **Tirón periódico en el render** (el fondo cambia de zoom/encuadre en 3 de cada 8 cuadros durante ~1 s) o **salto en el primer cuadro de un tramo**, y el preview se ve limpio | Render con varios workers (o por tramos) donde dos tweens escriben la misma propiedad a la vez (p. ej. un punch-in que sigue corriendo cuando un corte hace `set` del zoom). Arreglado en **0.8.216** (#6707). Con una versión fijada más vieja: render con 1 worker (el render en orden siempre fue correcto) o que los tweens del mismo elemento no se pisen. Las hojas a 0.5 s no lo ven: cuadro a cuadro en esos tramos (`qa.md`) |
| **Snapshot negro** de un clip que en el preview sí se ve | Antes de **0.8.197** el snapshot guardaba un cuadro negro en silencio cuando no podía leer el clip (#6274); desde 0.8.212 avisa si un video en pantalla no tiene fuente (#6656). Con versión vieja: un snapshot negro puede ser un fallo de lectura, no del render → comprobar con `ffprobe` el archivo del clip antes de rehacer nada |
| **Clip con grade sale en blanco** en una GPU real (no en el headless) | Arreglado en **0.8.211** (#6615) |
| **Español transcrito en inglés** por `hyperframes transcribe` | Con Parakeet instalado y HyperFrames < **0.8.177**, `-l es` podía correr Parakeet (elige su idioma solo) y devolver inglés; desde 0.8.177 un idioma no inglés va a whisper si está instalado (#5892). Revisar el `transcribe.log` de `ingest.sh` y leer las primeras líneas del `transcript.txt` antes de seguir |
| Re-renderizar **solo un tramo** (QA de una sola pasada, `qa.md` §1b) | Desde **0.8.222**: `npx hyperframes render --start A --end B -o tramo.mp4` saca ese tramo como su propio MP4 (#6834). Con < 0.8.216 un tramo que empieza dentro de dos tweens solapados salta en su primer cuadro (fila de arriba) |

### Radar 2026-11-15 (HyperFrames 0.8.226 → 0.9.52; según sus notas de versión, sin probar aquí)

**0.9 no cambia el render local.** Lo único que rompe la 0.9.0 es el render distribuido en AWS Lambda / Cloud Run
(protocolo Plan v1 fuera, #6970). Desde **0.9.9** el CLI instalado ya no se actualiza solo de una 0.x menor a otra
(0.8 → 0.9) e instala los skills de su misma versión; `npx hyperframes update --check` (≥ 0.9.11) dice si el CLI o
los skills están viejos. `ingest.sh` y `check.sh` usan `npx -y hyperframes` → bajan la última; los proyectos
siguen en la versión fijada en su `package.json`.

| Defecto | Arreglo |
|---|---|
| **Una voz o música se oye dos veces** (eco/doblada) en el export, y en el preview suena bien | El archivo tiene **espacio o acento** en el nombre (`voz final.wav`, `canción.mp3`): antes de **0.9.47** se mezclaba dos veces (#7747). Medios del proyecto con nombres ASCII sin espacios (`voz-final.wav`). Buscarlos: `LC_ALL=C find . -type f ! -name '._*' -not -path './node_modules/*' \( -name '* *' -o -name "*[! -~]*" \)` en la carpeta del proyecto (vacío = bien; probado). En la nube, los acentos guardados por macOS (NFD) no se encontraban antes de 0.9.26 |
| **Algo sale en blanco o distinto en el render** y en el preview se ve bien, justo donde un `set` (o un corte) interrumpe un tween que sigue corriendo en el mismo elemento | Arreglado en **0.9.19–0.9.20** para cualquier número de workers (#7318, #7231; sigue a #6707 de 0.8.216). Desde **0.9.7** el lint `overlapping_gsap_tweens` también marca ese `set` → `npx hyperframes check` antes de renderizar y leer sus avisos de lint. Con versión vieja: que los tweens y `set` del mismo elemento y propiedad no se pisen |
| **Á, é, ñ en otra letra o en otro peso** que el resto de la palabra (fuente empaquetada) | Desde **0.9.20** las letras latinas acentuadas se dibujan con la familia y los pesos empaquetados (#7299). Con versión vieja: snapshot de un rótulo con acentos y mirarlo a tamaño completo |
| **Snapshot negro** (ver fila de 0.8.197) | Desde **0.9.4** el snapshot **falla** si no puede leer el cuadro de un video en pantalla (#7011), en vez de terminar en negro: un snapshot que falla ahí es un problema de lectura del clip, no de la composición |
| **El render baja el volumen de toda la mezcla** por un solo pico | Desde **0.8.228** solo limita los picos y **avisa** si tuvo que bajar toda la mezcla (#6940, #6938). Si avisa: los SFX van demasiado altos (≤ −16 dBFS, `motion-design.md` §7). El master a −14 LUFS se sigue haciendo con FFmpeg (`qa.md`) |
| **Render largo que llena el disco** (metraje 4K en una pieza 1080p, máquina de 8 GB o disco externo justo) | Desde **0.9.40** el render local extrae cada video al tamaño en que se ve; con captura por tramos, `HF_VIDEO_FRAME_WINDOW=true` (≥ 0.9.17) extrae solo los cuadros de cada tramo y los borra al acabarlo. Desde **0.9.13** un render que se atasca cargando reintenta con menos workers en vez de colgarse |
| Texto fuera de la safe zone de 9:16 | Desde **0.9.44** `npx hyperframes check` avisa (`outside_safe_zone`, no falla) del texto —subtítulos incluidos— fuera de las zonas seguras de TikTok, Reels y Shorts (#7680); `--safe-zone tiktok\|reels\|shorts\|standard\|off`. No sustituye la regla dura 6 ni la revisión: la complementa (L8) |

### Radar 2026-12-15 (HyperFrames 0.9.52 → 0.10.46; según sus notas de versión, sin probar aquí)

**0.10.0 (30-nov) exige Node ≥ 22.19** (`engines: node >=22.19.0`, #9088). `ingest.sh` y `check.sh` usan `npx -y
hyperframes`, que baja la última: con Node 22.0–22.18 el CLI nuevo puede no arrancar y la transcripción falla aunque
el proyecto esté fijado en una versión vieja. `check.sh` lo avisa desde la 3.15.1. Lo demás de 0.10 es render
distribuido y Studio; el render local no cambia de forma.

| Defecto | Arreglo |
|---|---|
| **`ingest.sh` o `check.sh` fallan al llamar a HyperFrames** ("HyperFrames CLI no responde", error de `engines` o de Undici) | Node < 22.19 con HyperFrames ≥ 0.10.0. `node -v`; subir Node (con permiso) o, mientras, fijar la versión: `npx -y hyperframes@0.9.107 …` |
| **Tras un revelado con `clip-path` (o una máscara), el render repite un cuadro de la escena anterior** durante un tramo sin animación, y **los subtítulos de ese tramo desaparecen**; el preview se ve bien | Arreglado en **0.10.6** (#9190, captura por lotes que reutilizaba un cuadro "estático" viejo). Toca R1 (cierre con `clip-path`) y R5 (máscara del logo). Con versión vieja: hoja de contacto a 0.25 s en los 2 s que siguen a cada revelado, y que un elemento (vida ambiente) se mueva siempre en ese tramo |
| **Texto encima de una cara** | Desde **0.9.64** `npx hyperframes check` avisa (`text_over_face`, solo *info*, nunca falla `--strict`) cuando un texto tapa ≥ 5 % de una cara del video que tiene debajo, con el segundo y la fracción tapada (#8074). `layout.faceCheck.ran: false` = no pudo mirar (no es "limpio"). Lo intencional se marca con `data-layout-allow-on-face` (p. ej. R2 si la palabra va delante). No sustituye "nada encima de la cara" de `qa.md`: la complementa (L8) |
| Saber **qué elementos se ven** en un cuadro (subtítulos N/N sin OCR) | Desde **0.10.35** `npx hyperframes snapshot --elements out.json` escribe, por cada cuadro capturado, los elementos visibles con su texto y su caja (recortada por overflow, `clip-path` y máscaras) (#10004). Candidato para que `subcov.py` lea lo que HyperFrames pinta (L8) |
| Una voz **mono** sale con otro volumen tras `normalize` | Antes de **0.10.11** la sonoridad de un clip mono se leía mal (#9309). El master a −14 LUFS se sigue haciendo con FFmpeg (`qa.md`) |
| `transcribe --engine parakeet` devuelve una transcripción **vacía** en una grabación bajita | Desde **0.10.21** sube primero el volumen (#9123). Con versión vieja: normalizar el `audio.wav` antes |
| Render pesado que **se queda sin memoria** (Mac de 8 GB) o **sin disco** | Desde **0.9.81** arranca solo los navegadores que caben en memoria; desde **0.10.10** un render que no cabe en disco transmite los cuadros en vez de guardarlos. No cambia la regla de 2 workers de `donde-renderizar.md` |
| Música y SFX del catálogo de HeyGen pedían el CLI `heygen` aparte | Desde **0.10.21** `media-use resolve --type bgm\|sfx` busca con la sesión de `hyperframes auth login` (#9546). La licencia del catálogo sigue sin publicarse (L4, L5): no se usa en piezas de cliente hasta leerla |

**`hyperframes auto` (≥ 0.10.11, #9260):** un comando nuevo que pone efectos y subtítulos sobre un *talking head*
con el servicio de HeyGen (sesión propia; puede gastar créditos), un efecto cada ~4 s, recortes de la persona incluidos.
No está en el flujo de este skill: va contra la regla "cada efecto necesita un motivo en lo que se dice" y la
aprobación previa del nivel 3. Se anota en `radar.md` como "quizá" (borrador para la hoja de variantes).

## Disco externo (macOS)

- **Se llenó el disco interno aunque el proyecto estaba en el externo**: el disco no estaba montado y
  `/Volumes/<DISCO>/…` se creó como carpeta normal del interno; o `TMPDIR`/cachés seguían en el interno.
  → `scripts/destino.sh check` antes de renderizar y `eval "$(destino.sh env <carpeta>)"`.
- **Conteos o listas de cuadros al doble en un disco exFAT**: macOS crea `._archivo` al lado de cada archivo.
  → contar con `find … -name '[!.]*'`; `COPYFILE_DISABLE=1` al empaquetar. `qa.sh` e `ingest.sh` ya lo hacen.
- **Render lento o la Mac se congela con 8 GB**: demasiados workers → swap (que además escribe en el interno).
  → 2 workers (`EDIT_VIDEO_WORKERS`), placa única pre-renderizada.
