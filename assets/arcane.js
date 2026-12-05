// Arkaner Staub, aufglimmende Zeichen und Einblenden. Bei reduzierter Bewegung bleibt alles still.
(()=>{
const still=matchMedia('(prefers-reduced-motion: reduce)').matches;
document.documentElement.classList.add('js');

// Titel in Buchstaben zerlegen
const h=document.querySelector('.hero h1');
if(h&&!still){const txt=h.textContent;h.setAttribute('aria-label',txt);h.classList.add('glyphs');h.textContent='';
 [...txt].forEach((ch,i)=>{const s=document.createElement('span');s.setAttribute('aria-hidden','true');
  if(ch===' '){s.className='sp';s.innerHTML='&nbsp;'}else s.textContent=ch;
  s.style.animationDelay=(1.0+i*0.05)+'s';h.appendChild(s)})}

// Abschnitte beim Scrollen
const els=[...document.querySelectorAll('main section, .orn')].filter(el=>!el.classList.contains('hero'));
els.forEach(el=>{if(!el.classList.contains('orn'))el.setAttribute('data-reveal','')});
if('IntersectionObserver' in window&&!still){const io=new IntersectionObserver(es=>es.forEach(en=>{if(en.isIntersecting){en.target.classList.add('on');io.unobserve(en.target)}}),{rootMargin:'0px 0px -8% 0px'});els.forEach(el=>io.observe(el))}
else els.forEach(el=>el.classList.add('on'));

// Die Hand: folgt Zeiger oder Finger; ohne Zeiger wandert sie langsam selbst durch den Saal.
// Ihr Licht legt die Wandinschrift frei, lässt den Staub kreisen und neigt das Siegel.
const root=document.documentElement,cv=document.querySelector('.motes');
if(!cv||still)return;
const cx=cv.getContext('2d');let W,H,D,P=[],S=[],t0=performance.now(),run=true;
const GOLD='255,224,150',VIO='176,166,255',BLUE='150,170,236';
const hand={x:0,y:0,tx:0,ty:0,last:-1e9,glow:0};
function size(){D=Math.min(devicePixelRatio||1,2);W=innerWidth;H=innerHeight;cv.width=W*D;cv.height=H*D;cx.setTransform(D,0,0,D,0,0)}
function mote(fresh){const top=Math.random()<.55;return{x:top?W*(.5+(Math.random()-.5)*.7):Math.random()*W,y:fresh?Math.random()*H:H+10,
 r:.5+Math.random()*1.6,v:6+Math.random()*16,a:Math.random()*Math.PI*2,s:.3+Math.random()*.9,c:Math.random()<.7?GOLD:VIO,ph:Math.random()*6.3}}
size();hand.x=hand.tx=W*.62;hand.y=hand.ty=H*.3;
const N=Math.round(Math.min(90,W*H/16000));for(let i=0;i<N;i++)P.push(mote(true));
addEventListener('resize',size);
document.addEventListener('visibilitychange',()=>{run=!document.hidden;if(run){t0=performance.now();requestAnimationFrame(f)}});
addEventListener('pointermove',e=>{hand.tx=e.clientX;hand.ty=e.clientY;hand.last=performance.now()},{passive:true});
addEventListener('pointerdown',e=>{if(e.button)return;hand.tx=hand.x=e.clientX;hand.ty=hand.y=e.clientY;hand.last=performance.now();cast(e.clientX,e.clientY)},{passive:true});
addEventListener('scroll',()=>root.style.setProperty('--sy',scrollY+'px'),{passive:true});

// Ein kleines Wirken: der Funke der Hausschrift (freie Kraft) blüht auf, Funken stieben
const FUNKE=new URL('score/funke.png',document.currentScript?document.currentScript.src:location.href).href;
function cast(x,y){const s=document.createElement('img');s.src=FUNKE;s.alt='';s.className='bloom';s.setAttribute('aria-hidden','true');
 s.style.setProperty('--x',x+'px');s.style.setProperty('--y',y+'px');
 document.body.appendChild(s);setTimeout(()=>s.remove(),1200);
 for(let i=0;i<12;i++){const a=Math.random()*6.283,v=40+Math.random()*110;S.push({x,y,vx:Math.cos(a)*v,vy:Math.sin(a)*v,life:0,dur:.6+Math.random()*.7})}}

// Siegel neigt sich zur Hand
const seal=document.querySelector('.seal-wrap');

let lastVar='';

function f(now){if(!run)return;const dt=Math.min(.05,(now-t0)/1000);t0=now;const T=now/1000;
 // ohne Zeiger wandert die Hand
 const idle=now-hand.last>2600;
 if(idle){hand.tx=W*(.5+.3*Math.sin(T*.13))+W*.08*Math.sin(T*.31);hand.ty=H*(.34+.18*Math.sin(T*.17+1.3))}
 const ease=1-Math.exp(-dt*(idle?.8:5));hand.x+=(hand.tx-hand.x)*ease;hand.y+=(hand.ty-hand.y)*ease;
 hand.glow+=((idle?.55:1)-hand.glow)*(1-Math.exp(-dt*2));
 const v=`${hand.x.toFixed(0)}|${hand.y.toFixed(0)}`;
 if(v!==lastVar){lastVar=v;root.style.setProperty('--mx',hand.x.toFixed(0)+'px');root.style.setProperty('--my',hand.y.toFixed(0)+'px');root.style.setProperty('--lr',(220+120*hand.glow).toFixed(0)+'px');
  if(seal){const r=seal.getBoundingClientRect(),sx=(hand.x-(r.left+r.width/2))/W,syy=(hand.y-(r.top+r.height/2))/H;
   if(r.bottom>0){seal.style.setProperty('--ry',(sx*16).toFixed(2)+'deg');seal.style.setProperty('--rx',(-syy*16).toFixed(2)+'deg')}}}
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
 // Funken eines Wirkens
 S=S.filter(s=>(s.life+=dt)<s.dur);
 for(const s of S){s.vx*=1-dt*3;s.vy*=1-dt*3;s.vy-=dt*20;s.x+=s.vx*dt;s.y+=s.vy*dt;const al=(1-s.life/s.dur)*.9;
  const g=cx.createRadialGradient(s.x,s.y,0,s.x,s.y,5);g.addColorStop(0,`rgba(${GOLD},${al})`);g.addColorStop(1,`rgba(${GOLD},0)`);cx.fillStyle=g;cx.beginPath();cx.arc(s.x,s.y,5,0,7);cx.fill()}
 cx.globalCompositeOperation='source-over';requestAnimationFrame(f)}
requestAnimationFrame(f);
})();
