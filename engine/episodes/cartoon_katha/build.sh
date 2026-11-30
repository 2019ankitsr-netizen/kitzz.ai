#!/bin/bash
# usage: ./build.sh epNN BaseName   -> renders epNN to ../../../queue/BaseName.mp4 (voice must already be in epNN/takes or will be generated)
set -e
EP=$1; BASE=$2; HERE=$(cd "$(dirname "$0")" && pwd); cd "$HERE"
[ -f "$EP/timeline.json" ] && [ -f "$EP/vo.wav" ] || python3 voice3.py "$EP"
python3 audio.py "$EP"
export EPDIR="$HERE/$EP"
N=$(python3 -c "import json;t=json.load(open('$EP/timeline.json'));print(int((t[-1]['end']+0.5)*30))"); H=$((N/2))
python3 engine.py r 0 $H /tmp/${EP}_a.mp4 & python3 engine.py r $H $N /tmp/${EP}_b.mp4; wait
printf "file '/tmp/${EP}_a.mp4'\nfile '/tmp/${EP}_b.mp4'\n" > /tmp/${EP}_l.txt
ffmpeg -v error -y -f concat -safe 0 -i /tmp/${EP}_l.txt -i "$EP/mix.wav" -map 0:v -map 1:a -c:v copy -af "volume=1.5dB,alimiter=limit=0.85:level=false" -c:a aac -b:a 192k -shortest -movflags +faststart "../../../queue/$BASE.mp4"
ffmpeg -hide_banner -i "../../../queue/$BASE.mp4" -af ebur128 -f null - 2>&1 | grep "I:" | tail -1
