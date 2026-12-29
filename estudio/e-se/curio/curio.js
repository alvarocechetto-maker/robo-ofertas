// Curió: personagem próprio do Curiosidades Curiosas, desenhado em SVG
const N='#0b1430',PELE='#b06f42',PS='#8f5531',CAB='#2b1712',AM='#ffd20a',AS='#e3a800',MAC='#12a594',MS='#0c7f73',BR='#ffffff';
const S=(d,w,c,o=12)=>`<path d="${d}" fill="none" stroke="${N}" stroke-width="${w+o*2}" stroke-linecap="round" stroke-linejoin="round"/><path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>`;
function rosto(e){const o={olho:[0,0],p:20,cima:0,sob:'neutra',boca:'sorriso',...e};let g='';
 for(const s of[-1,1]){const x=s*72;g+=`<circle cx="${x}" cy="8" r="66" fill="#eaf8ff" stroke="${N}" stroke-width="13"/>`;
  if(o.fecha===s||o.fecha===2)g+=`<path d="M${x-34} 14q34 -34 68 0" fill="none" stroke="${N}" stroke-width="13" stroke-linecap="round"/>`;
  else{g+=`<circle cx="${x+o.olho[0]}" cy="${8+o.olho[1]}" r="${o.p}" fill="${N}"/><circle cx="${x+o.olho[0]+o.p*.35}" cy="${8+o.olho[1]-o.p*.38}" r="${o.p*.32}" fill="#fff"/>`;if(o.cima)g+=`<path d="M${x-60} ${8-20}A66 66 0 0 1 ${x+60} ${8-20}Z" fill="${PS}" stroke="${N}" stroke-width="9"/>`}
  const[ext,int]={neutra:[0,0],brava:[-10,16],triste:[14,-12],alta:[-6,-18],duvida:s==1?[-22,-10]:[4,12]}[o.sob];g+=`<path d="M${x+s*38} ${-70+ext}L${x-s*34} ${-70+int}" stroke="${CAB}" stroke-width="17" stroke-linecap="round"/>`}
 g+=`<path d="M-9 4q9 -9 18 0" fill="none" stroke="${N}" stroke-width="12"/><ellipse cx="0" cy="58" rx="20" ry="14" fill="${PS}"/>`;
 g+={sorriso:`<path d="M-46 92q46 44 92 0" fill="none" stroke="${N}" stroke-width="13" stroke-linecap="round"/>`,
  aberta:`<path d="M-56 86h112q-4 62 -56 62t-56 -62z" fill="#6b1420" stroke="${N}" stroke-width="12" stroke-linejoin="round"/><path d="M-44 92h88v14h-88z" fill="#fff"/><path d="M-26 138q26 -24 52 0q-26 14 -52 0z" fill="#ff7b7b"/>`,
  grito:`<ellipse cx="0" cy="116" rx="40" ry="44" fill="#6b1420" stroke="${N}" stroke-width="12"/><path d="M-22 146q22 -22 44 0q-22 14 -44 0z" fill="#ff7b7b"/>`,
  dentes:`<rect x="-54" y="86" width="108" height="42" rx="18" fill="#fff" stroke="${N}" stroke-width="12"/><path d="M-27 88v38M0 88v38M27 88v38M-52 107h104" stroke="${N}" stroke-width="6"/>`,
  onda:`<path d="M-50 108q13 -22 25 0t25 0t25 0t25 0" fill="none" stroke="${N}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>`,
  reta:`<path d="M-34 106h62" stroke="${N}" stroke-width="13" stroke-linecap="round"/>`,
  torta:`<path d="M-34 108q36 -6 66 -24" fill="none" stroke="${N}" stroke-width="13" stroke-linecap="round"/>`}[o.boca];
 if(o.gota)g+=`<path d="M176 -40q30 44 0 60q-30 -16 0 -60z" fill="#7fd4ff" stroke="${N}" stroke-width="9"/>`;
 return g}
