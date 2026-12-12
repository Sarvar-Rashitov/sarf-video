import re,subprocess,sys
tags=open("tools/sfx_tags.html",encoding="utf-8").read()
cues=re.findall(r'src="([^"]+)" data-start="([\d.]+)" data-duration="[\d.]+" data-track-index="\d+" data-volume="([\d.]+)" data-audio-group="mix"',tags)
args=["ffmpeg","-v","error","-i","assets/audio/bgm-90s.wav"]
for f,s,v in cues: args+=["-i",f]
fl=[]
for i,(f,s,v) in enumerate(cues,1):
    ms=int(float(s)*1000); fl.append(f"[{i}]volume={v},adelay={ms}|{ms},apad=whole_dur=90[s{i}]")
ins="".join(f"[s{i}]" for i in range(1,len(cues)+1))
fl.append(f"[0]{ins}amix=inputs={len(cues)+1}:normalize=0:duration=first,volume=2.6dB,alimiter=limit=0.708:level=disabled[m]")
out=sys.argv[1]
subprocess.run(args+["-filter_complex",";".join(fl),"-map","[m]","-ar","48000","-y",out],check=True)
