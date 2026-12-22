#!/bin/bash
# One-time setup for a fresh session (CPU only). Run from this folder.
set -e
pip install --break-system-packages -q skia-python soundfile scipy librosa faster-whisper torch
pip install --break-system-packages -q "git+https://github.com/huggingface/parler-tts.git"
pip install --break-system-packages -q --no-deps "protobuf>=5.26"
# torch >= 2.16 removed torch.jit.script: patch the dac package so parler-tts imports
F=$(python3 -c "import importlib.util as u;print(u.find_spec('dac').submodule_search_locations[0])")/nn/layers.py; sed -i 's/^@torch.jit.script/# @torch.jit.script/' "$F" || true
which rubberband >/dev/null 2>&1 || true   # ffmpeg's rubberband filter is used for pitch shifts
python3 -c "import skia, parler_tts, torch; print('setup ok')"
