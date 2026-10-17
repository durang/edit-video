#!/usr/bin/env python3
"""edit-video · cama musical original + diseño sonoro sintetizados (sin licencias de terceros).

Arreglo provisional de L4/L5 para piezas sin voz (historias, promos desde cero): pad cálido con progresión
de acordes, notas sueltas tipo piano de fieltro, y SFX anclados a los eventos visuales (aire/whoosh en cada
transición, grave suave en aperturas, campana en el logo). Determinista (misma semilla → mismo audio).

  python3 cama_sintetica.py --config cama.json --out cama.wav
  ffmpeg -i cama.wav -af "highpass=f=35,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000" -ar 48000 cama-master.wav

cama.json (todas las claves son opcionales; los tiempos en segundos de la línea de tiempo final):
{
  "duracion": 18, "semilla": 1017,
  "acordes": [[0, 5.6, [38,57,64,66,73]], [5.0, 10.3, [35,54,62,64,69]]],   # [inicio, fin, notas MIDI]
  "notas":   [[1.45, 81, 0.5]],                                            # [t, nota MIDI, paneo 0–1]
  "eventos": [{"tipo":"whoosh","t":5.55,"dur":1.1,"de":2400,"a":500,"amp":0.045},
              {"tipo":"grave","t":1.1,"amp":0.16},
              {"tipo":"campana","t":14.62,"nota":74,"amp":0.1},
              {"tipo":"nota","t":5.02,"nota":86,"amp":0.03}]
}
Sin --config sale la cama de ejemplo de 18 s (I–vi–IV–I en Re, la de la plantilla historia-lujo).
"""
import argparse, json, wave
import numpy as np

SR = 48000
EJEMPLO = {
    "duracion": 18.0, "semilla": 1017,
    "acordes": [[0.0, 5.6, [38, 57, 64, 66, 73]], [5.0, 10.3, [35, 54, 62, 64, 69]],
                [9.7, 14.9, [31, 50, 57, 59, 66]], [14.3, 18.0, [38, 57, 62, 64, 69]]],
    "notas": [[1.45, 81, .5], [2.6, 78, .45], [3.8, 76, .4], [6.05, 78, .5], [7.3, 74, .42], [8.5, 73, .4],
              [10.8, 79, .5], [12.0, 74, .42], [13.1, 71, .38], [15.3, 81, .45], [16.4, 78, .4], [17.2, 74, .32]],
    "eventos": [
        {"tipo": "whoosh", "t": 1.55, "dur": 1.3, "de": 300, "a": 2600, "amp": 0.05},
        {"tipo": "grave", "t": 1.1, "amp": 0.16},
        {"tipo": "whoosh", "t": 5.55, "dur": 1.1, "de": 2400, "a": 500, "amp": 0.045},
        {"tipo": "nota", "t": 5.02, "nota": 86, "amp": 0.03},
        {"tipo": "whoosh", "t": 10.6, "dur": 1.2, "de": 280, "a": 2400, "amp": 0.05},
        {"tipo": "grave", "t": 10.25, "amp": 0.12, "f": 44},
        {"tipo": "whoosh", "t": 14.35, "dur": 1.0, "de": 2600, "a": 400, "amp": 0.04},
        {"tipo": "campana", "t": 14.62, "nota": 74, "amp": 0.10},
        {"tipo": "campana", "t": 14.66, "nota": 81, "amp": 0.05},
        {"tipo": "nota", "t": 16.25, "nota": 93, "amp": 0.025},
    ],
}


def hz(n):
    return 440.0 * 2 ** ((n - 69) / 12)


