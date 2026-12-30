const W=1080,H=1920,PI=Math.PI,sin=Math.sin,cos=Math.cos;
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),mix=(a,b,k)=>a+(b-a)*k,rp=(t,a,b)=>cl((t-a)/(b-a)),es=x=>{x=cl(x);return x*x*(3-2*x)},eo=x=>1-Math.pow(1-cl(x),3),ei=x=>cl(x)**2.4,
 pop=x=>{x=cl(x);return x<=0?0:1+2.2*Math.pow(x-1,3)+1.2*Math.pow(x-1,2)};
const G=(tr,c)=>`<g transform="${tr}">${c}</g>`,O=(o,c)=>o<=0?'':`<g opacity="${o}">${c}</g>`;
const rng=s=>()=>(s=(s*16807)%2147483647)/2147483647;
const tx=(x,y,s,t,f='#fff',sw=.22,an='middle')=>`<text x="${x}" y="${y}" text-anchor="${an}" font-family="Lilita One" font-size="${s}" fill="${f}" stroke="${N}" stroke-width="${s*sw}" stroke-linejoin="round" paint-order="stroke">${t}</text>`;
const carimbo=(x,y,t,k,cor='#e5231b',s=96,rot=-7)=>k<=0?'':G(`translate(${x} ${y>1200?y-90:y}) rotate(${rot}) scale(${mix(2.2,1,eo(k*1.6))})`,O(cl(k*4),`<rect x="${-t.length*s*.29-36}" y="${-s*.86}" width="${t.length*s*.58+72}" height="${s*1.3}" rx="22" fill="${cor}" stroke="${N}" stroke-width="12"/>`+tx(0,s*.12,s,t,'#fff',.14)));
const lin=(id,a)=>`<linearGradient id="${id}" x1="0" y1="0" x2="0" y2="1">${a.map((c,i)=>`<stop offset="${i/(a.length-1)}" stop-color="${c}"/>`).join('')}</linearGradient>`;
const hx=c=>[1,3,5].map(i=>parseInt(c.slice(i,i+2),16)),mc=(a,b,k)=>{a=hx(a);b=hx(b);return'#'+a.map((v,i)=>Math.round(mix(v,b[i],cl(k))).toString(16).padStart(2,'0')).join('')};
const fundo=(a,id='bg')=>`<defs>${lin(id,a)}</defs><rect x="-300" y="-300" width="1680" height="2520" fill="url(#${id})"/>`;
const estrelas=(n,s,t=0,dy=0)=>{const r=rng(s);let o='';for(let i=0;i<n;i++){const x=r()*W,y=(r()*2200+dy)%2200-150,z=2+r()*5;o+=`<circle cx="${x}" cy="${y}" r="${z}" fill="#fff" opacity="${.5+.45*sin(t*3+i)}"/>`}return o};
// câmera: zoom z em torno de (x,y), tremor e giro
const cam=(c,z=1,x=540,y=800,sh=0,t=0,rot=0)=>G(`translate(${x+sh*sin(t*71)} ${y+sh*cos(t*57)}) rotate(${rot}) scale(${z}) translate(${-x} ${-y})`,c);
const P=(e,p,x,y,s=1,r=0)=>G(`translate(${x} ${y}) rotate(${r}) scale(${s})`,curio(e,p));
const pisca=t=>(t%2.6)>2.48?{fecha:2}:{};
const vel=(n,s,t,cor='#fff',v=3000)=>{const r=rng(s);let o='';for(let i=0;i<n;i++){const x=r()*W,l=120+r()*280,y=(r()*2600+t*v)%2600-400;o+=`<path d="M${x} ${y}v${l}" stroke="${cor}" stroke-width="${5+r()*9}" stroke-linecap="round" opacity=".55"/>`}return o};
const raios=(cx,cy,t,cor,n=18,op=.55)=>Array.from({length:n},(_,i)=>{const a=i*2*PI/n+t*.35,b=a+PI/n;return`<path d="M${cx} ${cy}L${cx+2300*cos(a)} ${cy+2300*sin(a)}L${cx+2300*cos(b)} ${cy+2300*sin(b)}Z" fill="${cor}" opacity="${op}"/>`}).join('');
const confete=(t,s=5,n=50,x0=540,y0=700)=>{if(t<=0)return'';const r=rng(s),C=['#ffd20a','#ff5a3c','#4fd1ff','#7bea6d','#fff'];let o='';for(let i=0;i<n;i++){const a=r()*2*PI,v=500+r()*1100,x=x0+cos(a)*v*t,y=y0+sin(a)*v*t-300*t+1100*t*t;o+=`<rect x="-14" y="-9" width="28" height="18" fill="${C[i%5]}" stroke="${N}" stroke-width="4" transform="translate(${x} ${y}) rotate(${t*500*(r()-.5)*2+i*40})"/>`}return o};
const flash=k=>k<=0||k>=1?'':`<rect x="-300" y="-300" width="1680" height="2520" fill="#fff" opacity="${(1-k)*.9}"/>`;
// faixa do tema (fica o video todo) + placar com a meta. TEMA, META e DIAS vem de cada episodio
const placa=(a,b,k=1,bar)=>{const s=1+.12*Math.max(0,1-k*4),fs=Math.min(92,900/(TEMA.length*.56)),W1=968;
 if(DIAS&&/^DIA/.test(a))a+=' DE '+DIAS;
 const q=b.match(/^([\d.]+) (km|m)$/),L=t=>[...t].reduce((n,c)=>n+(/[.,: 1I]/.test(c)?.32:/[MWm]/.test(c)?.78:.57),0);
 const wa=L(a)*46+44+(bar==null?0:200),v=q&&META?q[1]:b,m=q&&META?'de '+META:'',wv=L(v)*62,wb=wv+(m?L(m)*42+16:0)+56;
 return`<g transform="translate(56 140)"><rect x="6" y="6" width="${W1-12}" height="106" rx="26" fill="#ffd20a" stroke="${N}" stroke-width="12"/><text x="${W1/2}" y="${59+fs*.36}" text-anchor="middle" font-family="Lilita One" font-size="${fs}" fill="${N}">${TEMA}</text></g>`+G(`translate(56 270) scale(${s})`,`<rect x="3" y="3" width="${wa-6}" height="78" rx="20" fill="${N}" stroke="#fff" stroke-width="5"/><text x="22" y="59" font-family="Lilita One" font-size="46" fill="#fff">${a}</text>${bar==null?'':G(`translate(${wa-206} 19)`,`<rect width="170" height="46" rx="10" fill="none" stroke="#fff" stroke-width="6"/><rect x="172" y="13" width="12" height="20" fill="#fff"/>`+[0,1,2].map(i=>i<bar?`<rect x="${10+i*52}" y="9" width="44" height="28" rx="5" fill="${bar>2?'#6be36f':bar>1?'#ffd20a':'#ff4b3a'}"/>`:'').join(''))}<g transform="translate(${wa+12} 0)"><rect x="5" y="5" width="${wb}" height="74" rx="20" fill="#fff" stroke="${N}" stroke-width="10"/><text x="30" y="64" font-family="Lilita One" font-size="62" fill="${N}">${v}${m?`<tspan font-size="42" dx="14" fill="#4a5578">${m}</tspan>`:''}</text></g>`)};
