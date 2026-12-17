// Teste do jogo: 32 partidas simuladas ate a chegada + fotos s_v*.jpg / s_h*.jpg na pasta atual.
// Antes: python3 montar.py /tmp/tonelada_teste.html teste   Depois: node testar.cjs (nenhum erro na lista [] e todas com CHEGOU)
const {chromium}=require(process.env.PW||'/opt/npm-tools/node_modules/playwright');
(async()=>{const b=await chromium.launch();let n=0;
for(const vp of [{width:390,height:760},{width:844,height:390}]){
const p=await b.newPage({viewport:vp});const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()=='error')errs.push(m.text())});
await p.goto('file:///tmp/tonelada_teste.html');await p.waitForTimeout(500);
const r=await p.evaluate(()=>{const T=__t,out=[];window.requestAnimationFrame=()=>0;let n=1e6;const tick=()=>{n+=33;T.loop(n)};
for(let g=0;g<16;g++){let cont=0,k=0;T.tap();tick();const sk=[1,.5,.3,.2][g%4];
 for(k=0;k<20000;k++){if(Math.random()<sk)T.bot();if(g%4==3&&Math.random()<.02)T.tap();tick();if(T.s.st=='fim'){cont++;for(let i=0;i<30;i++)tick();T.tap()}if(T.s.st=='chegou'&&T.s.over>5){out.push('CHEGOU '+Math.round(k*.033)+'s cont='+cont+' patos='+T.s.ducks);break}}
 if(T.s.st!='chegou')out.push('nao '+T.s.st+Math.round(T.s.m));}return out});
console.log(vp.width,r.join(' | '),errs);await p.close()}
// fotos
for(const [vp,n2] of [[{width:390,height:760},'v'],[{width:844,height:390},'h']]){const p=await b.newPage({viewport:vp});await p.goto('file:///tmp/tonelada_teste.html');await p.waitForTimeout(400);
 const shot=async k=>p.screenshot({path:`s_${n2}${k}.jpg`,type:'jpeg',quality:80});
 await p.evaluate(()=>{window.n=1e6;window.requestAnimationFrame=()=>0;window.go=(s,bot)=>{for(let i=0;i<s*30;i++){if(bot)__t.bot();n+=33;__t.loop(n)}}});
 await shot(0);await p.evaluate(()=>{__t.tap();go(.1);__t.set(460);go(2,1)});await shot(1);
 await p.evaluate(()=>{for(let i=0;i<4000&&__t.s.st!='fim';i++)go(.04)});await p.evaluate(()=>go(1.2));await shot(2);
 await p.evaluate(()=>{__t.tap();go(.1);__t.set(585);for(let i=0;i<900&&__t.s.st!='chegou';i++)go(.04,1);go(.4)});await shot(3);await p.evaluate(()=>go(2));await shot(4);await p.evaluate(()=>go(2.6));await shot(5);console.log(await p.evaluate(()=>JSON.stringify(__t.s)))}
await b.close()})()
