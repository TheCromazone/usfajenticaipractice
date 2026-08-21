#!/usr/bin/env python3
"""
A-B-G (He's Just Tall) -- original parody anthem, rendered from scratch.

Synthesizes a ~90 second bubblegum funk-soul instrumental (original chords and
an original melody; the lead synth carries the vocal line -- see lyrics.md for
the words) and writes abg-he-is-just-tall.wav + .mp3.

Usage:  pip install numpy lameenc && python3 make_song.py
"""

import wave

import numpy as np

SR = 44100
BPM = 150.0
BEAT = 60.0 / BPM
S16 = BEAT / 4.0          # one sixteenth note
BAR = BEAT * 4.0

SECTIONS = [
    ("intro", 4), ("verse1", 8), ("chorus1", 8), ("verse2", 8),
    ("chorus2", 8), ("bridge", 8), ("chorus3", 8), ("outro", 4),
]
TOTAL_BARS = sum(n for _, n in SECTIONS)
N = int((TOTAL_BARS * BAR + 3.0) * SR)   # 3 s reverb tail

rng = np.random.default_rng(7)

# ---------------------------------------------------------------- pitch table

NOTE_SEMIS = {"C": -9, "C#": -8, "D": -7, "D#": -6, "E": -5, "F": -4,
              "F#": -3, "G": -2, "G#": -1, "A": 0, "A#": 1, "B": 2}


def f(note):
    """'F#4' -> frequency in Hz (A4 = 440)."""
    if note[1] == "#":
        name, octave = note[:2], int(note[2:])
    else:
        name, octave = note[:1], int(note[1:])
    return 440.0 * 2.0 ** ((NOTE_SEMIS[name] + 12 * (octave - 4)) / 12.0)


CHORDS = {
    "D":  ["D4", "F#4", "A4"],
    "Bm": ["D4", "F#4", "B4"],
    "G":  ["D4", "G4", "B4"],
    "A":  ["C#4", "E4", "A4"],
    "Em": ["E4", "G4", "B4"],
}
BASS_ROOT = {"D": "D2", "Bm": "B1", "G": "G1", "A": "A1", "Em": "E2"}

PROG = {
    "intro":  ["G", "A", "D", "D"],
    "verse":  ["D", "Bm", "G", "A", "D", "Bm", "G", "A"],
    "chorus": ["G", "A", "D", "Bm", "G", "A", "D", "D"],
    "bridge": ["Em", "A", "D", "Bm", "Em", "A", "G", "A"],
    "outro":  ["D", "Bm", "G", "D"],
}

# ------------------------------------------------------------------ melodies
# (note, start in 16ths from section start, duration in 16ths) -- all original.

CHORUS_MEL = [
    # "A-B-G -- queen of the Bay"
    ("G4", 0, 2), ("B4", 2, 2), ("D5", 4, 5),
    ("E5", 16, 2), ("C#5", 18, 2), ("B4", 20, 2), ("A4", 22, 3),
    # "Lashes to the ceiling, slayin' all day"
    ("F#5", 32, 2), ("F#5", 34, 1), ("E5", 35, 1), ("D5", 36, 2),
    ("E5", 38, 2), ("F#5", 40, 4),
    ("F#4", 48, 2), ("A4", 50, 2), ("B4", 52, 2), ("D5", 54, 4),
    # "How did he pull her? Nobody knows --"
    ("D5", 64, 2), ("B4", 66, 2), ("A4", 68, 2), ("G4", 70, 2),
    ("A4", 80, 2), ("C#5", 82, 2), ("E5", 84, 6),
    # "He's just tall... that's it, I suppose."
    ("F#5", 96, 4), ("E5", 100, 3), ("D5", 104, 4),
    ("E5", 112, 2), ("F#5", 114, 2), ("D5", 116, 10),
]

