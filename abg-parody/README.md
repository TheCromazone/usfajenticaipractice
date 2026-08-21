# A‑B‑G (He's Just Tall) 🎷

A downloadable parody anthem about the great San Francisco mystery: how does the
six‑foot‑five Marina tech bro in the Patagonia vest keep ending up next to the
ABG who is clearly out of his league? (Answer: he's just tall.)

## Files

| File | What it is |
|---|---|
| `abg-he-is-just-tall.mp3` | The song — ~90 s of bubblegum funk‑soul, 150 BPM, key of D. The lead synth carries the vocal melody. |
| `lyrics.md` | Full lyrics with timestamps and melody cues, karaoke‑style. |
| `make_song.py` | The generator — synthesizes every drum, bassline, horn stab, and melody note from scratch with numpy and renders WAV + MP3. |

## Regenerate it

```bash
pip install numpy lameenc
python3 make_song.py
```

Deterministic output (seeded), no samples, no external audio.

## Why it doesn't use the melody you're thinking of

The obvious move — borrowing a certain beloved 1970 Motown chart‑topper — isn't
on the table: that melody and its lyrics are copyrighted. So this is a **fully
original composition** written in the same era's bubblegum‑soul spirit
(four‑on‑the‑floor Motown beat, tambourine, walking octave bass, horn stabs,
I–vi–IV–V changes) with brand‑new lyrics and a brand‑new tune. The satire also
points where it belongs: the ABG runs the Bay, and the tall guy is the punchline.
