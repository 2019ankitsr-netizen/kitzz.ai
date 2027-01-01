# लाइट चली गई — 90s की रातें (Hindi nostalgia, 3D toy diorama)

90s childhood nights in India: power cuts, antenna, VCR nights, rooftop stories. Warm lantern-lit 3D with original
toy-style characters (Bhai in orange, Behen in yellow with plaits, Mummy, Papa, Dadi), a soft storyteller voice, crowd shouts.
Posts Mon/Wed/Fri 7:19 PM IST. Drive queue folder `11YXurePHfFJXHbNlp5O76cMZKRJLtLHM`, plan = highest `SERIES_PLAN_LightChaliGayi*.txt`.

## Files
- `kit.js` — the world: `person({kind:'boy'|'girl'|'mummy'|'papa'|'dadi'})` with `.sit() .arms(L,R) .talk(t,on) .blink(t) .sleep()`,
  `room() .power(0..1)`, `rooftop() .town(0..1)`, `lantern() charpai() handfan() tv() handShadow('dog'|'bird')`, primitives `box cyl ball cap mesh tex glow`, `cam`, `path`, `ramp`.
  arms arrays = [shoulder x, y, z, elbow x, elbow z]; -2.7 = straight up, elbow x negative = bend forward.
  Added in ep02: `antenna() .set(a)`, `snowTV() .draw(t, signal 0..1)`, `owl()`, `chai()`, `nightHouse(true)` = dolls'-house cutaway (room + railed roof, roof floor at `.RY`),
  `nightHouse(false)` = house front with a big window. post.py sounds: static, creak, flap, hoot, clink. Cutaway shots: put roof people at x < -1 so the label and save chip stay clear.
  Added in ep03: `hall() .flick(t) .day(k)` = room full of neighbours seen from the TV's side (window with faces at `.BZ`), `rickshaw() .roll(a)`, `vcr() .slot(k) .set(t)`,
  `cassette(txt,col)`, `garland()`, `chadar(w,col) .set(k)` bedsheet pulled over sleepers, `zed('Z')` snore letters. post.py sounds: tring, clunk, seeti, crackle, snore, birds.
  Voice: write VCR as "वी सी आर" (three words) so every letter is heard. Hall camera about 6 m away keeps ten faces inside the safe zone.
  Added in ep04: `reach(p,'L'|'R',[x,y,z])` puts a hand on a world point (use it for anything held), `classroom() .tick(t)` (day set) + `desk(w,h)`, `card(kind) .open(k)` with child-drawn art
  ('saal','scene','madam','dost','dadi' via `cardArt`), `paper() .draw(k) .tip(k)` live rainbow drawing, `sketchPen(col,capped)`, `penCap()`, `glitter(n) .shake() .burst() .hide()`, `faceGlitter(p)`,
  `glitterJar()`, `specs(p)`, `schoolBag()`, `trunk() .open(k)`. post.py sounds: scribble, drip, shaker. Keep loud sounds off the first second of a line, they mask the first word.
  Added in ep05: `sardiRoom() .mode(night,dark,morning) .modern(bool)` winter bedroom, `palang()` wide bed (mattress top y .5, pillows z -.7), `razai(w,{a,b,plain})` quilt with
  `.sit({cx,bodies,t,wave})` / `.lie({...})` / `.edge(x)` (slide `cx` for a tug of war; put it at y .5), `aangan() .tick(t)` courtyard + `alav() .set(t)` bonfire (outdoor sets only), `woolCap(p) monkeyCap(p) muffler(p)`,
  `shawl(p) .on(bool)`, `peanut() shellHalf() bigShell() .open(k) thonga()`. post.py sounds: fire, rustle, chatter. Four people across need x ±.87 and the camera about 6.3 m away.
  Setup note (Jan 2027): the torch.jit.script line is in dist-packages/dac/nn/layers.py on this image.
- `index.html`, `render.py` — headless Chrome renders 720x1280 frames; Python adds captions, hook, chips, torch-beam wipe at 1080x1920.
- `ep01/script.py` (lines, hook, chip, end card, crowd, sound cues) + `ep01/scene.js` (one branch per line id). COPY THIS FOLDER for a new episode.
- `prep.py` timing, `crowd.py` street shouts, `check_voice.py` speech check, `post.py` score + SFX + -14 LUFS. Voice engine = `../cartoon_katha/voice3.py`.

## Setup (new session)
```
pip install --break-system-packages skia-python soundfile pyloudnorm fonttools scipy librosa opencv-python-headless faster-whisper kokoro-onnx playwright
pip install --break-system-packages torch; pip install --break-system-packages parler-tts==0.2.3; pip install --break-system-packages --no-deps -U "protobuf>=5.26"
# torch >= 2.16: comment out the "@torch.jit.script" line in site-packages/dac/nn/layers.py
python3 -c "from huggingface_hub import snapshot_download; snapshot_download('RXD03/indic-parler-tts')"
mkdir -p /home/claude/npm && cd /home/claude/npm && npm i three@0.170.0
# fonts into /home/claude/fonts: Hind-Bold, Hind-SemiBold, YatraOne-Regular (sparse clone of github.com/google/fonts, ofl/hind + ofl/yatraone)
```
## Build (from this folder; NN = episode)
```
python3 ../cartoon_katha/voice3.py epNN      # background, about 2-3 min per line on 2 CPUs; "epNN <id>" redoes a line
python3 crowd.py epNN                        # skip if CROWD = {}
python3 check_voice.py epNN                  # every line must be heard correctly
python3 prep.py epNN 50                      # -> tl.json
python3 render.py epNN still /tmp/s.jpg 0.4 1.6 5 9 ...   # LOOK at it: red box = safe zone; must print "violations []"
python3 render.py epNN video /tmp/v.mp4      # run in background
python3 post.py epNN /tmp/v.mp4 /tmp/<BASE>.mp4            # must print LUFS about -14
```
## Look rules
Dark scenes still need readable faces (room() and rooftop() have front fill lights; keep them). Keep people inside x ±0.8 at camera distance 4-5, because the
frame is tall and narrow. Faces between y 269 and 1050; captions sit at y 1060-1230. Captions and hook lines come from script.py automatically.
Original drawings only: no channel logos, film posters, real people, brands or known characters (TV screens show our own bouncing red ball).