VERSE_MEL = [
    ("D4", 0, 2), ("F#4", 2, 2), ("A4", 4, 3), ("B4", 8, 2), ("A4", 10, 2), ("F#4", 12, 3),
    ("D5", 16, 2), ("B4", 18, 2), ("A4", 20, 3), ("F#4", 24, 2), ("A4", 26, 2), ("B4", 28, 4),
    ("G4", 32, 2), ("B4", 34, 2), ("D5", 36, 3), ("B4", 40, 2), ("A4", 42, 2), ("G4", 44, 3),
    ("A4", 48, 2), ("C#5", 50, 2), ("E5", 52, 2), ("C#5", 54, 2), ("B4", 56, 2),
    ("A4", 58, 2), ("E4", 60, 4),
    ("D4", 64, 2), ("F#4", 66, 2), ("A4", 68, 3), ("B4", 72, 2), ("A4", 74, 2), ("F#4", 76, 3),
    ("D5", 80, 2), ("B4", 82, 2), ("A4", 84, 3), ("F#4", 88, 2), ("A4", 90, 2), ("B4", 92, 4),
    ("G4", 96, 2), ("B4", 98, 2), ("D5", 100, 3), ("D5", 104, 2), ("B4", 106, 2), ("A4", 108, 3),
    ("A4", 112, 2), ("B4", 114, 2), ("C#5", 116, 6),
]

BRIDGE_MEL = [
    ("B4", 0, 2), ("B4", 2, 2), ("B4", 4, 2), ("G4", 6, 2), ("E4", 8, 4),
    ("A4", 16, 2), ("A4", 18, 2), ("C#5", 20, 2), ("E5", 22, 2), ("C#5", 24, 4),
    ("F#4", 32, 2), ("F#4", 34, 2), ("A4", 36, 2), ("F#4", 38, 2), ("D4", 40, 4),
    ("B4", 48, 2), ("D5", 50, 2), ("F#5", 52, 4), ("D5", 56, 4),
    ("B4", 64, 2), ("B4", 66, 2), ("B4", 68, 2), ("G4", 70, 2), ("E4", 72, 4),
    ("A4", 80, 2), ("A4", 82, 2), ("C#5", 84, 2), ("E5", 86, 2), ("C#5", 88, 4),
    ("B4", 96, 2), ("D5", 98, 2), ("B4", 100, 2), ("G4", 102, 2), ("A4", 104, 4),
    ("A4", 112, 4), ("C#5", 116, 4), ("E5", 120, 6),
]

INTRO_MEL = [  # horns riff the hook
    ("G4", 0, 2), ("B4", 2, 2), ("D5", 4, 6),
    ("E5", 16, 2), ("D5", 18, 2), ("C#5", 20, 2), ("A4", 22, 6),
    ("F#5", 32, 4), ("E5", 36, 2), ("D5", 38, 2), ("A4", 40, 4),
]

OUTRO_MEL = [
    ("F#5", 0, 2), ("E5", 2, 2), ("D5", 4, 6),
    ("B4", 16, 2), ("D5", 18, 2), ("F#5", 20, 6),
    ("G4", 32, 2), ("B4", 34, 2), ("D5", 36, 8),
    ("D5", 48, 12),
]

# ------------------------------------------------------------------ synthesis


def saw(ph):
    return 2.0 * ((ph / (2.0 * np.pi)) % 1.0) - 1.0


def tri(ph):
    return (2.0 / np.pi) * np.arcsin(np.sin(ph))


def smooth(sig, k):
    win = np.hanning(k)
    return np.convolve(sig, win / win.sum(), mode="same")


def envelope(n, a, r, sustain=1.0, decay=None):
    e = np.ones(n)
    na = min(max(1, int(a * SR)), n)
    e[:na] = np.linspace(0.0, 1.0, na)
    if decay is not None:
        t = np.arange(n) / SR
        e *= sustain + (1.0 - sustain) * np.exp(-t / decay)
    nr = min(max(1, int(r * SR)), n)
    e[n - nr:] *= np.linspace(1.0, 0.0, nr)
    return e


