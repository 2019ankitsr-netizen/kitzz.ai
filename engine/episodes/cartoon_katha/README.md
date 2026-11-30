# Cartoon Katha (Hindi animated mythology stories)

Flat cartoon characters (skia-python) in low-poly scenes, Indic Parler-TTS voices (Rohit narrator), word-pop Roman Hinglish captions.

Pipeline per episode folder `epNN/` (script.py = LINES + PVOICES, shots.py = per-shot drawing, cues.py = music/sfx):
1. `python3 voice3.py epNN` (Indic Parler-TTS via RXD03/indic-parler-tts, CPU ~10x realtime) -> epNN/vo.wav + timeline.json
2. `EPDIR=$PWD/epNN python3 engine.py stills 2 10 30` to check frames
3. `python3 audio.py epNN` (original music + sfx, ducking, -14 LUFS)
4. `EPDIR=$PWD/epNN python3 engine.py r 0 <N> out.mp4` (split in halves for 2 cores), then mux with mix.wav.
Fresh session: `./setup.sh` once, then `./build.sh epNN BaseName` writes queue/BaseName.mp4. Font is in fonts/. New episode = copy the closest epNN folder, rewrite LINES/PVOICES (Devanagari and Roman lines must have the same word count), shots and cues. Reuse characters from cast.py and the extra art in ep02/ep03 shots.py (Krishna, Bhairav, Brahma, Vishnu, dog, peepal, ghats, temple, soldiers, kapal...).
