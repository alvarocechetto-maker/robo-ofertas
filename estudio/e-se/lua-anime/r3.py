import sys,base64,subprocess
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page();g.on('pageerror',lambda e:print(e))
    g.goto('file:///home/claude/anime/c.html');g.evaluate("document.fonts.ready")
    f=lambda t:base64.b64decode(g.evaluate(f"draw({t})").split(',')[1])
    open('capa.jpg','wb').write(base64.b64decode(g.evaluate('capa()').split(',')[1]))
    if sys.argv[1]=='s':
        for i,t in enumerate([25.9,26.5,26.9,27.2,27.6,28.4]):open(f's{i}.jpg','wb').write(f(t))
    else:
        o=subprocess.Popen('ffmpeg -y -loglevel error -f image2pipe -framerate 30 -c:v mjpeg -i - -c:v libx264 -crf 20 -preset veryfast -pix_fmt yuv420p z.tmp.mp4'.split(),stdin=subprocess.PIPE)
        for i in range(855):o.stdin.write(f(i/30))
        o.stdin.close();assert o.wait()==0
        import os;os.rename('z.tmp.mp4','z.mp4')
