import sys,base64,subprocess
from playwright.sync_api import sync_playwright
F0,F1=217,777
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(); g.on('pageerror',lambda e:print('ERRO',e)); g.goto('file:///tmp/w/pelinhos.html')
    if len(sys.argv)>1:
        for i,t in enumerate(map(float,sys.argv[1:])): open(f'/tmp/w/q{i:02d}.jpg','wb').write(base64.b64decode(g.evaluate('t=>jpg(t)',t)))
    else:
        e=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-r','30','-i','-','-c:v','libx264','-crf','12','-preset','fast','-pix_fmt','yuv420p','/tmp/w/anim.mp4'],stdin=subprocess.PIPE)
        for k in range(F0,F1): e.stdin.write(base64.b64decode(g.evaluate('t=>jpg(t)',k/30)))
        e.stdin.close(); e.wait()
    b.close()
