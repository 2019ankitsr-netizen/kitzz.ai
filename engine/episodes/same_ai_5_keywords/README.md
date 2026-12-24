# Same AI, 5 keywords (Lucknow's Chota Imambara)

Format and look: see `engine/STYLE_KEYWORD_UPGRADE.md`. One three.js scene with 6 levels (0 = lazy prompt ... 5 = evening lights + bloom).

- `anim.js`: scene (`build(level)`), camera keys (`K`), wipes (`SEQ`), titles, captions. `frame(t)` returns one JPEG.
- `script.py`: voice lines (Devanagari) + captions (Roman), same word count per line.
- `sv.py`, `svall.py`: voice, Svara-TTS "Hindi (Male)" with the `<happy>` tag (Apache-2.0, GGUF on CPU, about 25x real time).
- `asm.py` -> `mktl.py` -> `audio.py`: join the voice, build `tl.json`, original score + SFX at -14 LUFS.
- `shoot.cjs`: `stills t1 t2 ...` (also prints text outside the safe zone) or `seg first last out.mp4`.

Setup: `npm i three@0.170 esbuild`, then patch `three/examples/jsm/objects/Water.js`: half-float render target, `vec3( 0.1 )` -> `vec3( 0.0 )`,
`rf0 = 0.3` -> `0.5`. Bundle: `npx esbuild anim.js --bundle --outfile=anim.out.js`.
Voice: a venv with `llama-cpp-python snac torch`; with torch >= 2.16 comment out `@torch.jit.script` in `snac/layers.py`.
