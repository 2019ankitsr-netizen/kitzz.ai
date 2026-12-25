#!/bin/bash
# resumable: finished segments are skipped
N=1348;S=112;work(){ for((i=$1;i*S<N;i+=2));do a=$((i*S));b=$(((i+1)*S));((b>N))&&b=$N;f=seg/$(printf %02d $i).mp4;[ -f $f ]||{ node shoot.cjs seg $a $b seg/tmp$i.mp4 >>seg/log$1 2>&1 && mv seg/tmp$i.mp4 $f;};done;}
work 0 & work 1 & wait; echo RENDERED > seg/done
