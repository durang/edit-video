# Changelog

## 3.15.1 — 2026-12-15 (radar quincenal)
- **`check.sh` y `setup.sh` piden Node ≥ 22.19** (antes, cualquier 22.x): HyperFrames 0.10.0 (30-nov) declara
  `node >=22.19.0` y `npx -y hyperframes`, que usan `ingest.sh` y `check.sh`, baja la última. Probado con 8 versiones
  de `node` falsas (18.20, 22.10 y 22.18.9 fallan; 22.19.0, 22.23, 23.1, 24.0 y 26.2 pasan), sin node y con el Node
  real. `setup.md`, `niveles.md` e `install.sh` dicen 22.19+.
- **`troubleshooting.md` · HyperFrames 0.9.52 → 0.10.46** (según sus notas de versión, sin probar aquí): Node 22.19
  (#9088); tras un revelado con `clip-path` o máscara el render repetía un cuadro viejo y perdía los subtítulos
  (< 0.10.6, #9190; toca R1 y R5); `check` avisa del texto encima de una cara (`text_over_face`, ≥ 0.9.64, #8074);
  `snapshot --elements` (≥ 0.10.35, #10004); sonoridad de voz mono (< 0.10.11); Parakeet vacío en audio bajito
  (< 0.10.21); memoria y disco en renders pesados; música y SFX de HeyGen con la sesión de HyperFrames (#9546);
  `hyperframes auto`, fuera del flujo.
- **`qa.md`**: avisos `text_over_face` arreglados o justificados y `faceCheck.ran: true` (Composición); hoja a 0.25 s
  tras cada revelado con `clip-path`/máscara con HyperFrames < 0.10.6 (Movimiento).
- `LIMITACIONES.md` y `radar.md`: términos de Mirelo leídos (L4), pistas en L1, L2, L5, L7, L8, L9 y L10.

## 3.15.0 — 2026-12-10 (lo aprendido en un comercial vertical aprobado, por pedido del director)
- **`recetario-3.md` R3–R7**, sacadas de una pieza aprobada (hecha con PIL + FFmpeg) y traducidas a
  HyperFrames: **R3** subtítulos de palabra activa (la caja de color viaja de palabra en palabra; las demás al
  100 %; el énfasis solo con serif itálica) · **R4** carrusel de fichas con datos reales (fuente del cliente
  con fecha de verificación, recortes de proporción exacta con assert, texto que se encoge o detiene el
  armado) · **R5** el hueco del ícono del logo como máscara que abre el video en ≤ 0.85 s y lo cierra ·
  **R6** cierre de marca de ~7 s con el catálogo en tiras · **R7** música de temporada sin licencia: melodía
  de dominio público sintetizada, con SFX sintetizados y la mezcla probada. En "Por probar": fotos reales
  "cámara en mano" (sin IA para el inmueble) y personaje fijo con ficha ([IDENTIDAD] fijo + [ESCENA]).
- **`scripts/onset.py`** (nuevo, solo librería estándar + ffmpeg): pega el inicio de cada palabra al golpe
  de voz y recorta los finales estirados sobre silencio. Probado: en el comercial aprobado, el error medio de
  los inicios frente a los tiempos aprobados bajó de 135 ms (Whisper) a 3 ms (32 palabras, 0.25 s); en una
  entrevista de 311 palabras con whisper.cpp y fondo, 0 tiempos incoherentes, conserva los campos.
- **`qa.md`**: `onset.py` antes de armar subtítulos, revisión cuadro a cuadro tras pausas; bloque **Datos
  del cliente** (precios verificados el día de la entrega, fotos sin estirar ni IA, nada que el cliente no
  haya publicado); advertencias de la fuente (marca de terceros, dedo frente a la lente) en el informe.
- **`nivel-3.md`**: §3 apunta a R3–R7; §5 propuesta con **hoja de variantes** (4 subtítulos + storyboard
  del intro) cuando el cliente no los tiene fijados.
- `LIMITACIONES.md`: avances en L5 (R7) y L7 (`onset.py`); las dos siguen abiertas.

## 3.14.3 — 2026-11-15 (radar quincenal)
- **`troubleshooting.md` · HyperFrames 0.8.226 → 0.9.52** (según sus notas de versión): la 0.9 solo rompe el render
  distribuido (Lambda/Cloud Run), no el local; desde 0.9.9 el CLI ya no salta solo de 0.8 a 0.9
  (`npx hyperframes update --check`); **audio mezclado dos veces si el nombre del archivo lleva espacio o acento**
  (< 0.9.47, #7747); render en blanco donde un `set` corta un tween (< 0.9.20, #7318); acentos con otra fuente o
  peso (< 0.9.20, #7299); snapshot que falla en vez de salir negro (≥ 0.9.4); el render limita picos y avisa si
  baja toda la mezcla (≥ 0.8.228); renders largos con menos disco (`HF_VIDEO_FRAME_WINDOW`, ≥ 0.9.17; ≥ 0.9.40);
  `check` avisa del texto fuera de las safe zones de 9:16 (≥ 0.9.44, #7680).
- **`qa.md` (Técnico):** medios del proyecto sin espacios ni acentos, con el comando para encontrarlos (probado: caza
  `voz final.wav` y `canción.mp3`, ignora los `._*`; 0 falsos positivos en 5 proyectos reales de HyperFrames), y
  avisos `outside_safe_zone` en 0 o justificados con HyperFrames ≥ 0.9.44. (Movimiento): `set` que corta un tween
  con < 0.9.20, cuadro a cuadro.
- `donde-renderizar.md`: disco justo con HyperFrames ≥ 0.9.17/0.9.40.
- `LIMITACIONES.md` y `radar.md`: términos de Sonilo leídos (L5), VideoMaMa++ descartado (L1), pistas en L2, L8 y L10.

## 3.14.2 — 2026-11-01 (radar quincenal)
- **`sync.sh` ya no salta el repo público en silencio** cuando `EDIT_VIDEO_SRC` apunta a una carpeta que dejó de
  ser el clon (el repo se movió dos veces: 1-oct y 31-oct). Avisa con el arreglo (`sync.sh config EDIT_VIDEO_SRC
  …`) y, si el script corre desde un clon de `edit-video`, usa ese clon en esa corrida. Probado: config vieja desde
  el clon (avisa y lo usa), copia fuera de un repo (solo avisa), config correcta y sin `EDIT_VIDEO_SRC` (sin aviso,
  igual que antes); el patrón del remoto no confunde `edit-video-clients`.
- **`troubleshooting.md` · HyperFrames 0.8.162 → 0.8.226** (según sus notas de versión): tirón cada 8 cuadros en
  renders con varios workers o por tramos cuando dos tweens se pisan (< 0.8.216, #6707), snapshot negro en silencio
  si no puede leer un clip (< 0.8.197), clip con grade en blanco en GPU (< 0.8.211), español devuelto en inglés con
  Parakeet instalado (< 0.8.177), y `render --start/--end` para re-renderizar solo un tramo (≥ 0.8.222).
- `qa.md` (Movimiento): con varios workers y HyperFrames < 0.8.216, revisar cuadro a cuadro los punch-ins que se
  cruzan con un corte. `donde-renderizar.md`: 1 worker en ese caso.
- `radar.md` y `LIMITACIONES.md`: pistas nuevas en L4 (Mirelo SFX 2.0) y L8 (`hyperframes check` ≥ 0.8.220 marca
  subtítulos tapados por un recorte).

## 3.14.1 — 2026-10-18
- **"¿Dónde estamos editando?"** — `destino.sh estado <cliente|proyecto>`: tarjeta de 6 líneas comprobada en vivo
  (modo de render, máquina, ruta del proyecto y de entregas, espacio libre, disco montado o no, venv del motor si
  existe) + "¿Cambio algo?" con opciones de un toque (mantener · VM · computadora · disco externo/ruta). Se muestra
  al dar de alta o pedir una marca, al empezar un proyecto, o cuando el usuario lo pregunta. Disparadores nuevos
  en la descripción.
- **`destino.sh set <cliente|proyecto> <vm|local|externo> [ruta]`** — cambia dónde se renderiza sin editar a mano:
  escribe `render:`/`disco_externo:`/`carpeta_videos:` en el frontmatter del `CLIENTE.md` (commit + push del
  repo privado, solo ese archivo) o en la sección Render del `AGENTS.md` del proyecto; con `externo` exige una ruta
  en `/Volumes/<DISCO>/…` y avisa si el disco no está montado.
- `donde-renderizar.md` y GUIA §12: la tarjeta, las opciones y sus comandos.
- `check.sh --motor … --python <ruta>` (o `EDIT_VIDEO_PYTHON`): valida el venv del motor, no el Python del sistema;
  entiende extras como `rembg[cpu]`.

## 3.14.0 — 2026-10-18
- **Paso 1b nuevo · ¿dónde se renderiza?** — una pregunta (VM/servidor del agente · tu computadora · tu
  computadora con disco externo), recordada por cliente (`render:` en `CLIENTE.md`), por proyecto (`AGENTS.md`)
  o por máquina (`EDIT_VIDEO_RENDER`). Regla dura 16: nunca se renderiza donde el usuario no eligió ni se borra
  trabajo sin copia verificada. Plan B si la máquina elegida no está: no se renderiza en otro lado, no se borra.
  `references/donde-renderizar.md`.
- **`scripts/destino.sh`** — `check`: disco externo montado de verdad (compara el punto de montaje: en macOS
  `/Volumes/<DISCO>` sin disco es una carpeta del interno), escribible y con espacio; `env`: `TMPDIR`, cachés de
  npm/rembg/Hugging Face/pip/puppeteer al destino y `EDIT_VIDEO_WORKERS` según la RAM (≤ 8 GB → 2).
- **Orquestador + renderizador: `PEDIDO.md` / `ESTADO.md`** (`references/pedido.md`, `templates/`) — un agente
  prepara (guion, voz, clips, publica) y Claude Code en la máquina elegida edita, renderiza y revisa, con estados
  y log stream-json para `tiempos.py avance`.
- **Modo documental narrado** (`references/documental.md`, fila nueva del Paso 0, GUIA §11) — guion + archivo +
  voz; tiempos por palabra desde la alineación del TTS (sin Whisper); fuentes y licencias en el beat sheet;
  estructura de pieza larga; insertos generados siempre etiquetados; **motor propio del cliente** permitido
  (`kit/motor/README.md`, `check.sh --motor`); safe zone 16:9 de YouTube (regla dura 6 por formato).
- **QA modo muestreo** (`qa.md` §1b, `qa.sh --muestreo`, `scripts/subcov.py`) — alarmas automáticas, subtítulos
  N/N verificados por código, hojas a 0.5 fps + cuadros clave, una sola pasada; lo corre la máquina que renderiza.
- **`tiempos.py`**: tipo `largo` (escala ~lineal, exp 0.85, para piezas > 3 min) y aviso de estimación
  extrapolada cuando la pieza dura > 3× sus referencias. Las piezas cortas estiman igual que antes.
- **`sync.sh`**: `save_conf` ya no sobrescribe `~/.config/edit-video/config` (antes borraba `EDIT_VIDEO_FFMPEG`,
  el arreglo de libass); `sync.sh config KEY VALOR`; antes de cada commit revisa los archivos y **aborta** si hay
  video, secretos, cachés (`__pycache__`), basura de macOS (`.DS_Store`, `._*`), archivos > 5 MB o audio en el
  público, y enseña el `--stat` de lo que sube; avisa si hay cambios sin commit antes del pull.
- **`qa.sh` / `ingest.sh`**: cuentan solo los cuadros reales (los `._*` de discos exFAT duplicaban el conteo).
- `.gitignore` en la raíz; fuera del repo el `.pyc` que se había versionado.
- Reglas duras renumeradas 1–16 en orden. Regla 10: "la voz **de una persona**…" (narración TTS declarada en el
  `CLIENTE.md` permitida). Regla 14 (respaldo de imágenes) genérica: el proveedor de respaldo y cómo se accede
  viven en las reglas privadas del usuario. Regla 15: animación dentro de la ilustración con imagen a video;
  cámara y gráficos en código.
- `pintado-a-mano.md`: sección "Movimiento real con IA (Grok, inicio + fin)" (inicio y fin con el mismo encuadre,
  alinear el cuadro 0 con ECC, estirar encendidos de luz, intercalados de brazo con dibujo intermedio).
- `aprendizaje.md`: `REGLAS-PRIVADAS.md` y `kit/motor/` en el repo privado; nada de cuentas ni rutas personales
  en el público. `AGENTS.md.template`: `render:` y safe zone por formato.

## 3.13.2 — 2026-10-15 (radar quincenal)
- **`qa.sh`: alarma nueva `⚠ BORDE DERECHO NEGRO`** — HyperFrames < 0.8.155 con FFmpeg 7.1/8.0 tiraba a negro las
  8 columnas de la derecha en MP4 de 1080 de ancho (#5559); la alarma de NEGRO (≥ 10 % del cuadro) no lo ve.
  Mide 1 cuadro/s la franja de 8 px contra la de al lado. Probado: caza un video con la franja (5 de 5 s) y no da
  falsos positivos en un video limpio, uno casi todo negro ni en dos piezas reales entregadas (9:16 y 16:9).
- **`troubleshooting.md`: versión de HyperFrames** — los proyectos fijan `hyperframes@<versión>` en su
  `package.json` y no suben solos; la franja de 8 px y el congelado de grabaciones de pantalla (VFR) con FFmpeg 8+
  (arreglado en 0.8.156, #5572), con el arreglo a mano para versiones viejas (pasar a CFR; probado) y cómo
  detectar VFR con `ffprobe`.
- `qa.md` (Técnico): ninguna franja negra en un borde.
- `radar.md` y `LIMITACIONES.md`: entrada del radar con avances en L1, L4, L5, L7 y L10 y propuestas.

## 3.13.1 — 2026-10-06
- `pintado-a-mano.md`: 2 trampas nuevas de la segunda película — un objeto que sale del cuadro para siempre debe
  quedar en el ROI de todos los dibujos siguientes (si no, la base lo vuelve a pintar), y la luz en modo "light"
  ya no se recorta en el borde.
- `composite_frames.py`: modo `"light"` sin máscara de píxeles válidos (costura brillante cuando la lámpara toca el borde).

## 3.13.0 — 2026-10-06
- **Nueva receta de nivel 4: `references/pintado-a-mano.md`** — película con personaje pintado (gouache + crayón)
  que actúa cuadro a cuadro: guion y voz primero (cortes por la envolvente, sin `...` en el TTS), hoja de modelo,
  una base por plano, animar editando la pintura un cambio a la vez, fijar dibujos, hoja de exposición con fundido
  de 1 cuadro y boil a 12 fps, intercalados por flujo óptico, pase en blanco para mover al personaje, gráficos y
  sonido en código en las mismas señales. Prompts exactos (hoja de modelo, base, edición, cambio de luz, pase en
  blanco), costos (2 créditos por imagen), 9 trampas reales y el revisor propio. Enlazada desde `SKILL.md`,
  `nivel-4.md`, `niveles.md` y `GUIA.md` (§4.1).
- **Herramientas nuevas en `scripts/pintado/`**, con autopruebas:
  - `composite_frames.py` — alinea cada dibujo con la base usando solo el fondo (ORB + RANSAC, afinado ECC; sin
    OpenCV, correlación de fase), iguala color en lo que no cambió, máscara de cambio (diferencia suavizada antes
    del umbral, sin islas), pega solo el cambio. `--chain` para cadenas largas de ediciones (el encuadre deriva),
    `--roi` / `rois.json` para pegar solo la zona pedida, modo `"light"` para encender una luz sin mover nada,
    máscara de píxeles válidos para no pegar el borde inventado por la alineación.
  - `flow_inbetween.py` — intercalados Farneback entre pares de dibujos, con corte a la mitad donde el flujo no
    sigue la forma (sin fantasmas); `map.json` con dónde quedó cada original.
  - `exposure_sheet.js` — `sheetDraw(id, [[t, dibujo], …], t)` para HyperFrames: fundido de 1 cuadro por cambio
    (o propio: `[t, dibujo, cuadros]`), boil determinista a 12 fps (`boilT` lo congela), `loop()` para bucles.

## 3.12.2 — 2026-10-03
- **Recetario, por probar:** "placa única pre-renderizada" (todo el metraje en un `footage.mp4` 1:1 con
  colas bajo los barridos; un solo `<video>`, render ligero en máquinas de 8 GB) y la variante de R2
  "congelado asentado después de la palabra".
- **`troubleshooting.md`:** tiempos falsos de Whisper en arranques gritados/susurrados (verificar con la
  envolvente de 50 ms), clips raíz de HyperFrames anclados a 0,0 (usar `margin`), error silencioso que
  deja sin registrar la línea de tiempo tras pasar escenas a sub-composiciones, subtítulo que se aparta
  del elemento protagonista del plano.

## 3.12.1 — 2026-10-02
- **`qa.sh`: arreglo con ffprobe 9** — `csv=p=0` devolvía `1920,` (coma final) y rompía el cálculo de
  miniaturas (`syntax error: operand expected`). Ahora `default=nw=1:nk=1` para ancho, alto y sample rate.
- **clipper: `gancho.y` en la plantilla** — posición vertical del gancho (default 300 en 9:16 / 170 en
  16:9). Para cuando la persona está sentada alta y el gancho le pisa la cabeza: bajarlo al pecho (~1000).
- Nota de encuadre: en planos fijos a dos, `--fit auto` puede quedarse en un hablante; Whisper estira la
  última palabra hasta la siguiente, así que el corte de hablante va ~0.5 s antes de su `end`.

## 3.12.0 — 2026-10-01
- **Nueva receta `references/logo-motion-tejido.md`** — logo motion desde cero para marcas cuyo
  isotipo se compone de piezas: hilos → piezas reales del isotipo segmentado (pieslice por ángulo)
  → snap con brillo en el golpe → **crossfade al logo real** → wordmark → tagline → destejido →
  cierre "powered by" con logos de partners en tarjetas. Nace de una pieza real (16:9 + 9:16).
- **`qa.md`: regla nueva (bloqueante) — validación de lockup contra el original.** El lockup final de
  cualquier logo motion se valida con overlay/diff contra el PNG oficial: mismo espaciado, mismas
  proporciones, cero encimados (el wordmark nunca toca el isotipo). Hojas cada 0.25 s en lockup y
  destejido. Salió de feedback real: el wordmark se encimaba al isotipo y el tagline cruzaba las piezas.
- **Detalles de lockup y tagline** en la receta: reproducir el `gap` y la proporción wordmark/icono
  EXACTOS del archivo (no "a ojo"); en vertical, lockup horizontal (no apilar); tagline con nbsp +
  `flex-shrink:0` (si no, los espacios colapsan en flex); el texto se desvanece ANTES de que las piezas
  pasen por encima (salida con `overwrite:"auto"` para que no queden letras rezagadas).

## 3.11.1 — 2026-10-01 (radar quincenal)
- **clipper (niveles 1–2) ya entrega el audio a 48 kHz.** `loudnorm` sin re-muestreo dejaba el AAC a 96 kHz
  (en algunos celulares no suena). `aresample=48000` + `-ar 48000`; probado con un clip real.
- **`qa.sh`: 4 alarmas nuevas** — audio ≠ 48 kHz (también 44.1), pico real > −1 dBTP, volumen alto
  (> −12.5 LUFS) y arranque quieto (contrato del nivel 3 §1). Probado sin falsos positivos en piezas reales.
- **Master a `TP=-1.5`** (`qa.md`): el AAC sube el pico 0.3–0.5 dB; con `TP=-1` una pieza salió a −0.7 dBTP.
- `motion-design.md` §7: primero la biblioteca de 19 SFX de `/media-use` (offline, licencia Pixabay
  comercial), después síntesis con FFmpeg. L4 con avance.
- `clipper.md` y `clipper/README.md`: libass en macOS con el entorno conda + `EDIT_VIDEO_FFMPEG` (L3).
- `LIMITACIONES.md` y `radar.md`: entrada del radar con propuestas (−14 LUFS en clipper, catálogo de HeyGen,
  Parakeet, safe zone superior/derecha en píxeles, OCR para la cobertura N/N).

## 3.11.0 — 2026-09-30
- **La guía siempre visible y al día.** `scripts/guia.py` saca de `GUIA.md` la "Guía rápida" arriba
  del README (mapa quiero → uso → tiempo + link), la descripción del repo en GitHub (versión, qué hace y
  link a la guía) y el resumen para el chat cuando se pide "la guía". `sync.sh push` lo regenera en cada
  actualización; `guia.py check` avisa si el README quedó viejo. `SKILL.md`: todo cambio que toque lo que
  el usuario pide o recibe actualiza `GUIA.md` en el mismo commit.

## 3.10.0 — 2026-09-30
- **`GUIA.md`**: guía de uso de toda la máquina. Cada nivel y herramienta empieza con una descripción,
  sigue con cómo pedirlo (frases de ejemplo) y termina con qué se recibe, cuánto tarda y el comando.
  Mapa rápido "quiero… → uso…", intensidades del nivel 3, tabla de notas de corrección, problemas comunes.
- **Modo desde cero** (sin metraje: audio, guion, idea o web) documentado y enrutado en `SKILL.md`
  Paso 0: beat sheet → OK → cuadros → HyperFrames → `.mp4` + `.html`. Con audio, cada animación se
  ancla a la palabra. Cómo escribir un guion que anima bien. Primera pieza de estilo editorial: pendiente.

## 3.9.0 — 2026-09-30
**clipper: elegir, empaquetar y encuadrar solo** — las 4 mejoras aprobadas, probadas con video real.
- **Rúbrica de clipeabilidad** (`clipper/rubrica.py`, `references/clipeabilidad.md`): `candidatos`
  (y al final de `analyze`) puntúa tramos 0–10 en gancho, dato, remate, autonomía y emoción, sin
  solaparse, en ES y EN → `*.candidatos.json` con motivo. Pre-filtro: el humano decide.
- **Miniatura por clip**: `NN-slug-thumb.jpg` con titular en la tipografía de la plantilla (nivel 1
  y 2, `"serif|DISPLAY"`), degradado en 12 bandas (con 2 se veían bordes duros), cuadro por
  `thumbnail` de FFmpeg o por la cara más expresiva. `--no-thumbs`, `thumb_t`.
- **Modo lote**: `lote <carpeta>` (transcribe con caché, propone, `LOTE.md`) → OK → `lote --render`.
  Videos con < 40 palabras salen como "poca voz".
- **Recorte por cara / hablante activo**: `--fit auto` con `clipper/caras.py` (MediaPipe 0.10.21 en
  venv aislado; clipper sigue en librería estándar). Detector de rango completo + `jawOpen` por cara,
  histéresis de 0.8 s, 1 s mínimo entre cortes, encuadre de grupo, cámara suave con corte seco entre
  hablantes vía `sendcmd`. Resuelve L6.
- Aprendizajes: mediapipe 1.0.x revienta en macOS ("graph_service: Service is unavailable"); el seek
  por milisegundos de OpenCV no funciona en .mp4 de iPhone (usar cuadros); una pista vieja en la
  misma x robaba el "más cercano" y abría pistas nuevas a cada muestra; un margen absoluto de
  actividad de boca retrasaba 7 s el cambio de hablante en planos abiertos (ahora relativo).
- `ingest.sh`: avisa si la detección de idioma es dudosa (p < 0.5): era música, no voz.
- Nota: las versiones 3.4.0–3.8.1 están descritas en sus mensajes de commit.

## 3.3.1 — 2026-09-30
- `niveles.md`: Clipper Studio como la puerta sin terminal a los niveles 1–2 (y al corte del 3), y
  cómo mantener al día un Studio que corre como servicio.

## 3.3.0 — 2026-09-29
**Shotgun de estilo: cambiar el diseño eligiendo, no adivinando** (método de /design-shotgun de
gstack, adaptado a video).
- `clipper/shotgun.py`: `preparar` (renderiza N direcciones sobre el metraje real y saca cuadros de
  estilo; se niega si dos direcciones se parecen), `tablero` (el de gstack si está; si no, el chat),
  `elegir` (la elegida pasa a ser la plantilla del cliente, la anterior se guarda con fecha) y `gusto`
  (aprobado/rechazado por dimensión, con olvido del 5 % por semana).
- Nivel 2 más flexible: `fuentes`, palabra activa `caja | color | subrayado`, `mayusculas`, gancho
  `izquierda | centro`.
- 5 fuentes nuevas incluidas (OFL, con métricas): Clipper Wide (Archivo expandido), Condensed
  (Oswald), Soft Serif e Soft Italic (Fraunces), Mono B (IBM Plex Mono).
- `references/shotgun.md`; `SKILL.md` y `niveles.md`: "otro igual" usa el kit; "cambio de diseño"
  usa el shotgun.

## 3.2.0 — 2026-09-29
**Quien descarga el skill también se mantiene al día.**
- `check.sh`: compara la versión instalada con la de GitHub en cada sesión y avisa con el comando
  para actualizar (el agente pide permiso).
- `CONTRIBUTING.md`: cómo proponer mejoras (issue / PR), nunca con datos de clientes.
- `mejora-continua.md`: el radar del dueño revisa también issues y PRs (nunca fusiona solo); quien
  descarga recibe mejoras por actualización y propone por issue/PR; radar propio en modo informe.

## 3.1.0 — 2026-09-29
**Mejora continua con ritmo, no a ciegas.**
- `references/mejora-continua.md`: retro de 3 preguntas en cada entrega (sin internet), búsqueda
  dirigida solo con razón, y **radar cada 2 semanas** (días 1 y 15) con revisión profunda de los
  niveles 2 y 3. Lo obvio lo implementa (probado y versionado); lo demás lo propone a Sergio.
- `LIMITACIONES.md`: 8 limitaciones abiertas con su arreglo provisional y qué las resolvería. El radar
  busca primero soluciones a estas, no novedades por novedad.
- `references/radar.md`: bitácora; primera entrada con lo investigado para la 3.0.

## 3.0.1 — 2026-09-29
- Aprendizaje: un `": "` sin comillas en la `description` de `SKILL.md` rompe el YAML y `npx skills`
  deja de ver el skill ("No valid skills found"). `sync.sh push` ya no sube si pasa.

## 3.0.0 — 2026-09-29
**Una sola máquina de edición, en niveles.**
- **clipper entra al repo** (`clipper/`, con su historial completo): motor de los niveles 1–2 y del
  corte limpio del 3. `durang/clipper` queda como puntero.
- **Niveles** en `SKILL.md`, `README.md` y `references/niveles.md`: 1 Recorte, 2 Editorial,
  3 Estudio, 4 Director (propuesto). Cada uno con su motor, su línea de diseño y su aprobación.
- `references/nivel-3.md`: **contrato del nivel 3** (12 puntos que el revisor comprueba), tiempos y
  curvas, técnicas con los nombres reales de HyperFrames, GSAP completo gratis, lo que ya no se hace
  en 2026, y la propuesta. Con fuentes.
- `references/nivel-4.md`: propuesta del nivel Director (insertos generados, 2.5D/3D, música,
  versiones del gancho, másters por formato; tres puertas de aprobación).
- `check.sh`: libass (niveles 1–2) y el motor clipper.

## 2.6.0 — 2026-09-29
**clipper en tres niveles, y el nivel 3 pasa por aquí con aprobación.**
- `references/clipper.md`: niveles 1 Clásico, 2 Editorial (la tipografía y la paleta de este skill,
  hechas con FFmpeg/libass) y 3 Estudio (corte limpio + propuesta → OK del director → construir aquí).
  Plantilla de clipper por cliente en el área privada. Aviso de libass en macOS.

## 2.5.2 — 2026-09-29
- `scripts/qa.sh`: alarmas automáticas — cuadros con ≥10 % en negro (luma < 24; el negro de video es 16, no 0) (video que no pinta, capa
  que tapa) y final en silencio digital.
- `references/qa.md`: seis errores reales más de la ronda 5 (video negro que el constructor dio por
  bueno, recorte hecho sobre un cuadro recortado, artefacto de máscara, créditos sobre la persona,
  tarjeta vacía antes del contenido, final en silencio).

## 2.5.1 — 2026-09-29
- `references/clipper.md`: lo que clipper ya hace (recorte 9:16, palabra activa, zona segura,
  tapar subtítulos quemados, silencios, idioma, diccionario por cliente) y cómo pedírselo; el corte
  "solo cortar" para nivel estudio es `--no-captions`.
- Aprendizaje: whisper.cpp pega los tiempos de palabras contiguas; para quitar silencios sobre una
  transcripción de HyperFrames hay que usar `silencedetect` (energía), no los huecos entre palabras.

## 2.5.0 — 2026-09-29
**Lo mejor de clipper, sin duplicarlo.**
- `scripts/diccionario.py`: diccionario permanente de correcciones en capas (global → clipper →
  cliente → proyecto). Palabra completa, sin mayúsculas, y **correcciones de varias palabras a nivel de
  palabra** ("near Turing" → "nearshoring" funde los tokens y conserva los tiempos). `ingest.sh` lo
  aplica solo; cada corrección nueva se guarda con `agregar`.
- `ingest.sh`: el idioma **se detecta** (30 s, modelo multilingüe ya descargado) si no se pasa, y
  **se verifica** si se pasa: si el audio dice otra cosa, se detiene con código 3.
- `references/clipper.md` y Paso 0: video largo → muchos clips va a clipper; aquí solo los que
  merecen nivel estudio. Una pregunta al empezar: rápido, estudio o los dos.

## 2.4.0 — 2026-09-29
**Dos repos y autoaprendizaje.**
- Área de clientes en un repo **privado** aparte (`edit-video-clients`): por cliente `CLIENTE.md`
  (reglas), `APRENDIZAJES.md`, `HISTORIAL.md` y `kit/` (plantilla, tokens, generadores, sonidos,
  fondos). El segundo video de un cliente parte de su kit.
- `scripts/sync.sh`: `init`, `status`, `pull` (al empezar), `new-client`, `push` (al entregar).
  Guardia: si una `palabra_privada` de un cliente va a subir al repo público, no sube.
- `SKILL.md`: Paso 2 lee el cliente antes del beat sheet; **Paso 9 · Aprender** obligatorio: lo general
  a este repo, lo del cliente al privado. Regla dura 13.
- `references/aprendizaje.md`: el ciclo completo. `install.sh --clients <url>`, `check.sh` y la
  plantilla de `AGENTS.md` conocen el área de clientes.

## 2.3.0 — 2026-09-29
**Motion design nivel estudio.** Lo aprendido llevando un reel real de entrevista (16:9 → 9:16) de v1 a v5.
- `references/motion-design.md`: sistema de coherencia (IN/OUT/MOVE, staggers, una sola `.pill`,
  margen único), mapas con datos reales (Natural Earth, precalculado, `pathLength="1"`, etiquetas sin
  solape, arcos con punto viajero), hacer sitio paneando, palabras detrás de la persona con mate y su
  fallback, fondos generados, cierre con personaje recortado + parallax, diseño sonoro con niveles, y
  reparto director/constructor.
- `references/routing.md`: pedidos "que se vea de estudio" → motion-design; SFX sintetizados con
  FFmpeg cuando no hay catálogo. Higgsfield `generate_audio` es solo voz.

## 2.2.0 — 2026-09-29
**Revisor final obligatorio.**
- `scripts/qa.sh`: el MP4 renderizado entero en hojas de contacto (un cuadro cada 0.5 s) más
  cuadros a tamaño completo en los tiempos clave.
- `references/qa.md`: la checklist que decide si se entrega — palabras partidas o cortadas, glifos
  sueltos, cara tapada, safe zone, legibilidad en teléfono, subtítulos o logos del original
  asomando, zonas muertas, coherencia de movimiento, sincronía. Con los errores reales que ya cazó.
- `SKILL.md` Paso 8: el que construye no aprueba; si hay subagentes, revisa otro agente.

## 2.1.0 — 2026-09-29
**El skill se instala lo que le falta.**
- `scripts/setup.sh`: detecta qué falta (FFmpeg, Node, whisper-cpp, skills de HyperFrames en cada
  agente, modelo de Whisper multilingüe), imprime el plan, pide permiso y lo instala. macOS y Linux.
  Sin `--yes` nunca instala: pensado para que un agente le enseñe el plan al usuario.
- `SKILL.md` Paso 1: el agente comprueba, y si falta algo corre `setup.sh` con permiso.
- `install.sh` delega en `setup.sh`: una sola lógica para personas y agentes.
- README: instrucción lista para pegarle a cualquier agente, y cuándo tiene que estar prendido el ordenador.

## 2.0.1 — 2026-09-29
Probado de verdad: instalado desde GitHub en Claude Code, OpenClaw y Hermes, y transcripción real en español.
- `install.sh`: `npx skills` quiere un `-a` por agente, no una lista con comas.
- `scripts/check.sh`: comprueba agente por agente dónde está `edit-video` y dónde HyperFrames
  (incluido el plugin de Claude Code); comprueba `whisper-cli`; separa lo opcional del doctor;
  avisa de poca memoria y ofrece el render en la nube.
- `scripts/ingest.sh`: `transcript.txt` corta en puntuación y cada 10 palabras; resolución y fps en una línea.
- `whisper-cpp` vuelve a la lista de macOS: HyperFrames transcribe con `whisper-cli`.
- README: la prueba real de por qué hay que pasar el idioma.

## 2.0.0 — 2026-09-29
**Portable a cualquier agente.**
- Renombrado a `edit-video` (repo y skill). Se invoca con `/edit-video`.
- Funciona en Claude Code, OpenClaw, Hermes Agent, Codex, Cursor, Gemini CLI y más: lenguaje neutro,
  sin dependencias de un solo agente.
- `install.sh`: detecta los agentes instalados y pone el skill y los skills de HyperFrames en todos.
- `scripts/check.sh`: preflight portable con el comando exacto de cada cosa que falte.
- `scripts/ingest.sh`: metadatos, audio, transcripción con idioma, `transcript.txt` legible y frames,
  en un comando.
- Onboarding: seis preguntas la primera vez; las reglas se guardan en `AGENTS.md` (y `CLAUDE.md` →
  `@AGENTS.md`), el mismo archivo para todos los agentes.
- Corregido: el modelo por defecto de HyperFrames es `small.en` (solo inglés); ahora siempre se pasa
  `-l <idioma>`.
- Capa sobre HyperFrames en vez de reimplementarlo: enruta a `embedded-captions`,
  `talking-head-recut`, `general-video`, `motion-graphics`, `hyperframes-audio`, `media-use`.
- `references/pipeline.md`: generar con IA → montar. El texto nunca se genera, se monta.
- Render en la nube de HeyGen documentado (`hyperframes cloud render`).

## 1.0.0 — 2026-09-29
Primera versión, a partir del PDF de @pauloshimas.
