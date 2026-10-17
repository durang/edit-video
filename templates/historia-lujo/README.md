# Plantilla · historia de lujo 9:16 (desde fotos)

Proyecto de HyperFrames listo para copiar. Todo lo que cambia entre marcas/piezas está en:
- `:root` (colores, márgenes, zonas seguras) → `python3 ../../scripts/marca.py css <cliente>/kit/marca.json`
- `@font-face` → archivos en `assets/fonts/`
- el bloque `CONFIG` del `<script>` → fotos, eyebrows, líneas (`*énfasis*`), coordenadas opcionales, cierre, logo
  con la caja del isotipo (`isotipo: {cx, cy, h}` en px del PNG) para que el iris aterrice sobre el logo real
- los `<path>` de `#kh1p`, `#kh3p`, `#ol1`, `#ol3` → silueta del isotipo (`marca.json` → `iris`)

## Guion (18 s)
| t | escena | qué pasa |
|---|---|---|
| 0.0–2.1 | Apertura | el isotipo se dibuja en oro con la foto 1 dentro; el iris abre a pantalla completa |
| 1.5–4.9 | Escena 1 (interior) | push-in lento; eyebrow + 3 líneas |
| 5.0–6.1 | Transición 1 | línea de acento se dibuja, se parte y abre la escena 2 |
| 6.0–9.6 | Escena 2 (lugar) | pull-back; 2 líneas + coordenadas que cuentan |
| 9.7–10.9 | Transición 2 | iris con la silueta del isotipo, la escena 3 dentro |
| 10.8–13.6 | Escena 3 (gesto) | push-in; texto arriba |
| 13.8–15.2 | Cierre | la escena se encoge al isotipo del lockup → logo real → wordmark con barrido |
| 15.2–18.0 | Firma | frase, URL, zonas, brillo sobre el logo, push lento hasta el último cuadro |

## Activos
`assets/gsap.min.js` (vendorizado: nada de red en el render), `assets/img/s1–s3.jpg` (9:16, ≥ 1296×2304, con grade),
`assets/img/grain0.png` (512², ruido gris), `assets/img/logo.png`, `assets/fonts/*`.

## Render y entrega
```bash
npx hyperframes lint && npx hyperframes snapshot --at 1.2,3.6,7.8,10.6,12.5,17.9
npx hyperframes render -f 30 -q high -w 4 -o mudo.mp4
python3 ../../scripts/cama_sintetica.py --config cama.json --out cama.wav
ffmpeg -i cama.wav -af "highpass=f=35,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000" -ar 48000 cama-master.wav
ffmpeg -i mudo.mp4 -i cama-master.wav -map 0:v -map 1:a -c:v libx264 -crf 16 -preset slow -pix_fmt yuv420p \
  -movflags +faststart -c:a aac -b:a 256k -ar 48000 -shortest historia.mp4
bash ../../scripts/qa.sh historia.mp4 2 1.6 5.6 10.5 14.6 17.95
```

## Trampas ya resueltas
- Foto dentro del contorno **interior**, trazo en el **exterior** (sobre la foto el trazo dorado no se ve).
- `letterSpacing` animado tiembla: tracking fijo, entrada con `x`/`opacity`.
- El push-in puede meter al sujeto bajo el texto: origen del Ken Burns del lado del texto; revisar el último cuadro.
- Etiquetas mono sobre zonas claras: velo alto (≈ 1260 px) + sombra difusa del texto.
