#!/usr/bin/env python3
"""edit-video · perfil de marca (kit/marca.json) → lo que consume cada motor.

  marca.py validar  kit/marca.json      hex válidos, archivos que existen, zonas seguras presentes
  marca.py css      kit/marca.json      bloque :root + @font-face para una composición de HyperFrames
  marca.py clipper  kit/marca.json      overlay clipper.json para niveles 1–2 (colores, logo, margen)

Rutas relativas dentro de marca.json se resuelven desde la carpeta de marca.json.
"""
import json, re, sys
from pathlib import Path

HEX = re.compile(r"^#[0-9A-Fa-f]{6}$")


def load(p):
    p = Path(p); return json.loads(p.read_text(encoding="utf-8")), p.parent


def validar(m, base):
    errs = []
    for k, v in m.get("colores", {}).items():
        if not HEX.match(str(v)): errs.append(f"color {k}: {v!r} no es #RRGGBB")
    for rol, f in m.get("fuentes", {}).items():
        if not isinstance(f, dict): continue
        for key in ("archivo", "archivo_italica"):
            if f.get(key) and not (base / f[key]).exists(): errs.append(f"fuente {rol}: falta {f[key]}")
    for rol, lg in m.get("logos", {}).items():
        if isinstance(lg, dict) and lg.get("archivo") and not (base / lg["archivo"]).exists(): errs.append(f"logo {rol}: falta {lg['archivo']}")
    if not m.get("zonas_seguras"): errs.append("faltan zonas_seguras")
    return errs


def css(m, base, rel=""):
    c = m["colores"]; out = []
    for rol, f in m.get("fuentes", {}).items():
        fam = f["familia"]
        if f.get("archivo"): out.append(f'@font-face{{font-family:"{fam}";src:url("{rel}{f["archivo"]}");font-style:normal}}')
        if f.get("archivo_italica"): out.append(f'@font-face{{font-family:"{fam}";src:url("{rel}{f["archivo_italica"]}");font-style:italic}}')
    z = m.get("zonas_seguras", {}).get("historia_9x16", {})
    vars_ = "".join(f"--{k.replace('_', '-')}:{v};" for k, v in c.items())
    out.append(":root{" + vars_ + f"--M:{z.get('lados', 96)}px;--safe-top:{z.get('arriba', 250)}px;--safe-bottom:{1920 - z.get('abajo', 420)}px;" +
               "".join(f'--fuente-{rol}:"{f["familia"]}";' for rol, f in m.get("fuentes", {}).items()) + "}")
    return "\n".join(out)


def clipper(m, base):
    c = m["colores"]; lg = m.get("logos", {}).get("oscuro", {})
    o = {"colores": {"tinta": c.get("noche", c.get("tinta")), "papel": c.get("texto"), "acento": c.get("acento"), "texto": c.get("texto")},
         "margen": m.get("zonas_seguras", {}).get("historia_9x16", {}).get("lados", 64)}
    if lg.get("archivo"): o["logo"] = "kit/" + lg["archivo"]
    return o


if __name__ == "__main__":
    if len(sys.argv) < 3 or sys.argv[1] not in ("validar", "css", "clipper"): sys.exit(__doc__)
    m, base = load(sys.argv[2])
    if sys.argv[1] == "validar":
        e = validar(m, base); print("\n".join("✗ " + x for x in e) or "✓ marca.json válido"); sys.exit(1 if e else 0)
    print(css(m, base) if sys.argv[1] == "css" else json.dumps(clipper(m, base), ensure_ascii=False, indent=2))
