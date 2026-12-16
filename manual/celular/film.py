import sys,json,subprocess,os
from playwright.sync_api import sync_playwright
T=json.load(open('t.json'));D=T[-1][1]+.02
a=sys.argv
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');g=b.new_page(viewport={'width':1080,'height':1920})
    g.add_init_script('window.T='+json.dumps(T));g.goto('file://'+os.path.abspath('p.html'));g.evaluate("seek(0);document.fonts.ready.then(()=>1)")
    if a[1]=='s':
        for i,t in enumerate(map(float,a[2].split(','))):
            g.evaluate(f'seek({t})');g.screenshot(path=f's{i:02}.jpg',type='jpeg',quality=85)
    else:
        n,N=int(a[2]),int(a[3]);F=round(D*30);f0,f1=F*n//N,F*(n+1)//N
        o=f'seg{n}.mp4';x=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','tmp_'+o],stdin=subprocess.PIPE)
        for f in range(f0,f1):
            g.evaluate(f'seek({f/30})');x.stdin.write(g.screenshot(type='jpeg',quality=92))
        x.stdin.close()
        if x.wait()==0: os.rename('tmp_'+o,o)
    b.close()
