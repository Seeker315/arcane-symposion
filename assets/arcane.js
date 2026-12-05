// Arkaner Staub, aufglimmende Zeichen und Einblenden. Bei reduzierter Bewegung bleibt alles still.
(()=>{
const still=matchMedia('(prefers-reduced-motion: reduce)').matches;
document.documentElement.classList.add('js');

// Titel in Buchstaben zerlegen
const h=document.querySelector('.hero h1');
if(h&&!still){const txt=h.textContent;h.setAttribute('aria-label',txt);h.classList.add('glyphs');h.textContent='';
 let i=0;txt.trim().split(/\s+/).forEach((w,k)=>{if(k)h.appendChild(document.createTextNode(' '));
  const wd=document.createElement('span');wd.className='wd';wd.setAttribute('aria-hidden','true');
  [...w].forEach(ch=>{const s=document.createElement('span');s.textContent=ch;s.style.animationDelay=(1.0+i++*0.05)+'s';wd.appendChild(s)});
  i++;h.appendChild(wd)})}

// Abschnitte beim Scrollen
const els=[...document.querySelectorAll('main section, .orn')].filter(el=>!el.classList.contains('hero'));
els.forEach(el=>{if(!el.classList.contains('orn'))el.setAttribute('data-reveal','')});
if('IntersectionObserver' in window&&!still){const io=new IntersectionObserver(es=>es.forEach(en=>{if(en.isIntersecting){en.target.classList.add('on');io.unobserve(en.target)}}),{rootMargin:'0px 0px -8% 0px'});els.forEach(el=>io.observe(el))}
else els.forEach(el=>el.classList.add('on'));

// Die Hand: folgt Zeiger oder Finger; ohne Zeiger wandert sie langsam selbst durch den Saal.
// Ihr Licht legt die Wandinschrift frei, lässt den Staub kreisen und neigt das Siegel.
const root=document.documentElement,cv=document.querySelector('.motes');
if(!cv||still)return;
const cx=cv.getContext('2d');let W,H,D,P=[],t0=performance.now(),run=true;
const GOLD='186,212,255',VIO='184,152,255',BLUE='150,200,255'; // arkane Variante: GOLD trägt Silberblau
const hand={x:0,y:0,tx:0,ty:0,last:-1e9,glow:0};
function size(){D=Math.min(devicePixelRatio||1,2);W=innerWidth;H=innerHeight;cv.width=W*D;cv.height=H*D;cx.setTransform(D,0,0,D,0,0)}
function mote(fresh){const top=Math.random()<.55;return{x:top?W*(.5+(Math.random()-.5)*.7):Math.random()*W,y:fresh?Math.random()*H:H+10,
 r:.5+Math.random()*1.6,v:6+Math.random()*16,a:Math.random()*Math.PI*2,s:.3+Math.random()*.9,c:Math.random()<.7?GOLD:VIO,ph:Math.random()*6.3}}
size();hand.x=hand.tx=W*.62;hand.y=hand.ty=H*.3;
const N=Math.round(Math.min(90,W*H/16000));for(let i=0;i<N;i++)P.push(mote(true));
addEventListener('resize',size);
document.addEventListener('visibilitychange',()=>{run=!document.hidden;if(run){t0=performance.now();requestAnimationFrame(f)}});
// Arkanes am Mauszeiger (nur feiner Zeiger, nicht auf Touch), alles violett:
// ein Schweif aus Staub, dazwischen echte Glyphen des Tabletts, die aufsteigen und verlöschen,
// und in Abständen ein kleiner Glyphenkreis, der aufgeht wie ein Treffer des Arcane Blast.
const fine=matchMedia('(pointer:fine)').matches,TR=[],GL=[],RG=[],ptr={x:0,y:0,px:null,py:null,acc:0,ring:0};
const LIL='206,188,255',SHEET=document.createElement('canvas');let sheetOk=false;
if(fine){const im=new Image();im.onload=()=>{SHEET.width=im.width;SHEET.height=im.height;const g=SHEET.getContext('2d');g.drawImage(im,0,0);
 g.globalCompositeOperation='source-in';g.fillStyle=`rgb(${VIO})`;g.fillRect(0,0,im.width,im.height);sheetOk=true};
 im.src=new URL('score/glyphs.png',document.currentScript.src).href}
function glyph(k,x,y,sz,rot,al){if(!sheetOk)return;const c=96,sx=(k%4)*c,sy=(k>>2)*c;
 cx.save();cx.globalAlpha=al;cx.translate(x,y);cx.rotate(rot);cx.drawImage(SHEET,sx,sy,c,c,-sz/2,-sz/2,sz,sz);cx.restore()}
addEventListener('pointermove',e=>{hand.tx=e.clientX;hand.ty=e.clientY;hand.last=performance.now();
 if(fine&&e.pointerType!=='touch'){ptr.x=e.clientX;ptr.y=e.clientY;if(ptr.px===null){ptr.px=ptr.x;ptr.py=ptr.y}}},{passive:true});
addEventListener('pointerleave',()=>{ptr.px=null},{passive:true});
function trail(dt){
 if(ptr.px!==null){let dx=ptr.x-ptr.px,dy=ptr.y-ptr.py,d=Math.hypot(dx,dy);
  while(d>=9){const k=9/d;ptr.px+=dx*k;ptr.py+=dy*k;dx=ptr.x-ptr.px;dy=ptr.y-ptr.py;d=Math.hypot(dx,dy);ptr.acc+=9;ptr.ring+=9;
   if(TR.length<90){const a=Math.random()*6.283,sp=4+Math.random()*10;
    TR.push({x:ptr.px+(Math.random()-.5)*6,y:ptr.py+(Math.random()-.5)*6,vx:Math.cos(a)*sp,vy:Math.sin(a)*sp-6,
     r:.6+Math.random()*1.3,life:0,dur:.8+Math.random()*.9,spin:(Math.random()<.5?-1:1)*(1.2+Math.random()*1.6),c:Math.random()<.6?VIO:LIL})}
   if(ptr.acc>=72&&GL.length<24){ptr.acc=0;GL.push({k:Math.random()*16|0,x:ptr.px+(Math.random()-.5)*14,y:ptr.py+(Math.random()-.5)*14,
     vx:(Math.random()-.5)*10,vy:-6-Math.random()*8,rot:(Math.random()-.5)*.5,vr:(Math.random()-.5)*.6,sz:14+Math.random()*7,life:0,dur:1.4+Math.random()*.6})}
   if(ptr.ring>=420&&RG.length<3){ptr.ring=0;RG.push({x:ptr.px,y:ptr.py,life:0,dur:1.5,rot:Math.random()*6.283,ks:[0,1,2,3,4,5].map(()=>Math.random()*16|0)})}}}
 for(let i=TR.length-1;i>=0;i--){const t=TR[i];if((t.life+=dt)>t.dur){TR.splice(i,1);continue}
  const c=Math.cos(t.spin*dt),s=Math.sin(t.spin*dt),vx=t.vx*c-t.vy*s;t.vy=t.vx*s+t.vy*c;t.vx=vx;   // rollt sich ein
  t.vx*=1-dt*.8;t.vy*=1-dt*.8;t.x+=t.vx*dt;t.y+=t.vy*dt;
  const u=t.life/t.dur,al=Math.sin(Math.PI*Math.min(1,u*1.6+.15))*.6*(1-u*.4),rr=t.r*4;
  const g=cx.createRadialGradient(t.x,t.y,0,t.x,t.y,rr);g.addColorStop(0,`rgba(${t.c},${al})`);g.addColorStop(1,`rgba(${t.c},0)`);
  cx.fillStyle=g;cx.beginPath();cx.arc(t.x,t.y,rr,0,7);cx.fill()}
 // Glyphen steigen auf und verlöschen
 for(let i=GL.length-1;i>=0;i--){const q=GL[i];if((q.life+=dt)>q.dur){GL.splice(i,1);continue}
  q.x+=q.vx*dt;q.y+=q.vy*dt;q.rot+=q.vr*dt;const u=q.life/q.dur;glyph(q.k,q.x,q.y,q.sz*(1+u*.15),q.rot,Math.sin(Math.PI*Math.min(1,u*1.4+.08))*.8)}
 // Glyphenkreise gehen auf: Ring, innerer Punktkreis, sechs Zeichen ringsum, die sich mitdrehen
 for(let i=RG.length-1;i>=0;i--){const r=RG[i];if((r.life+=dt)>r.dur){RG.splice(i,1);continue}
  const u=r.life/r.dur,e=1-Math.pow(1-u,3),R=12+40*e,al=(1-u)*.75;
  cx.save();cx.translate(r.x,r.y);cx.rotate(r.rot+u*.9);cx.strokeStyle=`rgba(${VIO},${al})`;cx.lineWidth=.9;
  cx.beginPath();cx.arc(0,0,R,0,7);cx.stroke();cx.strokeStyle=`rgba(${LIL},${al*.7})`;cx.setLineDash([1,3.2]);cx.beginPath();cx.arc(0,0,R*.62,0,7);cx.stroke();cx.setLineDash([]);
  cx.restore();
  for(let j=0;j<6;j++){const a=r.rot+u*.9+j*Math.PI/3,gx=r.x+Math.sin(a)*R*.81,gy=r.y-Math.cos(a)*R*.81;glyph(r.ks[j],gx,gy,8+9*e,a,Math.min(1,al*1.2))}}}
addEventListener('pointerdown',e=>{if(e.button)return;hand.tx=hand.x=e.clientX;hand.ty=hand.y=e.clientY;hand.last=performance.now()},{passive:true});
addEventListener('scroll',()=>root.style.setProperty('--sy',scrollY+'px'),{passive:true});


let lastVar='';

function f(now){if(!run)return;const dt=Math.min(.05,(now-t0)/1000);t0=now;const T=now/1000;
 // ohne Zeiger wandert die Hand
 const idle=now-hand.last>2600;
 if(idle){hand.tx=W*(.5+.3*Math.sin(T*.13))+W*.08*Math.sin(T*.31);hand.ty=H*(.34+.18*Math.sin(T*.17+1.3))}
 const ease=1-Math.exp(-dt*(idle?.8:5));hand.x+=(hand.tx-hand.x)*ease;hand.y+=(hand.ty-hand.y)*ease;
 hand.glow+=((idle?.55:1)-hand.glow)*(1-Math.exp(-dt*2));
 const v=`${hand.x.toFixed(0)}|${hand.y.toFixed(0)}`;
 if(v!==lastVar){lastVar=v;root.style.setProperty('--mx',hand.x.toFixed(0)+'px');root.style.setProperty('--my',hand.y.toFixed(0)+'px');root.style.setProperty('--lr',(220+120*hand.glow).toFixed(0)+'px');}
 cx.clearRect(0,0,W,H);cx.globalCompositeOperation='lighter';
 // Fäden: erst leise violett, dann im Licht der Hand golden
 // Staub: im Umkreis der Hand kreist er und wird heller
 for(const p of P){p.y-=p.v*dt;p.a+=dt*p.s;p.x+=Math.sin(p.a)*.25;
  const dx=p.x-hand.x,dy=p.y-hand.y,d=Math.hypot(dx,dy)||1;let near=0;
  if(d<180){near=(1-d/180)*hand.glow;p.x+=(-dy/d)*near*18*dt;p.y+=(dx/d)*near*18*dt}
  if(p.y<-10||p.x<-20||p.x>W+20)Object.assign(p,mote(false));
  const tw=.45+.55*Math.sin(T*1.3+p.ph),fade=Math.min(1,p.y/(H*.25));
  const al=Math.min(1,.55*tw*Math.max(0,fade)+near*.6),rr=p.r*(4+near*3);
  const g=cx.createRadialGradient(p.x,p.y,0,p.x,p.y,rr);g.addColorStop(0,`rgba(${p.c},${al})`);g.addColorStop(1,`rgba(${p.c},0)`);
  cx.fillStyle=g;cx.beginPath();cx.arc(p.x,p.y,rr,0,7);cx.fill()}
 trail(dt);
 cx.globalCompositeOperation='source-over';requestAnimationFrame(f)}
requestAnimationFrame(f);
})();
