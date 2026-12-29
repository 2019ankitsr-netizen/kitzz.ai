"""Steps used for the 29 Dec 2026 build (run in this order):
1) python3 audio_only.py OUT            -> Parler Divya:news voice lines in OUT/cache
2) python3 finish.py trim OUT           -> caps silent runs inside each voice line at 0.28 s (Parler leaves long pauses)
3) KITZZ_NAT_SPEED=1.15 python3 build.py OUT
4) python3 finish.py loud OUT           -> +1.7 dB + limiter so the final mix measures -14 LUFS (pyloudnorm), re-mux -> _final.mp4
"""
import sys, glob, subprocess, numpy as np, soundfile as sf
mode, out = sys.argv[1], sys.argv[2]; N = "Trending_AIKa2026_CardStack_HN"
if mode == "trim":
    for f in sorted(glob.glob(f"{out}/cache/*.wav")):
        a, sr = sf.read(f, dtype="float32"); fr = int(sr * .02)
        e = np.array([np.sqrt(np.mean(a[i:i + fr] ** 2)) for i in range(0, len(a), fr)]); keep = np.ones(len(a), bool); run = 0
        for j, v in enumerate(e):
            run = run + 1 if v < .01 else 0
            if run > 14: keep[j * fr:(j + 1) * fr] = False
        sf.write(f, a[keep], sr)
else:
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{out}/{N}.wav", "-af", "volume=1.7dB,alimiter=limit=0.89:level=false", "-ar", "48000", f"{out}/n.wav"], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{out}/{N}.mp4", "-i", f"{out}/n.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", f"{out}/{N}_final.mp4"], check=True)
    import pyloudnorm as pyln; x, sr = sf.read(f"{out}/n.wav"); print("LUFS", round(pyln.Meter(sr).integrated_loudness(x), 2))