def tone(freq, dur, patch):
    n = max(8, int(dur * SR))
    t = np.arange(n) / SR
    if patch == "lead":
        vib = 1.0 + 0.004 * np.sin(2 * np.pi * 5.3 * t) * np.minimum(t / 0.25, 1.0)
        ph = np.cumsum(2 * np.pi * freq * vib / SR)
        sig = saw(ph) + saw(ph * 1.006) + 0.25 * np.sign(np.sin(ph * 0.5))
        sig = smooth(sig, 9) / 2.2
        e = envelope(n, 0.008, min(0.08, dur * 0.3), sustain=0.75, decay=0.5)
    elif patch == "bass":
        ph = 2 * np.pi * freq * t
        sig = 0.6 * saw(ph) + 0.9 * tri(ph)
        sig = smooth(sig, 25) / 1.4
        e = envelope(n, 0.004, min(0.04, dur * 0.4), sustain=0.35, decay=0.28)
    elif patch == "comp":
        ph = 2 * np.pi * freq * t
        sig = smooth(np.sign(np.sin(ph)), 17)
        e = envelope(n, 0.002, min(0.03, dur * 0.4), sustain=0.0, decay=0.07)
    elif patch == "horn":
        sig = (saw(2 * np.pi * freq * t) + saw(2 * np.pi * freq * 1.007 * t)
               + saw(2 * np.pi * freq * 0.993 * t))
        sig = smooth(sig, 11) / 2.8
        e = envelope(n, 0.03, min(0.07, dur * 0.4), sustain=0.8, decay=0.6)
    elif patch == "pad":
        ph = 2 * np.pi * freq * t
        sig = (tri(ph) + tri(ph * 1.005)) / 2.0
        e = envelope(n, min(0.3, dur * 0.5), min(0.4, dur * 0.5))
    else:
        raise ValueError(patch)
    return sig * e


def bandfilt(sig, lo=None, hi=None):
    spec = np.fft.rfft(sig)
    fr = np.fft.rfftfreq(len(sig), 1.0 / SR)
    mask = np.ones_like(fr)
    safe = np.maximum(fr, 1.0)
    if lo:
        mask *= 1.0 / (1.0 + (lo / safe) ** 4)
    if hi:
        mask *= 1.0 / (1.0 + (safe / hi) ** 4)
    return np.fft.irfft(spec * mask, len(sig))


def norm(sig):
    return sig / np.max(np.abs(sig))


def mk_drums():
    d = {}
    n = int(0.18 * SR); t = np.arange(n) / SR
    fr = 48 + 140 * np.exp(-t / 0.028)
    kick = np.sin(np.cumsum(2 * np.pi * fr / SR)) * np.exp(-t / 0.075)
    kick[:int(0.002 * SR)] += rng.uniform(-0.5, 0.5, int(0.002 * SR))
    d["kick"] = norm(kick)

    n = int(0.22 * SR); t = np.arange(n) / SR
    noise = rng.uniform(-1, 1, n)
    snare = bandfilt(noise, lo=700, hi=6500) * np.exp(-t / 0.05)
    snare += 0.5 * np.sin(2 * np.pi * 190 * t) * np.exp(-t / 0.045)
    d["snare"] = norm(snare)

    n = int(0.25 * SR); t = np.arange(n) / SR
    base = bandfilt(rng.uniform(-1, 1, n), lo=900, hi=4500)
    e = np.zeros(n)
    for off in (0.0, 0.012, 0.024):
        e += np.where(t >= off, np.exp(-(t - off) / 0.018), 0.0)
    e += np.where(t >= 0.03, 0.6 * np.exp(-(t - 0.03) / 0.1), 0.0)
    d["clap"] = norm(base * e)

    n = int(0.05 * SR); t = np.arange(n) / SR
    d["hat"] = norm(bandfilt(rng.uniform(-1, 1, n), lo=7000) * np.exp(-t / 0.014))

    n = int(0.18 * SR); t = np.arange(n) / SR
    d["ohat"] = norm(bandfilt(rng.uniform(-1, 1, n), lo=6500) * np.exp(-t / 0.06))

    n = int(0.10 * SR); t = np.arange(n) / SR
    shimmer = rng.uniform(-1, 1, n) * (0.4 + 0.6 * np.sin(2 * np.pi * 6800 * t) ** 2)
    d["tamb"] = norm(bandfilt(shimmer, lo=3500) * np.exp(-t / 0.035))
    return d


