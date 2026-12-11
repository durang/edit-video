# Recetario del nivel 3 — efectos probados, listos para pedir

Cada receta nace de una pieza real que el director aprobó. Se pide por su nombre
("nivel 3, cierre congelado con recorte") y el agente la construye con estos tiempos, sin
reinventarla. **Regla de entrada:** una técnica entra aquí solo cuando salió en un video
aprobado y pasó el revisor. Los ejemplos de afuera que le gusten al director entran primero en
`## Por probar` (con enlace y qué tiene de bueno) y suben a receta cuando se prueban.

Formato de cada receta: **qué es · cuándo · intensidad mínima · tiempos exactos · activos ·
fallas conocidas y su arreglo · costo.**

---

## R1 · Cierre congelado con recorte ("freeze-frame cutout")

**Qué es.** El video se congela en el último cuadro, el fondo se va y queda la persona recortada
sobre papel; detrás sube un paisaje del lugar del que habla, ella se acomoda a un lado y entra el
cierre (título, líneas, créditos, emblema). Termina con parallax lento hasta el último cuadro.

**Cuándo.** Cierre de un reel de marca personal o de empresa, cuando la persona ES el mensaje.
**Intensidad mínima:** 1.

**Tiempos (reel de ~51 s, 9:16, probados):**

| t (s) | Evento | Duración · curva |
|---|---|---|
| 47.60 | Congelado del último cuadro + SFX obturador | corte |
| 47.60 | El cuadro congelado se cierra hacia el centro (`clip-path: inset(…)` hasta el punto medio) | 0.50 s · `power2.inOut` |
| 47.62 | **El congelado se desvanece mientras se encoge** (obligatorio, ver fallas) | 0.28 s · `power2.in` |
| 48.00 | El paisaje sube por detrás (y +190 → 0) | MOVE |
| 48.40 | Ella baja a un lado: escala 1.0 → 0.8 anclada abajo, x +348 | MOVE |
| 48.80 | Barra de acento + título letra por letra (SplitText, yPercent 120 → 0) | IN · escalonado |
| 49.10–49.40 | 3 líneas de texto, +0.15 s entre cada una | IN |
| 49.30 | Emblema (contorno del país) se dibuja; punto de la ciudad al final (`back.out(2)`) | 1.2 s · `power2.inOut` |
| 49.60 | Créditos abajo | IN · escalonado 0.1 s |
| 49.25→final | Parallax: paisaje ×1.00 → 1.03, ella ×0.80 → 0.812 | 2.15 s · lineal |

**Activos.**
- Recorte **del cuadro completo** (no de un recorte del encuadre: deja un borde recto). Con
  Higgsfield `remove_background` sobre el cuadro exacto del congelado, a resolución de origen.
- Revisar el alfa a mano: manchas sueltas (p. ej. junto a la nariz) se borran poniendo alfa 0 en
  esa zona; guardar copia `.bak.png` antes.
- Paisaje en capa propia (PNG), sombra suave bajo ella.

**Fallas conocidas → arreglo.**
- Rectángulo de piel en el centro al final del `clip-path` que se encoge a un punto → desvanecer
  el congelado **durante** el encogimiento (fila 47.62). Ver `qa.md`.
- Borde recto en la silueta → recortar el cuadro completo, alineado con el encuadre del video.
- Créditos tocando el pelo → dejar ≥ 40 px entre texto y silueta; comprobar en el último cuadro.

**Costo.** El recorte, ~1 min. Con esta receta, la construcción es de una pasada; lo que tomó
tiempo la primera vez (las 3 fallas) ya está resuelto aquí.

---

## R2 · Congelado con palabra detrás ("freeze + text-behind")

**Qué es.** En la palabra clave, la imagen se congela 0.7 s como un golpe; aparece la palabra enorme
**detrás** de la persona (su pelo tapa el pie de las letras) y al soltar, corte seco al video en
movimiento y la palabra baja a su pastilla. El audio nunca se detiene.

**Cuándo.** **Una vez por pieza**, en la palabra que resume el mensaje (dos se sintió saturado). **Intensidad mínima:** 2.

**Tiempos (probados, 9:16):**

