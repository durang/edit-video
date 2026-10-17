# kit/ — activos reutilizables del cliente

| Archivo | Qué es |
|---|---|
| `marca.json` | **Perfil de marca** máquina-legible: colores, fuentes, logos (con la caja del isotipo), tono, frases, zonas seguras, tokens de movimiento y transiciones firma. Lo leen `scripts/marca.py` (→ CSS para HyperFrames, → `clipper.json` para niveles 1–2) y el agente antes del beat sheet |
| `plantilla.html` | La mejor composición aprobada (nivel 3 / desde cero). Se parte de aquí |
| `logo*.png` | Logos oficiales (original y versión para fondo oscuro), nunca re-dibujados |
| `fonts/` | Las fuentes de la marca (con su licencia) |
| `sfx/`, `cama.json` | Sonidos propios y la receta de la cama sintetizada (`scripts/cama_sintetica.py`) |
