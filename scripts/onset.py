#!/usr/bin/env python3
"""Tiempos por palabra pegados a la voz real (qa.md · "Tiempos por palabra") — Whisper + energía del audio.

    onset.py audio.wav words.json [--salida words.onset.json] [--umbral 30] [--min 0.12] [--sin-fin]

Whisper (sobre todo whisper.cpp, L7) entrega inicios que caen antes o después del golpe de voz y finales
que se estiran sobre el silencio. Con esos tiempos el subtítulo de palabra activa (recetario-3.md R3)
se enciende antes de que se diga la palabra o se queda encendido en la pausa.

Qué hace (probado en un comercial vertical aprobado y en una entrevista con tiempos pegados):
- Energía en ventanas de 10 ms; hay voz donde el nivel supera (percentil 95 − umbral dB) durante 3 ventanas.
- **Inicio:** si la palabra arranca después de una pausa o de puntuación, o si en su inicio no hay voz,
  se mueve al primer golpe de voz (ventana con voz precedida de ≥ 40 ms sin voz) dentro de la palabra
  (hasta 0.15 s después de su final).
- **Final** (salvo --sin-fin): si la palabra se estira sobre silencio, termina 60 ms después de su
  última ventana con voz.
- Cada palabra dura al menos --min s; ninguna pisa a la siguiente.
Acepta los mismos formatos que subcov.py ([{"text"|"word","start","end"}], {"words": [...]}) y conserva
los demás campos. Solo librería estándar + ffmpeg (EDIT_VIDEO_FFMPEG si está configurado).
"""
from __future__ import annotations
import argparse, array, json, math, os, shutil, subprocess, sys

SR, HOP = 16000, 160  # ventanas de 10 ms


def ffmpeg_bin() -> str:
    b = os.environ.get("EDIT_VIDEO_FFMPEG")
    if not b:
        conf = os.path.expanduser("~/.config/edit-video/config")
        if os.path.exists(conf):
            for line in open(conf, encoding="utf-8"):
                if line.startswith("EDIT_VIDEO_FFMPEG="):
                    b = line.split("=", 1)[1].strip().strip('"')
    return b if b and os.path.exists(b) else (shutil.which("ffmpeg") or "ffmpeg")


def energia(audio: str) -> tuple[list[float], float]:
    raw = subprocess.run([ffmpeg_bin(), "-v", "error", "-i", audio, "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"],
                         capture_output=True, check=True).stdout
    a = array.array("h"); a.frombytes(raw[: len(raw) // 2 * 2])
    if sys.byteorder == "big":
        a.byteswap()
    n = len(a) // HOP
    db = []
    for i in range(n):
        blk = a[i * HOP:(i + 1) * HOP]
        db.append(20 * math.log10(math.sqrt(sum(x * x for x in blk) / HOP) / 32768 + 1e-6))
    if not db:
        sys.exit("onset.py: el audio está vacío")
    p95 = sorted(db)[int(0.95 * (len(db) - 1))]
    return db, p95


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("audio"); ap.add_argument("words")
    ap.add_argument("--salida"); ap.add_argument("--umbral", type=float, default=30.0)
    ap.add_argument("--min", type=float, default=0.12); ap.add_argument("--sin-fin", action="store_true")
    o = ap.parse_args()

    db, p95 = energia(o.audio)
    n = len(db)
    v = [x > p95 - o.umbral for x in db]
    voz = [v[i] and (i + 1 < n and v[i + 1]) and (i + 2 < n and v[i + 2]) for i in range(n)]

    def golpe(t0: float, t1: float) -> float | None:
        for i in range(max(int(t0 * 100), 4), min(int(t1 * 100) + 1, n)):
            if voz[i] and not any(voz[i - 4:i]):
                return i / 100
        return None

    def ultima_voz(t0: float, t1: float) -> float | None:
        for i in range(min(int(t1 * 100), n - 1), max(int(t0 * 100), 0) - 1, -1):
            if voz[i]:
                return (i + 1) / 100
        return None

    try:
        data = json.load(open(o.words, encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as err:
        sys.exit(f"onset.py: no pude leer {o.words}: {err}")
    lista = data.get("words") if isinstance(data, dict) else data
    if not isinstance(lista, list) or not lista or not isinstance(lista[0], dict):
        sys.exit("onset.py: words.json sin palabras con start/end")
    key = "text" if "text" in lista[0] else "word"
    movidos, recortados, suma = 0, 0, 0.0
    for k, w in enumerate(lista):
        s, e = float(w["start"]), float(w["end"])
        prev = lista[k - 1] if k else None
        tras_pausa = k == 0 or s - float(prev["end"]) > 0.015 or str(prev.get(key, "")).rstrip()[-1:] in ".,;:?!…"
        sin_voz = 0 <= int(s * 100) < n and not voz[int(s * 100)]
        if tras_pausa or sin_voz:
            g = golpe(s - (0.05 if sin_voz else 0.0), e + 0.15)
            if g is not None and abs(g - s) >= 0.01:
                suma += g - s; movidos += 1; s = g
        if not o.sin_fin:
            u = ultima_voz(s, e)
            if u is not None and e - (u + 0.06) > 0.05:
                e = u + 0.06; recortados += 1
        w["start"], w["end"] = round(s, 2), round(max(e, s + o.min), 2)
    for k in range(len(lista) - 1):
        a, b = lista[k], lista[k + 1]
        if b["start"] < a["start"] + o.min:
            b["start"] = round(a["start"] + o.min, 2)
        a["end"] = round(min(max(a["end"], a["start"] + o.min), b["start"]), 2)
    lista[-1]["end"] = round(max(lista[-1]["end"], lista[-1]["start"] + o.min), 2)

    salida = o.salida or os.path.splitext(o.words)[0] + ".onset.json"
    json.dump(data, open(salida, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    media = (suma / movidos * 1000) if movidos else 0.0
    print(f"{len(lista)} palabras · {movidos} inicios movidos (media {media:+.0f} ms) · "
          f"{recortados} finales recortados sobre silencio → {salida}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