// legenda palavra a palavra
let BL=null;function blocos(){BL=[];let b=[];const f=()=>{if(b.length)BL.push(b);b=[]};LINHA.palavras.forEach((p,i)=>{const q=LINHA.palavras[i-1];if(q&&(q[3]!=p[3]||/[.!?:…,]$/.test(q[2])||b.map(z=>z[2]).join(' ').length+p[2].length>17||b.length>=4))f();b.push(p)});f()}
function legenda(T,y=1440){if(!BL)blocos();let i=BL.findIndex((b,k)=>T<(BL[k+1]?BL[k+1][0][0]:1e9));const b=BL[Math.max(0,i)];if(!b||T>b.at(-1)[1]+.5)return'';const k=cl((T-b[0][0])/.12+.3),txt=b.map(p=>p[2].replace(/[.,…]+$/,'').toUpperCase()),n=txt.join(' ').length,s=Math.min(112,1560/n);
 return G(`translate(500 ${y}) scale(${.86+.14*k})`,`<text text-anchor="middle" font-family="Lilita One" font-size="${s}" stroke="${N}" stroke-width="${s*.26}" stroke-linejoin="round" paint-order="stroke" xml:space="preserve">${b.map((p,j)=>`<tspan fill="${T>=p[0]-.03&&(!b[j+1]||T<b[j+1][0]-.03)?'#ffd20a':'#fff'}">${txt[j]}${j<b.length-1?' ':''}</tspan>`).join('')}</text>`)}
const linha=()=>LINHA;
function draw(T){const S=LINHA.seg;let i=S.findIndex((s,k)=>T<(S[k+1]?S[k+1][0]:1e9));const a=i?S[i][0]:0,b=S[i+1]?S[i+1][0]:LINHA.dur,t=T-a,d=b-a;
 const w=(pre,n=0)=>{const q=LINHA.palavras.filter(p=>p[3]===i&&p[2].toLowerCase().startsWith(pre));return q[n]?q[n][0]-a:999};
 const c={t,d,u:t/d,T,w,i};const punch=i?1+.07*(1-eo(t/.22)):1;
 const o=CENAS[i](c),[g,pl]=Array.isArray(o)?o:[o,''];
 document.getElementById('s').innerHTML=cam(g,punch)+(pl||'')+(c.semLeg?'':legenda(T,c.legY))}
