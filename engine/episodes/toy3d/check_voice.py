"""python3 check_voice.py EP   prints what faster-whisper hears next to the script; redo garbled lines with voice3.py EP <id>"""
import sys,glob,os,librosa,importlib.util
from faster_whisper import WhisperModel
D=sys.argv[1];s=importlib.util.spec_from_file_location('s',f'{D}/script.py');S=importlib.util.module_from_spec(s);s.loader.exec_module(S)
m=WhisperModel('small',device='cpu',compute_type='int8');h=lambda p:' '.join(x.text for x in m.transcribe(librosa.load(p,sr=16000)[0],language='hi')[0])
for l in S.LINES:
    p=f'{D}/takes/{l[0]}.wav';print(l[0],round(librosa.get_duration(path=p),1),'|',l[2],'|',h(p),flush=True)
for p in sorted(glob.glob(f'{D}/takes/crowd_*.wav')):print(os.path.basename(p),h(p))
