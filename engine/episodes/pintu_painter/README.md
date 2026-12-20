# पिंटू पेंटर (Pintu Painter) — Hindi home-painting explainers for @kitzz.ai

Fun "how it works" reels about painting a home: damp/seelan, paint types, putty and primer, grouting, tiling,
cracks, rust, wood polish, colours. Host = Pintu Painter, an original character (newspaper cap, big moustache,
paint-splashed blue dungarees, roller). Look = "Wall Cutaway Comic": flat bold colours, thick ink outlines,
walls cut open to show their layers, travelling water drops, paint-roller wipe between beats. No brands, logos or real people.

Queue (Google Drive): folder `1L3-U2_9-adFCMAgrEzeJHNJOYVN585cu` ("kitzz.ai · Pintu Painter queue"), plan = highest
`SERIES_PLAN_PintuPainter*.txt`. Posts daily 11:47 AM IST via the scheduled task "Pintu Painter: post today's reel + build tomorrow's".

## Files
- `kit.py` — Pintu sprite (talking mouth, moods happy/shock, roller or thumbs-up), header, word-by-word headline,
  `panel`, `label`, `roller_wipe`, `drop`, `bricks`, `scraper`, `paint_can`, `chip`, `make_reel`.
- `ep01.py` — Ep 1 (seelan / paint phoolna). Copy it for a new episode: change LINES, heads{}, the scene functions and BASE_NAME.

## Build
```
python3 epNN.py OUT                       # render (+ contact sheet with safe-zone overlay)
STILLS=0.4,6,12 python3 epNN.py OUT       # quick stills + safe-zone report per still
AUDIO_ONLY=1 python3 epNN.py OUT          # timing only
KITZZ_VOICE_MAP='{"hm_psi":"parler:Rohit:bright"}' python3 epNN.py OUT   # natural Indic Parler voice (preferred)
```
Kokoro fallback voice: hm_psi at PINTU_SPEED 1.28. Target 40-55 s.

## Setup notes (Dec 2026)
- pip install --break-system-packages skia-python kokoro-onnx soundfile pyloudnorm fonttools scipy librosa
- Fonts into /home/claude/fonts (Hind-Bold, Hind-SemiBold, YatraOne-Regular) via sparse clone of github.com/google/fonts.
- Parler: pip install torch; parler-tts==0.2.3; --no-deps -U "protobuf>=5.26". With torch >= 2.16 the `dac` package fails
  on `@torch.jit.script`: comment that decorator out in site-packages/dac/nn/layers.py (line ~18).
- Hind has no arrows/emoji: never put → ✗ or emoji in on-screen text.
