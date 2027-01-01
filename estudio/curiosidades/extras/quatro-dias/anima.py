import sys,base64,subprocess,functools,threading,http.server
from playwright.sync_api import sync_playwright
n,modo=sys.argv[1:3]
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory='/tmp/q'));threading.Thread(target=sv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell.real');g=b.new_page();g.on('pageerror',lambda e:print('ERRO',e));g.goto(f'http://127.0.0.1:{sv.server_port}/{n}.html');g.evaluate('()=>pronto')
    J=lambda t:base64.b64decode(g.evaluate('t=>jpg(t)',t))
    if modo=='c':g.evaluate('y=>{window.CY=y}',int(sys.argv[3]));open(f'capa_{n}.jpg','wb').write(J(float(sys.argv[4])))
    elif modo=='q':
        for i,t in enumerate(map(float,sys.argv[3:])):open(f'q_{n}_{i:02d}.jpg','wb').write(J(t))
    else:
        a,z,o=int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]
        e=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-r','30','-i','-','-c:v','libx264','-crf','12','-preset','fast','-pix_fmt','yuv420p',o],stdin=subprocess.PIPE)
        for k in range(a,z):e.stdin.write(J(k/30))
        e.stdin.close();e.wait()
    b.close()