DRUMS = mk_drums()

# ---------------------------------------------------------------- sequencing

STEMS = {name: np.zeros((N, 2), dtype=np.float32)
         for name in ("kick", "snr", "hat", "bass", "comp", "lead", "horn", "pad")}


def place(stem, sig, t0, gain=1.0, pan=0.0):
    i0 = int(t0 * SR)
    if i0 >= N or i0 < 0:
        return
    seg = sig[:N - i0]
    gl, gr = np.sqrt((1 - pan) / 2), np.sqrt((1 + pan) / 2)
    buf = STEMS[stem]
    buf[i0:i0 + len(seg), 0] += (seg * gain * gl).astype(np.float32)
    buf[i0:i0 + len(seg), 1] += (seg * gain * gr).astype(np.float32)


def hit(stem, sample, bar, step, gain, pan=0.0):
    place(stem, DRUMS[sample], bar * BAR + step * S16, gain, pan)


BASS_PATTERN = [(0, 0, 3), (3, 12, 1), (4, 0, 2), (6, 7, 1),
                (8, 0, 2), (10, 12, 1), (12, 7, 1), (14, 10, 2)]


def bar_bass(bar, chord, whole=False):
    root = f(BASS_ROOT[chord])
    if whole:
        place("bass", tone(root, BEAT * 3.6, "bass"), bar * BAR, 0.5)
        return
    for step, semi, dur in BASS_PATTERN:
        place("bass", tone(root * 2 ** (semi / 12.0), dur * S16 * 0.92, "bass"),
              bar * BAR + step * S16, 0.5)


def bar_comp(bar, chord, steps):
    for step in steps:
        for name in CHORDS[chord]:
            place("comp", tone(f(name), 0.16, "comp"),
                  bar * BAR + step * S16, 0.30, pan=0.35)


def bar_pad(bar, chord):
    for name in CHORDS[chord]:
        place("pad", tone(f(name), BAR * 0.98, "pad"), bar * BAR, 0.13, pan=-0.2)


def horn_stab(bar, chord):
    for step, dur in ((0, 0.40), (7, 0.18)):
        for name in CHORDS[chord]:
            place("horn", tone(f(name), dur, "horn"),
                  bar * BAR + step * S16, 0.20, pan=-0.35)


def bar_drums(bar, kind, fill=False):
    for step, g in zip((0, 4, 8, 12), (1.0, 0.85, 0.95, 0.85)):
        hit("kick", "kick", bar, step, 0.9 * g)
    for step in (4, 12):
        hit("snr", "snare", bar, step, 0.8)
        if kind in ("chorus", "bridge", "outro"):
            hit("snr", "clap", bar, step, 0.4, pan=0.15)
    for step in range(16):
        acc = (1.0, 0.4, 0.7, 0.4)[step % 4]
        hit("hat", "hat", bar, step, 0.16 * acc, pan=-0.25)
    if kind in ("chorus", "outro"):
        for step in range(0, 16, 2):
            hit("hat", "tamb", bar, step, 0.30 if step % 4 == 2 else 0.16, pan=0.3)
    if fill:
        hit("hat", "ohat", bar, 14, 0.25, pan=-0.2)
        for j, step in enumerate((10, 12, 13, 14, 15)):
            hit("snr", "snare", bar, step, 0.3 + 0.12 * j)


