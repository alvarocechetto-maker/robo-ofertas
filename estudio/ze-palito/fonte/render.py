import asyncio,json,sys,os,base64,subprocess,textwrap
from playwright.async_api import async_playwright
R=json.load(open('/home/claude/serie/roteiro.json'));D=json.load(open('/home/claude/serie/vo/dur.json'))
NOCAP={'intro','end'}
def lst(ep,mode,lay):
  out=[]
  eps=[ep] if mode=='short' else [1,2,3,4,5]
  for e in eps:
    for sid,txt in R[str(e)]['cenas']:
      if sid in('plea','game','intro','recap'):continue
      if mode=='short' and not any(o['ep']==e for o in out):out.append({'id':'hook','ep':e,'vo':0,'cap':None})
      if mode=='full' and sid=='end' and e!=5:continue
      w=22 if lay=='v' else 44
      out.append({'id':sid,'ep':e,'vo':D[f'{e}_{sid}'],'cap':None if sid in NOCAP else '\n'.join(textwrap.wrap(txt,w))})
  return out
async def main(ep,mode,lay,outdir,stills=None,fps=30):
  os.makedirs(outdir,exist_ok=True)
  async with async_playwright() as p:
    b=await p.chromium.launch();pg=await b.new_page(viewport={'width':1080 if lay=='v' else 1920,'height':1920 if lay=='v' else 1080})
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto(f'file:///home/claude/serie/ep.html?lay={lay}&mode={mode}')
    info=await pg.evaluate('l=>build(l)',lst(ep,mode,lay))
    json.dump(info,open(outdir+'/timeline.json','w'))
    times=stills if stills is not None else [i/fps for i in range(int(info['DUR']*fps))]
    for i,t in enumerate(times):
      d=await pg.evaluate('t=>{render(t);return document.getElementById("c").toDataURL("image/jpeg",.88)}',t)
      open(f'{outdir}/f{i:05d}.jpg','wb').write(base64.b64decode(d.split(',')[1]))
    print('dur',round(info['DUR'],1),'frames',len(times),errs[:3])
if __name__=='__main__':
  ep,mode,lay,out=int(sys.argv[1]),sys.argv[2],sys.argv[3],sys.argv[4]
  st=json.loads(sys.argv[5]) if len(sys.argv)>5 else None
  asyncio.run(main(ep,mode,lay,out,st))