| t | Evento | Duración · curva |
|---|---|---|
| T | Congelado del cuadro (asentado: después de cualquier transición de encuadre) + golpe | corte |
| T | Header sale (la palabra ocupa esa franja) | 0.12 s · OUT |
| T+0.05 | Palabra grande entra detrás de ella (color de acento, dentro de márgenes 64 px) | IN |
| T+0.55 | Palabra grande sale hacia arriba y **termina en el cuadro del corte** | 0.15 s · OUT |
| T+0.70 | **Corte seco** al video en movimiento (nunca fundido) · header vuelve | corte · IN |
| T+0.72 | La palabra chica (pastilla) entra, por encima del video | IN |

**Activos.**
- Placa limpia del cuadro T: la composición con **todo gráfico oculto** (header, subtítulos, pie) en
  ese instante, no un cuadro del render final.
- Recorte: `npx hyperframes remove-background` (local) o Higgsfield; limpiar alfa a mano (manchas
  sueltas, borde inferior bajo el pie). Copia `.bak.png`.
- Capas: placa congelada → palabra grande → recorte → header/subtítulos/pie.

**Fallas conocidas → arreglo** (todas vistas en la primera pieza).
- La palabra choca con el header → el header sale durante el congelado.
- Palabra de borde a borde → márgenes 64 px.
- **Doble exposición al soltar** (dos cabezas) → corte seco, nunca fundido del recorte sobre el video.
- La pastilla chica asoma **detrás** de ella → entra solo después del corte, z sobre el video.
- Dos copias de la palabra a la vez → la grande termina en el cuadro del corte, la chica entra después.
- Si el pelo tapa > 30 % de las letras → subir la palabra o achicarla.

**Costo.** Placa + recorte ~5 min por congelado; construcción de una pasada con esta receta.

---

> **R3–R7** salen de un comercial vertical aprobado (dic-2026: un personaje de temporada hablando a cámara
> para una inmobiliaria, con carrusel de propiedades reales y cierre de marca). Esa pieza se armó cuadro a
> cuadro con PIL + FFmpeg. Aquí quedan **traducidas a HyperFrames**, que sigue siendo el motor del nivel 3.
> Los tiempos y medidas son los de la pieza aprobada (1080×1920, 24 fps).

## R3 · Subtítulos con palabra activa ("la caja viaja")

**Qué es.** Todas las palabras de la página van en blanco al 100 % (nunca grises ni a medias). Solo la
palabra que se está diciendo lleva detrás una **caja de color liso**. En el mismo renglón la caja **se
desliza** de una palabra a la siguiente, sin parpadear; al cambiar de renglón nace en la palabra nueva con
un pop corto. Las palabras de énfasis van en serif itálica más grande: ese es el **único** mecanismo de
énfasis (contrato §1.11). La caja no cuenta como énfasis: marca dónde va la voz.

**Cuándo.** Voz a cámara en 9:16 con fondo cargado (calle, tienda), donde una caja en cada palabra taparía
demasiado. **Intensidad mínima:** 1. El color de la caja lo elige el director en la hoja de variantes
(`nivel-3.md` §5).

**Tiempos (probados):**

| Evento | Cuándo | Duración · curva |
|---|---|---|
| Entra la página | inicio de su primera palabra − 0.12 s | escala 0.88 → 1 en 0.22 s · `back.out(1.6)`; opacidad en 0.12 s |
| Caja a la palabra siguiente (mismo renglón) | inicio de la palabra − 0.02 s | 0.11 s · `power3.out` |
| Caja en un renglón nuevo | inicio de la palabra − 0.02 s | escala 0.75 → 1 en 0.11 s · `back.out(1.6)` |
| Palabra activa | hasta su final, o hasta 0.25 s después si la siguiente tarda | — |
| Sale la página | final de su última palabra + 0.55 s (o 0.02 s antes de la página siguiente) | opacidad en 0.10 s · `power2.in` |

**Armado.**
- Páginas de **≤ 6 palabras, cortadas en la puntuación**, con renglones de **≤ 3 palabras**. Cuando una
  frase pide otro corte, se fija a mano en el proyecto (lista de páginas por índice de palabra).
