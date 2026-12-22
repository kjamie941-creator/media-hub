# 사용: python3 finish.py ep16.mp4 ep16.wav 출력.mp4  → 음량 맞춰 합치고 규격 검사
import sys,subprocess,json
v,a,o=sys.argv[1:4]
r=subprocess.run(['ffmpeg','-hide_banner','-i',a,'-af','loudnorm=I=-16:TP=-1.5:print_format=json','-f','null','-'],capture_output=True,text=True).stderr
d=json.loads(r[r.rindex('{'):r.rindex('}')+1]);g=min(-16-float(d['input_i']),-1.5-float(d['input_tp']))
subprocess.run(['ffmpeg','-v','error','-y','-i',v,'-i',a,'-map','0:v','-map','1:a','-c:v','copy','-af',f'volume={g}dB','-c:a','aac','-b:a','192k','-t','30','-movflags','+faststart',o],check=True)
p=json.loads(subprocess.run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',o],capture_output=True,text=True,check=True).stdout)
s=p['streams'][0];assert (s['width'],s['height'],int(s['nb_frames']))==(1080,1920,900),s
assert len(p['streams'])==2 and abs(float(p['format']['duration'])-30)<.1 and int(p['format']['size'])<90_000_000
subprocess.run(['ffmpeg','-v','error','-xerror','-i',o,'-f','null','-'],check=True);print('OK',o,p['format']['size'])
