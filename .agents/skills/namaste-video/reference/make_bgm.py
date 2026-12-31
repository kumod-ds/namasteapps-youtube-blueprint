"""Code-composed BGM, beat-locked to picture cuts (generalized from demo v7).
Every cut lands exactly on a musical accent; 2 beats per shot.
sections: list of (until_time, 'minor'|'major') for the story arc."""
import numpy as np, wave

SR = 48000
MINOR = [(57,[57,60,64]), (53,[53,57,60]), (55,[55,59,62]), (57,[57,60,64])]
MAJOR = [(48,[48,52,55]), (55,[55,59,62]), (57,[57,60,64]), (53,[53,57,60])]

def _freq(m): return 440.0 * 2 ** ((m - 69) / 12)

def compose(cuts, total, sections, out_path, clap_at=()):
    x = np.zeros(int(total * SR) + SR)
    rng = np.random.default_rng(7)
    def add(t0, sig, gain=1.0):
        i = int(t0 * SR)
        if i >= len(x): return
        seg = sig * gain; end = min(len(x), i + len(seg))
        x[i:end] += seg[:end - i]
    def pluck(midi, dur=0.55, bright=0.5):
        t = np.arange(int(dur*SR))/SR; f = _freq(midi)
        return (np.sin(2*np.pi*f*t) + bright*np.sin(4*np.pi*f*t)
                + 0.22*np.sin(6*np.pi*f*t)) * np.exp(-t*7)
    def bass(midi, dur=0.6):
        t = np.arange(int(dur*SR))/SR
        return np.sin(2*np.pi*_freq(midi-12)*t) * np.exp(-t*4.5)
    def kick(dur=0.22):
        t = np.arange(int(dur*SR))/SR
        f = 130*np.exp(-t*18) + 45
        return np.sin(np.cumsum(f)/SR*2*np.pi) * np.exp(-t*16)
    def shaker(dur=0.07):
        n = int(dur*SR); noise = np.diff(np.concatenate([[0], rng.standard_normal(n)]))
        return noise * np.exp(-np.arange(n)/SR*55)
    def clap(dur=0.18):
        n = int(dur*SR); noise = np.diff(np.concatenate([[0], rng.standard_normal(n)]))
        return noise * np.exp(-np.arange(n)/SR*28) * (1 + 0.7*np.sin(np.arange(n)/SR*260))
    bounds = list(cuts) + [total]
    for si in range(len(bounds) - 1):
        start, end = bounds[si], bounds[si+1]
        mode = next((m for until, m in sections if start < until), sections[-1][1])
        root, tones = (MINOR if mode == 'minor' else MAJOR)[si % 4]
        for b in range(2):
            bt = start + b * (end - start) / 2
            add(bt, kick(), 0.85 if b == 0 else 0.45)
            add(bt, bass(root), 0.55 if b == 0 else 0.38)
            for e in range(2):
                et = bt + e * (end - start) / 4
                note = tones[(si + b*2 + e) % len(tones)] + 12
                add(et, pluck(note), 0.30 if e == 0 else 0.20)
                add(et, shaker(), 0.10 if e == 0 else 0.16)
        if any(abs(start - c) < 0.01 for c in clap_at):
            add(start, clap(), 0.30)
    for m in MAJOR[0][1] + [60]:
        add(bounds[-2], pluck(m + 12, dur=1.7, bright=0.35), 0.34)
    add(bounds[-2], bass(MAJOR[0][0], dur=1.7), 0.6)
    x = x[:int(total*SR)]
    fade = int(0.8*SR); x[-fade:] *= np.linspace(1, 0, fade)
    x *= 0.82 / np.max(np.abs(x))
    pcm = (np.clip(np.stack([x, x], axis=1), -1, 1) * 32767).astype(np.int16)
    with wave.open(out_path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    return out_path