- Medidas (1080 px de ancho): sans ExtraBold ~63 px, serif itálica de énfasis ~92 px, renglón de 112 px +
  14 px de separación, caja con radio de 14 px y 16 px de aire a cada lado. Sombra suave (6 px) bajo las
  letras y la caja.
- La línea base de los subtítulos queda fija (en la pieza, y = 1040) y por encima del gráfico inferior
  (R4); nunca se tocan. **La página más ancha se comprueba al armar** contra la zona segura (no a ojo).
- Los tiempos vienen de `scripts/onset.py`, no de Whisper en bruto (`qa.md` · Subtítulos).

**En HyperFrames.** La posición y el ancho de cada palabra se miden **al armar**, en un paso previo
(medición de la fuente con `measureText` en Node o con PIL), y se escriben en el HTML. Nada de
`getBoundingClientRect()` en el render. Hay una sola `div.caja` por página con sus `x`, `y` y `width`
precalculados, más un `tl.to(".caja", {x, width, duration: 0.11, ease: "power3.out"}, t - 0.02)` por
palabra. El texto va siempre en la capa superior, fuera de clips y máscaras.

**Fallas conocidas → arreglo.**
- El subtítulo se enciende antes o después de la voz: correr `onset.py`. En la pieza, el error medio
  bajó de 135 ms a 3 ms frente a los tiempos aprobados.
- Una risa o una interjección mal transcrita ("oh, oh, oh" en lugar de la risa del personaje): se corrige
  en el diccionario del cliente.

**Costo.** Una pasada. La hoja de variantes lleva unos 5 min.

---

## R4 · Carrusel de fichas con datos reales

**Qué es.** Mientras la persona habla, por la parte baja pasa un carrusel de tarjetas de catálogo: foto
arriba y, abajo, zona (en mayúsculas con espaciado), nombre, dos líneas de detalle, un ornamento, el precio
y el código. La tarjeta del centro se ve completa; las vecinas asoman a los lados al 87 % y oscurecidas.

**Cuándo.** Anuncios de catálogo (inmuebles, autos, productos) sobre un video a cámara o un fondo de
marca. **Intensidad mínima:** 1.

**Los datos no se negocian.**
- Cada dato sale de la fuente del cliente (su API o su ficha web) y se guarda en el proyecto con la
  **fecha de verificación**. El informe de entrega lista el código y el precio de cada ficha usada.
  Ningún precio se inventa ni se redondea. Si la ficha dice "render ilustrativo", la tarjeta también lo
  dice.
- Las fotos son las de la ficha, sin escalarlas con IA. Se recortan a la **proporción exacta** de la
  tarjeta, con un punto focal vertical por foto (`fy`, de 0 a 1). **El armado se detiene** (assert) si el
  recorte no da esa proporción o si la foto queda más chica que la tarjeta. Nunca `object-fit: fill`.
- Las fotos que el cliente vetó se anotan en su `CLIENTE.md` y el armado las salta.
- Los textos se encogen solos si no caben: el nombre baja de 52 px hacia abajo y el espaciado de la zona
  baja de 5 px hasta 2 px. Si aun así no cabe, el armado se detiene.

**Tiempos (probados, 6 fichas en ~13 s de voz):**

| Evento | Cuándo | Duración · curva |
|---|---|---|
| Entra el carrusel (sube 260 px) | 1.75 s después del inicio de la voz | 0.7 s · `power3.out` |
| Primera ficha quieta | hasta los 3.85 s | — |
| Avance a la siguiente | cada 2.12 s | 0.6 s · `power3.inOut` |
| Foto dentro de la tarjeta | todo el tiempo | acercamiento 1.00 → 1.07 con deriva lateral que alterna por ficha · lineal |
| Texto | solo en la tarjeta del centro; se apaga a 0.45 de paso del centro | — |

Medidas (1080×1920): tarjeta de 740 px de ancho (foto de 250 + panel de 380), paso de 790 px, base de la
tarjeta en y = 1694 y vecinas a escala 0.87 con un velo del color de fondo al 60 %. Lleva marco doble
(2 px, y 1 px a 8 px hacia dentro) y estrellas en las esquinas si la línea de la marca las usa.

