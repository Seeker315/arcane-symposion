// Arkaner Staub, aufglimmende Zeichen und Einblenden. Bei reduzierter Bewegung bleibt alles still.
(()=>{
const still=matchMedia('(prefers-reduced-motion: reduce)').matches;
document.documentElement.classList.add('js');

// Titel in Buchstaben zerlegen
const h=document.querySelector('.hero h1');
if(h&&!still){const txt=h.textContent;h.setAttribute('aria-label',txt);h.classList.add('glyphs');h.textContent='';
 [...txt].forEach((ch,i)=>{const s=document.createElement('span');s.setAttribute('aria-hidden','true');
  if(ch===' '){s.className='sp';s.innerHTML='&nbsp;'}else s.textContent=ch;
  s.style.animationDelay=(0.5+i*0.055)+'s';h.appendChild(s)})}

// Abschnitte beim Scrollen
const els=[...document.querySelectorAll('main section, .orn')].filter(el=>!el.classList.contains('hero'));
els.forEach(el=>{if(!el.classList.contains('orn'))el.setAttribute('data-reveal','')});
if('IntersectionObserver' in window&&!still){const io=new IntersectionObserver(es=>es.forEach(en=>{if(en.isIntersecting){en.target.classList.add('on');io.unobserve(en.target)}}),{rootMargin:'0px 0px -8% 0px'});els.forEach(el=>io.observe(el))}
else els.forEach(el=>el.classList.add('on'));

// Staub
const cv=document.querySelector('.motes');if(!cv||still)return;
const cx=cv.getContext('2d');let W,H,D,P=[],R=[],t0=performance.now(),run=true;
const GOLD='255,224,150',VIO='176,166,255';
function size(){D=Math.min(devicePixelRatio||1,2);W=innerWidth;H=innerHeight;cv.width=W*D;cv.height=H*D;cx.setTransform(D,0,0,D,0,0)}
function mote(fresh){const top=Math.random()<.55;return{x:top?W*(.5+(Math.random()-.5)*.7):Math.random()*W,y:fresh?Math.random()*H:H+10,
 r:.5+Math.random()*1.6,v:6+Math.random()*16,a:Math.random()*Math.PI*2,s:.3+Math.random()*.9,c:Math.random()<.7?GOLD:VIO,ph:Math.random()*6.3}}
size();const N=Math.round(Math.min(90,W*H/16000));for(let i=0;i<N;i++)P.push(mote(true));
addEventListener('resize',size);
document.addEventListener('visibilitychange',()=>{run=!document.hidden;if(run){t0=performance.now();requestAnimationFrame(f)}});
// Zeichen, die kurz aufglimmen: Sichel, Raute, Strich mit Punkt, Bogen
const SHAPES=[
 c=>{c.arc(0,0,6,.2*Math.PI,.8*Math.PI);},
 c=>{c.moveTo(0,-6);c.lineTo(4,0);c.lineTo(0,6);c.lineTo(-4,0);c.closePath()},
 c=>{c.moveTo(-6,3);c.quadraticCurveTo(0,-7,6,3);c.moveTo(0,6);c.arc(0,6,.8,0,7)},
 c=>{c.moveTo(-5,-5);c.lineTo(0,5);c.lineTo(5,-5);c.moveTo(-2,-1);c.lineTo(2,-1)}];
function rune(){return{x:W*(.15+Math.random()*.7),y:H*(.08+Math.random()*.6),k:Math.floor(Math.random()*SHAPES.length),life:0,dur:5+Math.random()*4,rot:(Math.random()-.5)*.6,sc:1+Math.random()*1.2}}
let nextRune=2;
function f(now){if(!run)return;const dt=Math.min(.05,(now-t0)/1000);t0=now;const T=now/1000;
 cx.clearRect(0,0,W,H);cx.globalCompositeOperation='lighter';
 for(const p of P){p.y-=p.v*dt;p.a+=dt*p.s;p.x+=Math.sin(p.a)*.25;
  if(p.y<-10)Object.assign(p,mote(false));
  const tw=.45+.55*Math.sin(T*1.3+p.ph),fade=Math.min(1,p.y/(H*.25));
  const al=.55*tw*Math.max(0,fade);
  const g=cx.createRadialGradient(p.x,p.y,0,p.x,p.y,p.r*4);g.addColorStop(0,`rgba(${p.c},${al})`);g.addColorStop(1,`rgba(${p.c},0)`);
  cx.fillStyle=g;cx.beginPath();cx.arc(p.x,p.y,p.r*4,0,7);cx.fill()}
 nextRune-=dt;if(nextRune<=0&&R.length<3){R.push(rune());nextRune=3+Math.random()*4}
 R=R.filter(r=>(r.life+=dt)<r.dur);
 for(const r of R){const u=r.life/r.dur,al=Math.sin(u*Math.PI)*.22;
  cx.save();cx.translate(r.x,r.y-u*14);cx.rotate(r.rot);cx.scale(r.sc,r.sc);cx.strokeStyle=`rgba(${GOLD},${al})`;cx.lineWidth=1/r.sc;
  cx.shadowColor=`rgba(${GOLD},${al*2})`;cx.shadowBlur=8;cx.beginPath();SHAPES[r.k](cx);cx.stroke();cx.restore()}
 cx.globalCompositeOperation='source-over';requestAnimationFrame(f)}
requestAnimationFrame(f);
})();