function cabeca(e={}){let c='';for(const[x,y,r]of[[-160,-20,46],[-172,40,42],[-150,92,34],[160,-20,46],[172,40,42],[150,92,34]])c+=`<circle cx="${x}" cy="${y}" r="${r}" fill="${CAB}" stroke="${N}" stroke-width="12"/>`;
 return `<g>${c}<path d="M-158 -60Q-168 176 0 178Q168 176 158 -60Z" fill="${PELE}" stroke="${N}" stroke-width="13"/><path d="M-120 110Q-60 168 0 170Q60 168 120 110Q70 150 0 150T-120 110Z" fill="${PS}" opacity=".55"/>${rosto(e)}
 <path d="M-176 -82Q-170 -254 0 -258Q170 -254 176 -82Z" fill="${AM}" stroke="${N}" stroke-width="14" stroke-linejoin="round"/><path d="M70 -240Q160 -210 166 -90H118Q118 -190 70 -240Z" fill="${AS}"/><path d="M-120 -130Q-108 -200 -60 -222" fill="none" stroke="#fff6b8" stroke-width="16" stroke-linecap="round"/>
 <rect x="-206" y="-104" width="412" height="44" rx="22" fill="${AM}" stroke="${N}" stroke-width="13"/><path d="M-190 -70h380" stroke="${AS}" stroke-width="9"/>
 <rect x="-62" y="-206" width="124" height="100" rx="26" fill="#3a4568" stroke="${N}" stroke-width="12"/><circle cx="0" cy="-156" r="38" fill="${e.luz===0?'#8894b8':'#e8fbff'}" stroke="${N}" stroke-width="10"/><circle cx="-10" cy="-166" r="12" fill="#fff"/></g>`}
const mao=(x,y,r=36)=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${PELE}" stroke="${N}" stroke-width="12"/>`;
function braco(p){const[x,y]=p.at(-1),d='M'+p.map(q=>q.join(' ')).join('L'),d2=p.length==3?`M${p[0]}Q${p[1]} ${p[2]}`:d;return S(d2,46,BR)+`<path d="${d2}" fill="none" stroke="#ff8a3c" stroke-width="46" stroke-dasharray="22 24"/>`+mao(x,y)}
// p: be/bd = braço esq/dir (3 pontos), pe/pd = pernas, cab = [x,y,rot], frente = SVG entre corpo e mãos
function curio(e={},p={}){const q={be:[[-92,226],[-190,290],[-150,390]],bd:[[92,226],[190,290],[150,390]],pe:[[-46,430],[-52,500],[-56,560]],pd:[[46,430],[52,500],[56,560]],cab:[0,0,0],atras:'',frente:'',...p};
 const bota=(P,s)=>{const[x,y]=P.at(-1);return `<path d="M${x-34} ${y-26}h66v34q${s*2} 0 ${s>0?30:0} 14v26h${s>0?-96:-66}v0z" fill="none"/><path d="${s>0?`M${x-36} ${y-24}h70v28q42 4 42 42h-112z`:`M${x+36} ${y-24}h-70v28q-42 4 -42 42h112z`}" fill="${AM}" stroke="${N}" stroke-width="12" stroke-linejoin="round"/>`};
 const perna=(P,s)=>S('M'+P.map(a=>a.join(' ')).join('L'),58,MAC)+bota(P,s);
 return `<g>${q.atras}${perna(q.pe,-1)}${perna(q.pd,1)}
 <path d="M-104 196Q-128 330 -112 440Q0 486 112 440Q128 330 104 196Q0 160 -104 196Z" fill="${BR}" stroke="${N}" stroke-width="13"/><path d="M-110 226Q0 252 110 226M-114 262Q0 288 114 262" fill="none" stroke="#ff8a3c" stroke-width="20"/>
 <path d="M-76 268H76L118 330Q124 390 112 440Q0 486 -112 440Q-124 390 -118 330Z" fill="${MAC}" stroke="${N}" stroke-width="12" stroke-linejoin="round"/><path d="M-70 272L-84 188M70 272L84 188" stroke="${N}" stroke-width="42"/><path d="M-70 276L-84 190M70 276L84 190" stroke="${MAC}" stroke-width="22"/><circle cx="-68" cy="290" r="13" fill="${AM}" stroke="${N}" stroke-width="7"/><circle cx="68" cy="290" r="13" fill="${AM}" stroke="${N}" stroke-width="7"/>
 <rect x="-50" y="318" width="100" height="92" rx="20" fill="${MS}" stroke="${N}" stroke-width="10"/><path d="M-18 350q2 -20 20 -20q22 0 20 20q-2 14 -20 20v12" fill="none" stroke="${AM}" stroke-width="13" stroke-linecap="round"/><circle cx="2" cy="398" r="7.500" fill="${AM}"/>
 ${q.frente}<g transform="translate(${q.cab[0]} ${q.cab[1]}) rotate(${q.cab[2]})">${cabeca(e)}</g>${braco(q.be)}${braco(q.bd)}${q.maos||''}</g>`}
module.exports={curio,cabeca,N,AM,MAC};
