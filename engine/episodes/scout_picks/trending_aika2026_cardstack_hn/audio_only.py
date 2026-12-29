import os, sys
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", ".."))
from reel import Reel
from lines import LINES
R = Reel("Trending_AIKa2026_CardStack_HN", "swiss", LINES, tone="bright", seed=1230, tail=.4)
R.build_audio(sys.argv[1] + "/cache")
for L in LINES: print(L.tag, round(L.t1 - L.t0, 2))
print("dur", round(R.dur, 2))