**En HyperFrames.** Las tarjetas van en fila dentro de una pista: `tl.to(pista, {x: -k * 790, duration:
0.6, ease: "power3.inOut"}, t_k)`. La escala, el velo y la opacidad del texto de cada tarjeta se animan
con la misma marca de tiempo. La foto usa `object-fit: cover` con `object-position` sacado de `fy`, sobre
el recorte ya exacto.

**Fallas conocidas → arreglo.**
- Precio desactualizado: se verifica el mismo día de la entrega.
- La tarjeta tapa los subtítulos: la línea base de R3 va por encima de la tarjeta.

---

## R5 · El ícono de la marca como cerradura (abre y cierra el video)

**Qué es.** Si el ícono del logo tiene un hueco (una cerradura, una ventana, la contraforma de una letra),
**ese hueco es la máscara**: el video se ve a través de él y crece hasta llenar la pantalla. Al final, el
video se encoge de vuelta dentro del hueco. El contorno del ícono se dibuja siempre encima.

**Cuándo.** Intro y cierre de anuncios de marca, **solo si el hueco existe en el logo real** (el logo
nunca se redibuja). **Intensidad mínima:** 1.

**Tiempos (probados):**

| t (s) | Evento | Curva |
|---|---|---|
| 0.00 | Fondo de marca con el ícono ya visible y vida ambiente (destellos o partículas): el primer cuadro no está quieto | — |
| 0.25 | La llave del ícono gira | `power2.inOut` |
| 0.32 | ¡Clic! (SFX) y un destello pequeño | corte |
| 0.36 | Whoosh suave; el hueco se abre al video y crece | `expo.in` |
| 0.85 | Video a pantalla completa | — |
| final del video − 0.14 | El video se encoge dentro del hueco (whoosh descendente) y arranca R6 | `expo.inOut` |

El encargo pedía un intro de ~1–2 s y el director eligió la versión rápida en la hoja de variantes: en
vertical **el intro dura ≤ 0.85 s** (contrato §1, gancho en ≤ 1.5 s).

**Activos.** La máscara se saca del PNG real del logo, rellenando el hueco desde su centro, y se guarda a
2–4× para escalarla sin escalones. No se vectoriza a mano.

**En HyperFrames.** El video queda 1:1, sin transform. Lo que crece es la máscara (`mask-image` con el PNG
del hueco, con `mask-size` y `mask-position` animados). El contorno del ícono es un `<img>` encima con la
misma escala. Si el video sale negro o con escalones (L2), se pre-renderiza ese tramo con FFmpeg
(`alphamerge` sobre la secuencia de la máscara) y se usa como clip propio.

---

## R6 · Cierre de marca con el catálogo en tiras (~7 s)

**Qué es.** Sobre el fondo de marca con su marco, el ícono se arma por capas como una llave que encaja
(clic, campanita, rayos y polvo dorado). Luego se revela el wordmark y entran el nombre, el CTA en serif
itálica, una línea debajo del CTA y el pie de contacto. Arriba y abajo corren **dos tiras de fotos reales
del catálogo** en sentidos opuestos, desde que arranca el cierre.

**Tiempos (probados, t desde el arranque del cierre):**

| t (s) | Evento |
|---|---|
| 0.00 | Entran las tiras: la de arriba (150 px de alto) va hacia la derecha a ~70 px/s; la de abajo (196 px), hacia la izquierda a ~95 px/s |
| 1.0–1.6 | El marco se enciende |
| 1.15–2.2 | El ícono se arma por capas con brillo creciente |
| 2.18 · 2.20 | ¡Clic! · campanita, rayos y polvo dorado |
| 2.2–3.4 | Del ícono al logo completo (crossfade al PNG real: el lockup es idéntico al original, `qa.md`) |
| 3.4 → final | Nombre, CTA, línea del CTA y pie de contacto, escalonados; se sostienen hasta el último cuadro con destellos lentos |

**Reglas.** El CTA es exactamente el que pidió el cliente; si cambia, se cambia la palabra, no el diseño.
Solo se usa el contacto oficial. Las fotos de las tiras son las de las fichas, recortadas a proporción
exacta (R4).

---

## R7 · Música temática sin licencia: melodía de dominio público sintetizada

