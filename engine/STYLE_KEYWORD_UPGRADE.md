# "Upgrade" format and cinematic look (25 Dec 2026)

The user shared a reference reel (a Banaras ghat going from boxy to cinematic, one keyword at a time), approved our own
pilot look (Lucknow's Chota Imambara, `engine/episodes/same_ai_5_keywords/`) and asked for the other relevant series to use
"this form style". Never copy the reference's scene, character, wording or art. There are two separate parts:

## A. The FORMAT: one scene, upgraded step by step
Use it only when the topic really is a sequence of fixes or layers on ONE thing.

1. 0-1.5 s: the BAD version, full screen, one short line ("Ye AI ne banaya hai!").
2. By about 2 s: a glowing slanted line wipes to the FINISHED version ("Aur ye BHI!").
3. "Farak sirf N keywords / steps ka" with a big N. N = 3 to 5, never 8. Then back to the bad version.
4. Each step (5-7 s): say what is still WRONG ("Kisi ki parchhai hi nahi hai!") -> big step title with "2/5" -> wipe -> hold on
   the improvement, with the camera moving close to the exact thing that changed.
5. The last step is the biggest visual jump. Hold it for 2 s with no title on screen.
6. Recap list of all steps (the save moment) + a send card naming one specific person. The last line runs into the first line.

Rules
- Same scene and same camera on both sides of a wipe, so the viewer sees exactly what changed.
- Every step must be visibly different when the sound is off. If a step can't be seen, drop it.
- A row of N small dots above the captions shows progress. Soft save chip at about 40%.
- 35-50 s. The usual rules still apply: hook within 1.5 s, safe zone, no stamp shots, no whispering, -14 LUFS.

## B. The LOOK: cinematic layers for 3D scenes
Add these to a scene in this order. Each one is a small, separate change (see `anim.js`):
1. Detail: cusped arches, fluted domes, mouldings, railings, instead of plain boxes.
2. Materials: roughness, metal and normal maps drawn in code (no downloaded textures).
3. One key light that casts soft shadows. Keep the shadow map static when nothing in the scene moves.
4. Water that reflects the scene (three.js `Water`, half-size reflection, `distortionScale` 0.5-0.7).
5. Evening light: dusk sky, warm uplights, diyas or bulbs that switch on in sequence, then light bloom
   (strength about 0.3, threshold 1.0). Too much light washes the scene out, so check a still first.

Respect: religious places get geometric or floral ornament, never made-up scripture.

## Which series use what
| Series | Use |
|---|---|
| Same AI, 5 keywords (Build with AI) | A + B in full |
| Pintu Painter | A, in its own Wall Cutaway Comic look (one bad wall repaired step by step) |
| Gita shlok series | B only: water reflection, diyas lighting up, bloom. Keep the figurines and the story structure |
| Cartoon Katha | B only, in flat 2D: warm glow, lamps lighting in sequence, water reflection. Never a numbered list |
| Dev Katha, Tyohar, AI Ki Kahani, Trending, Hanuman Chalisa | unchanged, they have their own approved looks |

## Rendering
`same_ai_5_keywords/README.md` has the steps. Every page exposes `frame(t)`; a frame takes roughly 0.2-3 s on 2 CPUs without a GPU.
