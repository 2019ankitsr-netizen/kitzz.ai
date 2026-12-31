# toy3d: five 3D reel series for @kitzz.ai (Dec 2026)

| SERIES key | Series | Look | Voice | Music |
|---|---|---|---|---|
| raat | रात 2 बजे: Indian haunted places and mysteries, always told as legend, then the real explanation | moonlit ruins, fog, lightning | Indic Parler Rohit, tense and afraid (never whispering) | drone, heartbeat, wind |
| naksha | नक्शे की कहानी: one surprising story on a 3D India map | relief map, moving toy vehicle, number cards | Kokoro hm_omega 1.08 | travel pluck + wheels |
| gaanv | गाँव की गप्पें: Chacha's tall tales | sunny toy village | Indic Parler Aman, boastful; child = Divya +3 semitones | dholak groove |
| sharir | शरीर के अंदर: what happens inside the body, everyday science | teal see-through body, characters for molecules and sensors | Indic Parler Divya, bright | marimba |
| asmr | बस देखते रहो: silent food loops, 15 s | glossy food close-ups | none | real-time synthesized sizzle, bubbles, drips |

Posts Tue/Thu/Sat/Sun 9:11 PM IST. Drive queue `1u1LtmfLs9m01PS31DlQOVJ_CoVoOzPgs`, plan = highest `SERIES_PLAN_3DSeries*.txt`.

## Files
- `render.py` (frames, captions, hook, cards, chips, end card), `styles.py` (one look per series), `post.py` (score + effects, -14 LUFS),
  `prep.py` (timing), `voice_kokoro.py`, `check_voice.py`. Expressive voices use `../cartoon_katha/voice3.py`.
- `../light_chali_gayi/kit.js` (import as `/lcg/kit.js`): people, primitives, camera helpers.
- `sets/`: `fort.js` (fort, signboard, banyan, bats, boulder, ghost, tantrik, princess), `map.js` (india, at(lat,lon), route, train, palm, teaRows, temple, label),
  `village.js` (village().time(0 day..1 dusk), hut, tree, lauki, hen, buffalo, chacha, pumpkin, axe, handi), `body.js` (stage, glassHead, macro tongue, molecule, casein, mirchi, face()),
  `sunrise.js` (toyClock/clockPost .set(hours), toySun, dong() mountain village .set(day, t, sunX, sunY, dusk), kutch() salt desert at night, camel, teaGarden, twoClocks, pin,
  dayNight(root) .set(x) = moving day/night line on the map; labels at the map edge must be shifted inward),
  `winter.js` (use over village(): winter(V) .set(k 1 frost..0 summer, t) after V.time(); iceWord(txt, col) .freeze(k) .melt(k, t) = solid 3D Hindi word that ices over or melts into a puddle;
  bori sack, alaav campfire .tick(t), kulhad .set(k) with frozen tea, shawl(person, col), handpump, breath, rings, bubble(txt)). post.py sounds: shiver, freeze, icedrop, creak, drips, birds, moo,
  `kadhai.js` (kitchen lighting, kadhai, oil, bubbles, jalebi, cone, jhara). Add new sets or props as new exports; never change existing ones, so old episodes still render.
- `sets/india.json`: Survey of India boundary via DataMeet (CC BY 4.0). ALWAYS use this file for India's outline, never another map. Credit "Map data: DataMeet (CC BY 4.0)" in every naksha caption.
- `<ep>/script.py` + `<ep>/scene.js`: copy the newest episode of the SAME series.

## Script fields
LINES (id, speaker, voice text, caption text with the same word count, speed, pause, id), PVOICES or KOKORO, HOOK (two short parts, on screen from frame 1), LABEL, SAVE (line id, text) or None,
CTA (who, भेजो), optional CARDS [(line id, delay, [big, small], y)], SFX(T,E) cues. Silent episodes: LINES=[] and TIMELINE=[(id,start,end)].

## Build
Setup is the same as ../light_chali_gayi/README.md, plus Kokoro model files in /home/claude/models for naksha (check that the .onnx is about 325 MB; resume with curl -C - if the download breaks).
```
python3 ../cartoon_katha/voice3.py EP     # or: python3 voice_kokoro.py EP   (skip for asmr)
python3 check_voice.py EP ; python3 prep.py EP 48
python3 render.py EP still /tmp/s.jpg 0.3 2 5 ...    # LOOK: red box = safe zone; must print "violations []"
python3 render.py EP video /tmp/v.mp4                # background, about 3-7 min
python3 post.py EP /tmp/v.mp4 /tmp/<BASE>.mp4        # about -14 LUFS
```
Voice check: whisper `small` mishears good Hindi takes; confirm doubtful lines with `large-v3-turbo` before redoing them. On torch >= 2.16 the `@torch.jit.script` line in dac/nn/layers.py is indented.
## Look rules
Frame is tall and narrow: keep heroes inside x ±0.8 at camera distance 4-6. Action belongs between y 560 and 1040 (hook sits at 380-680 during line 1, captions at 1060-1230),
so aim the camera lower to lift the subject. Close-ups of faces need the front fill light. Something must move on screen in the first second.
Original drawings only: no logos, real people, brands, film or cartoon characters.