def sintetiza(cfg):
    dur = float(cfg.get("duracion", 18)); N = int(SR * dur); t = np.arange(N) / SR
    rng = np.random.default_rng(int(cfg.get("semilla", 1017)))
    L = np.zeros(N); R = np.zeros(N)

    def seg(t0, t1, fade):
        e = np.zeros(N); i0, i1 = int(t0 * SR), int(min(t1, dur) * SR); e[i0:i1] = 1.0
        f = int(fade * SR); r = 0.5 - 0.5 * np.cos(np.linspace(0, np.pi, f))
        e[i0:i0 + f] *= r[:len(e[i0:i0 + f])]; e[max(i1 - f, 0):i1] *= r[::-1][:len(e[max(i1 - f, 0):i1])]
        return e

    for a, b, notas in cfg.get("acordes", []):
        e = seg(a, b + (0.6 if b < dur else 0), 1.1)
        for k, n in enumerate(notas):
            f = hz(n); amp = 0.16 if k == 0 else 0.085
            for side, det in ((0, -0.0018), (1, 0.0018)):
                ph = rng.uniform(0, 2 * np.pi)
                v = np.sin(2 * np.pi * f * (1 + det) * t + ph) + 0.18 * np.sin(4 * np.pi * f * t + ph) + 0.05 * np.sin(6 * np.pi * f * t)
                v *= amp * e * (1 + 0.08 * np.sin(2 * np.pi * (0.11 + 0.03 * k) * t + k))
                (L if side == 0 else R)[:] += v
    ramp = np.clip(t / 0.35, 0, 1); L *= ramp; R *= ramp

    def add(i0, v, pan=0.5):
        j = min(N, i0 + len(v)) - i0
        if j > 0: L[i0:i0 + j] += v[:j] * (1 - pan); R[i0:i0 + j] += v[:j] * pan

    def nota(t0, n, amp, pan=0.5):
        tt = np.arange(int(3.2 * SR)) / SR; f = hz(n)
        v = (np.sin(2 * np.pi * f * tt) + 0.35 * np.sin(4 * np.pi * f * tt) * np.exp(-tt * 6) + 0.12 * np.sin(6 * np.pi * f * tt) * np.exp(-tt * 9))
        add(int(t0 * SR), v * np.exp(-tt * 1.6) * np.clip(tt / 0.006, 0, 1) * amp, pan)

    def whoosh(tc, d, amp, f0, f1):
        n = int(d * SR); i0 = int((tc - d * 0.6) * SR); u = np.linspace(0, 1, n); fc = f0 * (f1 / f0) ** u; Q = 1.4
        e = np.sin(np.pi * u) ** 2.2 * amp
        for side in (0, 1):
            x = rng.standard_normal(n); y = np.zeros(n); x1 = x2 = y1 = y2 = 0.0
            w = 2 * np.pi * fc / SR; al = np.sin(w) / (2 * Q); c = np.cos(w)
            for i in range(n):
                yi = (al[i] * (x[i] - x2) + 2 * c[i] * y1 - (1 - al[i]) * y2) / (1 + al[i])
                x2, x1 = x1, x[i]; y2, y1 = y1, yi; y[i] = yi
            j = min(N, i0 + n) - i0
            (L if side == 0 else R)[i0:i0 + j] += (y * e)[:j]

    def grave(t0, amp, f=48):
        tt = np.arange(int(1.6 * SR)) / SR
        add(int(t0 * SR), np.sin(2 * np.pi * (f + 30 * np.exp(-tt * 18)) * tt) * np.exp(-tt * 2.8) * np.clip(tt / 0.01, 0, 1) * amp * 2)

    def campana(t0, n, amp):
        tt = np.arange(int(3.6 * SR)) / SR; f = hz(n); v = np.zeros(len(tt))
        for ratio, a, dec in ((1, 1, 1.2), (2.0, .45, 1.8), (2.76, .3, 2.6), (5.4, .12, 4.0)):
            v += a * np.sin(2 * np.pi * f * ratio * tt) * np.exp(-tt * dec)
        add(int(t0 * SR), v * np.clip(tt / 0.004, 0, 1) * amp, 0.45)

    for t0, n, pan in cfg.get("notas", []): nota(t0, n, 0.07, pan)
    for ev in cfg.get("eventos", []):
        k = ev["tipo"]
        if k == "whoosh": whoosh(ev["t"], ev.get("dur", 1.0), ev.get("amp", 0.045), ev.get("de", 300), ev.get("a", 2400))
        elif k == "grave": grave(ev["t"], ev.get("amp", 0.14), ev.get("f", 48))
        elif k == "campana": campana(ev["t"], ev.get("nota", 74), ev.get("amp", 0.1))
        elif k == "nota": nota(ev["t"], ev.get("nota", 86), ev.get("amp", 0.03), ev.get("pan", 0.5))

    irn = int(2.8 * SR); it = np.arange(irn) / SR
    ir = rng.standard_normal((2, irn)) * np.exp(-it * 2.3); ir[:, :int(0.012 * SR)] = 0
    ir /= np.sqrt((ir ** 2).sum(axis=1, keepdims=True))
    def conv(x, h):
        n = len(x) + len(h) - 1; F = 1 << (n - 1).bit_length()
        return np.fft.irfft(np.fft.rfft(x, F) * np.fft.rfft(h, F), F)[:len(x)]
    out = np.stack([0.72 * L + 0.42 * conv(L, ir[0]), 0.72 * R + 0.42 * conv(R, ir[1])])
    k = int(1.2 * SR); out[:, -k:] *= np.linspace(1, 0.35, k)   # baja al final, sin silencio digital (alarma de qa.sh)
    return out / (np.abs(out).max() * 1.12)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--config"); ap.add_argument("--out", default="cama.wav")
    a = ap.parse_args()
    cfg = dict(EJEMPLO)
    if a.config: cfg.update(json.load(open(a.config, encoding="utf-8")))
    st = sintetiza(cfg); pcm = (st.T * 32767).astype(np.int16)
    with wave.open(a.out, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
    print(f"✓ {a.out} · {len(pcm)/SR:.1f} s · 48 kHz estéreo · masteriza a −14 LUFS antes de entregar")


if __name__ == "__main__":
    main()