**Qué es.** Cuando la pieza pide una música reconocible de temporada y no hay pista con licencia (L5), se
**arregla y se sintetiza por código** una melodía **cuya composición es de dominio público** (en la pieza,
un villancico de 1857). Se usa solo la composición, nunca una grabación ajena. Celesta o campanitas para la
melodía, una octava baja suave, cascabeles en corcheas, bajo y colchón por compás, y reverberación por
convolución con ruido que decae. Los SFX también se sintetizan: whoosh (paso-banda que barre de 300 a
2600 Hz o al revés), clic y campanita.

**Mezcla (probada):**
- La voz original va **sin procesar**.
- Música a ~−25 LUFS bajo la voz y ~−20 LUFS en el intro y el cierre. Baja en 0.25 s antes de la voz y
  sube en 0.6 s después; los tramos sin voz del medio pueden subir.
- Whoosh entre −24 y −31 dBFS de pico, clic a −24 dBFS y campanita a −20 dBFS, cada uno en su evento
  (R5 y R6).
- El limitador actúa solo en los picos. **La entrega sigue el contrato:** −14 LUFS y −1 dBTP (§1.8).

**Cuándo.** Temporadas y campañas donde una melodía conocida suma (Navidad, fiestas patrias). Solo se usa
si la composición es de dominio público sin duda (en la práctica: publicada antes de 1929 y con el autor
muerto hace más de 100 años, que es el plazo de México). Si hay duda, no se usa. **Intensidad mínima:** 1.

---

## Por probar

Ejemplos que al director le encantaron y aún no son receta. Formato:
`- [nombre](enlace) — qué tiene de bueno — intensidad sugerida`

- **Fotos reales "cámara en mano"** (anuncio inmobiliario en curso, dic-2026; sin aprobar todavía): las fotos
  del lugar **nunca pasan por IA**, para no inventar espacios. Se mueven por código como si las grabara un
  teléfono: un recorrido por foto con fotogramas clave `(t, cx, cy, zoom)` y curva suave, un pulso de muñeca
  (senos de baja frecuencia con fase fija por toma, sin azar), cortes secos entre ambientes y un acercamiento
  discreto al detalle que se nombra ("cubierta de granito"). La IA solo se usa para el personaje, nunca para
  el inmueble. Intensidad 1–2.
- **Personaje fijo de marca con ficha** (kit aprobado, dic-2026): un personaje que vuelve en varias piezas
  tiene una **ficha** con apariencia, gestos, voz, reglas SÍ/NO, cómo se hizo el original y prompts maestros.
  El bloque **[IDENTIDAD]** se copia igual en cada prompt y solo cambia **[ESCENA]**. La acompañan una
  **lámina** de 8 cuadros reales armada por código, una muestra limpia de la voz oficial (para comparar), los
  vestuarios de cada escena con su nivel de riesgo (el director elige uno y queda oficial) y una lista de
  control antes de entregar. El texto, el logo y los precios nunca van dentro de la imagen generada: van por
  código. Encaja con el nivel 4 (`nivel-4.md`).
- **Placa única pre-renderizada** (pieza vertical de ~31 s, 6 tomas + 3 escenas gráficas; pendiente de
  aprobación del director) — todo el metraje (cortes, reencuadre que sigue a la persona, rampas de
  velocidad, push-in, congelado, grade y grano) se pre-renderiza con FFmpeg en **un solo** `footage.mp4`
  1:1 sobre la línea de tiempo final, con **colas de 0.4 s** del plano saliente bajo cada barrido
  gráfico y negro donde manda el gráfico. La composición lleva un único `<video>` y todo lo demás
  encima. Render local de 31 s en ~1.5 min con 2 workers en una máquina de 8 GB. Intensidad 1–2.
- **R2 con el congelado "asentado después de la palabra"** — si en la palabra clave la persona
  todavía se mueve (brazo hacia la cámara, desenfoque), se salta al primer cuadro quieto de después
  y se congela **ese** (salto + pausa); el audio sigue, y al soltar el video continúa desde ese cuadro.
  El recorte se saca del cuadro graduado de la placa (coincide al píxel; sólo cambia el grano).