def add_melody(section_bar, melody, patch, gain):
    stem = "horn" if patch == "horn" else "lead"
    for name, start, dur in melody:
        place(stem, tone(f(name), dur * S16 * 0.94, patch),
              section_bar * BAR + start * S16, gain)


MELODIES = {"intro": INTRO_MEL, "verse": VERSE_MEL, "chorus": CHORUS_MEL,
            "bridge": BRIDGE_MEL, "outro": OUTRO_MEL}

print("sequencing %d bars..." % TOTAL_BARS)
gb = 0
for name, length in SECTIONS:
    kind = ("verse" if name.startswith("verse")
            else "chorus" if name.startswith("chorus") else name)
    for i in range(length):
        bar, chord = gb + i, PROG[kind][i]
        final_hit = (kind == "outro" and i == length - 1)
        if final_hit:  # last bar: one big downbeat, then let it ring
            hit("kick", "kick", bar, 0, 1.0)
            hit("snr", "snare", bar, 0, 0.8)
            hit("snr", "clap", bar, 0, 0.5)
            hit("hat", "ohat", bar, 0, 0.3)
            bar_bass(bar, chord, whole=True)
            bar_pad(bar, chord)
            continue
        bar_drums(bar, kind, fill=(i == length - 1 and kind != "outro"))
        bar_bass(bar, chord)
        bar_comp(bar, chord, (2, 10) if kind == "verse" else (2, 6, 10, 13))
        if kind in ("chorus", "outro"):
            bar_pad(bar, chord)
        if kind == "chorus" and i in (0, 4):
            horn_stab(bar, chord)
    if kind == "intro":
        add_melody(gb, MELODIES[kind], "horn", 0.30)
    else:
        add_melody(gb, MELODIES[kind], "lead", 0.42)
    gb += length

# ------------------------------------------------------------------ mixdown

print("mixing...")
mix = np.zeros((N, 2), dtype=np.float64)
for stem in STEMS.values():
    mix += stem

send = (0.35 * STEMS["snr"] + 0.22 * STEMS["lead"] + 0.25 * STEMS["horn"]
        + 0.18 * STEMS["pad"] + 0.10 * STEMS["comp"]).astype(np.float64)

n_ir = int(0.42 * SR)
t_ir = np.arange(n_ir) / SR
wet = np.zeros_like(mix)
for ch in range(2):
    ir = rng.standard_normal(n_ir) * np.exp(-t_ir / 0.13)
    ir /= np.sqrt(np.sum(ir ** 2)) * 2.2
    n_fft = N + n_ir - 1
    conv = np.fft.irfft(np.fft.rfft(send[:, ch], n_fft) * np.fft.rfft(ir, n_fft), n_fft)
    wet[:, ch] = conv[:N]
mix += 0.9 * wet

mix /= np.max(np.abs(mix))
out = np.tanh(1.25 * mix)
out *= 0.95 / np.max(np.abs(out))
pcm = (out * 32767.0).astype(np.int16)

print("duration %.1f s, peak %.3f, rms %.4f"
      % (N / SR, np.max(np.abs(out)), np.sqrt(np.mean(out ** 2))))

with wave.open("abg-he-is-just-tall.wav", "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes(pcm.tobytes())
print("wrote abg-he-is-just-tall.wav")

try:
    import lameenc
    enc = lameenc.Encoder()
    enc.set_bit_rate(192)
    enc.set_in_sample_rate(SR)
    enc.set_channels(2)
    enc.set_quality(2)
    data = enc.encode(pcm.tobytes()) + enc.flush()
    with open("abg-he-is-just-tall.mp3", "wb") as fh:
        fh.write(bytes(data))
    print("wrote abg-he-is-just-tall.mp3")
except ImportError:
    print("lameenc not installed -- skipped mp3 (wav is ready)")
