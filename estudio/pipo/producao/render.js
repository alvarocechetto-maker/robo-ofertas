const L=require('./lib'),S=require('./scenes'),fs=require('fs'),{spawn}=require('child_process');const{W,H}=L;
const IR=.55;
function mk(n){const s=S[n],b=L.createCanvas(W,H);s.bg(b.getContext('2d'));const o=L.createCanvas(W,H),c=o.getContext('2d');
 return t=>{const k=s.cam(t),z=Math.max(1,k.z),cx=L.clamp(k.cx,W/2/z,W-W/2/z),cy=L.clamp(k.cy,H/2/z,H-H/2/z);c.save();c.translate(W/2,H/2);c.scale(z,z);c.translate(-cx,-cy);c.drawImage(b,0,0);s.draw(c,t);c.restore();s.over&&s.over(c,t);
  const last=n=='s5'||n=='fim';if(last){const a=L.ss(L.U(t,s.d-2,s.d-.2));c.fillStyle=`rgba(12,8,40,${a})`;c.fillRect(0,0,W,H)}
  const i=(n=='s0'||n=='i2')?1:t/IR,q=last?1:(s.d-t)/IR,u=L.ss(Math.min(i,q));if(u<1){c.fillStyle='#8fe6c6';c.beginPath();c.rect(0,0,W,H);c.arc(W/2,H/2,1110*u,0,L.TAU,true);c.fill('evenodd')}return o}}
module.exports=mk;
if(require.main===module)(async()=>{const[n,a]=process.argv.slice(2);const f=mk(n),d=S[n].d;
 if(a=='sheet'){const ts=process.argv[4].split(',').map(Number),m=L.createCanvas(640*3,360*Math.ceil(ts.length/3)),x=m.getContext('2d');ts.forEach((t,i)=>{x.drawImage(f(t),(i%3)*640,Math.floor(i/3)*360,640,360);x.fillStyle='#000';x.font='22px sans-serif';x.fillText(t,(i%3)*640+8,Math.floor(i/3)*360+24)});fs.writeFileSync(`sh_${n}.jpg`,m.toBuffer('image/jpeg',88));return}
 const N=d*30,p=spawn('ffmpeg',['-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgba','-s',`${W}x${H}`,'-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-video_track_timescale','15360',`${n}.tmp.mp4`],{stdio:['pipe','inherit','inherit']});
 for(let i=0;i<N;i++){if(!p.stdin.write(Buffer.from(f(i/30).data())))await new Promise(r=>p.stdin.once('drain',r))}
 p.stdin.end();p.on('close',k=>{if(!k)fs.renameSync(`${n}.tmp.mp4`,`${n}.mp4`);console.log(n,k)})})();
