import asyncio,json,sys,os,base64
from playwright.async_api import async_playwright
D=json.load(open('/home/claude/serie/vo_tut/dur.json'))
async def main(outdir,stills=None,fps=30):
  os.makedirs(outdir,exist_ok=True)
  async with async_playwright() as p:
    b=await p.chromium.launch();pg=await b.new_page(viewport={'width':1080,'height':1920})
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto('file:///home/claude/serie/tut.html')
    info=await pg.evaluate('l=>build(l)',[{'id':k,'ep':9,'vo':D[k]} for k in ['intro','step1','step2','step3','end']])
    json.dump(info,open(outdir+'/timeline.json','w'))
    times=stills if stills is not None else [i/fps for i in range(int(info['DUR']*fps))]
    for i,t in enumerate(times):
      d=await pg.evaluate('t=>{render(t);return document.getElementById("c").toDataURL("image/jpeg",.88)}',t)
      open(f'{outdir}/f{i:05d}.jpg','wb').write(base64.b64decode(d.split(',')[1]))
    print('dur',round(info['DUR'],1),len(times),errs[:3])
st=json.loads(sys.argv[2]) if len(sys.argv)>2 else None
asyncio.run(main(sys.argv[1],st))
