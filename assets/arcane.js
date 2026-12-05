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
// Ihr Licht legt die Wandinschrift frei, zieht die Fäden des Weave an sich und neigt das Siegel.
const root=document.documentElement,cv=document.querySelector('.motes');
if(!cv||still)return;
const cx=cv.getContext('2d');let W,H,D,P=[],R=[],S=[],t0=performance.now(),run=true;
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

// Ein kleines Wirken: Kreis mit Stern blüht auf, Funken stieben
const NS='http://www.w3.org/2000/svg';
function cast(x,y){const s=document.createElementNS(NS,'svg');s.setAttribute('viewBox','-60 -60 120 120');s.setAttribute('class','bloom');s.setAttribute('aria-hidden','true');
 s.style.setProperty('--x',x+'px');s.style.setProperty('--y',y+'px');
 s.innerHTML='<circle r="52" stroke-opacity=".7"/><circle r="44" stroke-opacity=".35" stroke-dasharray="1 4"/><polygon points="0,-44 44,0 0,44 -44,0" stroke-opacity=".6"/><polygon points="31,-31 31,31 -31,31 -31,-31" stroke-opacity=".4"/>';
 document.body.appendChild(s);setTimeout(()=>s.remove(),1200);
 for(let i=0;i<16;i++){const a=Math.random()*6.283,v=40+Math.random()*120;S.push({x,y,vx:Math.cos(a)*v,vy:Math.sin(a)*v,life:0,dur:.6+Math.random()*.7})}}

// Siegel neigt sich zur Hand
const seal=document.querySelector('.seal-wrap');

// Zeichen, die kurz aufglimmen: Sichel, Raute, Strich mit Punkt, Bogen
const SHAPES=[
 c=>{c.arc(0,0,6,.2*Math.PI,.8*Math.PI);},
 c=>{c.moveTo(0,-6);c.lineTo(4,0);c.lineTo(0,6);c.lineTo(-4,0);c.closePath()},
 c=>{c.moveTo(-6,3);c.quadraticCurveTo(0,-7,6,3);c.moveTo(0,6);c.arc(0,6,.8,0,7)},
 c=>{c.moveTo(-5,-5);c.lineTo(0,5);c.lineTo(5,-5);c.moveTo(-2,-1);c.lineTo(2,-1)}];
function rune(){return{x:W*(.15+Math.random()*.7),y:H*(.08+Math.random()*.6),k:Math.floor(Math.random()*SHAPES.length),life:0,dur:5+Math.random()*4,rot:(Math.random()-.5)*.6,sc:1+Math.random()*1.2}}
let nextRune=2,lastVar='';

// Das Weave wie in der Projektion: ein ruhiges Netz aus Maschen, auf der Seite festgemacht (scrollt mit, wackelt nicht).
// Hell laufende Leylinien verbinden Siegel, Überschriften und Ornamente; an jeder sitzt ein Knoten.
let mesh=null,ley=null,DOCH=0;
function rnd(i,j,k){const x=Math.sin(i*127.1+j*311.7+k*74.7)*43758.5453;return x-Math.floor(x)}
function buildMesh(){const docH=Math.max(document.documentElement.scrollHeight,H),s=W<700?58:76,hh=s*.866,cols=Math.ceil(W/s)+3,rows=Math.ceil(docH/hh)+3,P=[];
 for(let r=0;r<rows;r++){P.push([]);for(let c=0;c<cols;c++){const x=(c-1+(r%2)*.5)*s+(rnd(r,c,1)-.5)*s*.5,y=(r-1)*hh+(rnd(r,c,2)-.5)*hh*.5;P[r].push([x,y])}}
 // Dreiecke des Gitters, ihre Schwerpunkte sind die Ecken der Maschen
 const T=new Map(),key=(r,c,u)=>r*100000+c*2+u;
 const cen=(a,b,d)=>[(a[0]+b[0]+d[0])/3,(a[1]+b[1]+d[1])/3];
 for(let r=0;r<rows-1;r++)for(let c=0;c<cols-1;c++){const o=r%2;
  const A=P[r][c],B=P[r][c+1],C=P[r+1][c],E=P[r+1][c+1];
  if(o===0){T.set(key(r,c,0),cen(A,B,C));T.set(key(r,c,1),cen(B,C,E))}else{T.set(key(r,c,0),cen(A,C,E));T.set(key(r,c,1),cen(A,B,E))}}
 // Kanten zwischen benachbarten Dreiecken (teilen eine Seite)
 const sides=new Map(),E=[];
 const add=(p1,p2,t)=>{const k=p1<p2?p1+'|'+p2:p2+'|'+p1;if(sides.has(k)){const o=T.get(sides.get(k)),q=T.get(t);E.push([o[0],o[1],q[0],q[1]])}else sides.set(k,t)};
 const id=(r,c)=>r*1000+c;
 for(let r=0;r<rows-1;r++)for(let c=0;c<cols-1;c++){const o=r%2,a=id(r,c),b=id(r,c+1),cc=id(r+1,c),e=id(r+1,c+1);
  if(o===0){add(a,b,key(r,c,0));add(b,cc,key(r,c,0));add(a,cc,key(r,c,0));add(b,cc,key(r,c,1));add(cc,e,key(r,c,1));add(b,e,key(r,c,1))}
  else{add(a,cc,key(r,c,0));add(cc,e,key(r,c,0));add(a,e,key(r,c,0));add(a,b,key(r,c,1));add(b,e,key(r,c,1));add(a,e,key(r,c,1))}}
 // nach Höhe einsortieren, damit nur Sichtbares gezeichnet wird
 const band=200,B=[];for(const e of E){const k=Math.max(0,Math.floor(Math.min(e[1],e[3])/band));(B[k]||(B[k]=[])).push(e)}
 mesh={B,band};DOCH=docH;buildLey()}
// Seitenlage ohne Transformationen (Einblenden verschiebt die Abschnitte noch)
function pos(el){let x=0,y=0,e=el;while(e){x+=e.offsetLeft;y+=e.offsetTop;e=e.offsetParent}return{x,y,w:el.offsetWidth,h:el.offsetHeight}}
function buildLey(){const K=[],m=document.querySelector('main');if(!m)return;
 const left=pos(m).x+parseFloat(getComputedStyle(m).paddingLeft),gx=left>90?left-36:Math.max(7,left*.45),amp=left>90?9:2;
 // Anfang: das Rautenornament unter dem Kopf; von dort läuft die Linie die Zierlinie entlang an den linken Rand
 const o=document.querySelector('.orn i');
 if(o){const r=pos(o);K.push({x:r.x+r.w/2,y:r.y+r.h/2,orn:1});K.push({x:gx,y:r.y+r.h/2,turn:1})}
 for(const el of document.querySelectorAll('.split>header h2')){const r=pos(el);K.push({x:gx,y:r.y+r.h-1})}
 const f=document.querySelector('footer');if(f){const r=pos(f);K.push({x:gx,y:r.y,end:1})}
 // Linie durch die Knoten, dazwischen leicht geschwungen, ohne in den Text zu laufen
 const pts=[];for(let i=0;i<K.length;i++){pts.push([K[i].x,K[i].y]);const n=K[i+1];if(!n)break;
  if(n.turn){pts.push([n.x,n.y]);i++;if(!K[i+1])break;const n2=K[i+1];
   const steps=Math.max(2,Math.round((n2.y-n.y)/90));for(let j=1;j<steps;j++){const u=j/steps;pts.push([gx+Math.sin(u*Math.PI*2+i)*amp*Math.sin(u*Math.PI),n.y+(n2.y-n.y)*u])}continue}
  const steps=Math.max(2,Math.round((n.y-K[i].y)/90));for(let j=1;j<steps;j++){const u=j/steps;
   pts.push([K[i].x+(n.x-K[i].x)*u+Math.sin(u*Math.PI*2+i*1.7)*amp*Math.sin(u*Math.PI),K[i].y+(n.y-K[i].y)*u])}}
 const len=[0];for(let i=1;i<pts.length;i++)len.push(len[i-1]+Math.hypot(pts[i][0]-pts[i-1][0],pts[i][1]-pts[i-1][1]));
 ley={K,pts,len}}
function at(d){const {pts,len}=ley;let i=1;while(i<len.length&&len[i]<d)i++;if(i>=len.length)return pts[pts.length-1];
 const u=(d-len[i-1])/(len[i]-len[i-1]||1);return[pts[i-1][0]+(pts[i][0]-pts[i-1][0])*u,pts[i-1][1]+(pts[i][1]-pts[i-1][1])*u]}
buildMesh();
let rb=0;const rebuild=()=>{clearTimeout(rb);rb=setTimeout(buildMesh,120)};
addEventListener('resize',rebuild);addEventListener('load',rebuild);if(document.fonts)document.fonts.ready.then(rebuild);
if('ResizeObserver' in window)new ResizeObserver(rebuild).observe(document.body);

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
 const sy=scrollY;
 if(mesh){const p=new Path2D(),k0=Math.max(0,Math.floor((sy-80)/mesh.band)-1),k1=Math.floor((sy+H+80)/mesh.band);
  for(let k=k0;k<=k1;k++){const L=mesh.B[k];if(!L)continue;for(const e of L){p.moveTo(e[0],e[1]-sy);p.lineTo(e[2],e[3]-sy)}}
  cx.lineWidth=.7;cx.strokeStyle=`rgba(${BLUE},.07)`;cx.stroke(p);
  // im Licht der Hand treten die Maschen hervor
  const lg=cx.createRadialGradient(hand.x,hand.y,0,hand.x,hand.y,320);
  lg.addColorStop(0,`rgba(220,214,255,${.34*hand.glow})`);lg.addColorStop(.5,`rgba(${VIO},${.1*hand.glow})`);lg.addColorStop(1,`rgba(${VIO},0)`);
  cx.strokeStyle=lg;cx.lineWidth=.9;cx.stroke(p)}
 if(ley&&ley.pts.length>1){const lp=new Path2D(),Q=ley.pts;lp.moveTo(Q[0][0],Q[0][1]-sy);
  for(let i=1;i<Q.length-1;i++){const mx=(Q[i][0]+Q[i+1][0])/2,my=(Q[i][1]+Q[i+1][1])/2;lp.quadraticCurveTo(Q[i][0],Q[i][1]-sy,mx,my-sy)}
  lp.lineTo(Q[Q.length-1][0],Q[Q.length-1][1]-sy);
  const breath=.85+.15*Math.sin(T*.6);
  cx.lineCap='round';cx.lineJoin='round';
  cx.lineWidth=9;cx.strokeStyle=`rgba(${VIO},${.05*breath})`;cx.stroke(lp);
  cx.lineWidth=3;cx.strokeStyle=`rgba(${VIO},${.12*breath})`;cx.stroke(lp);
  cx.lineWidth=1.1;cx.strokeStyle=`rgba(226,222,255,${.4*breath})`;cx.stroke(lp);
  // Licht wandert langsam die Linie hinab
  const total=ley.len[ley.len.length-1];
  for(let q=0;q<3;q++){const d=((T*55+q*total/3)%total),[x,y]=at(d),yy=y-sy;if(yy<-40||yy>H+40)continue;
   const g=cx.createRadialGradient(x,yy,0,x,yy,26);g.addColorStop(0,'rgba(240,236,255,.55)');g.addColorStop(1,'rgba(176,166,255,0)');cx.fillStyle=g;cx.beginPath();cx.arc(x,yy,26,0,7);cx.fill()}
  // Knoten: Ring mit Punkt, wie die Orte in der Projektion
  for(const n of ley.K){if(n.turn||n.end)continue;const yy=n.y-sy;if(yy<-30||yy>H+30)continue;
   const g=cx.createRadialGradient(n.x,yy,0,n.x,yy,22);g.addColorStop(0,`rgba(${GOLD},${.35*breath})`);g.addColorStop(1,`rgba(${GOLD},0)`);
   cx.fillStyle=g;cx.beginPath();cx.arc(n.x,yy,22,0,7);cx.fill();
   if(!n.orn){cx.lineWidth=1;cx.strokeStyle=`rgba(${GOLD},.85)`;cx.beginPath();cx.arc(n.x,yy,6.5,0,7);cx.stroke();
    cx.fillStyle=`rgba(${GOLD},.95)`;cx.beginPath();cx.arc(n.x,yy,1.8,0,7);cx.fill()}}}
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
 nextRune-=dt;if(nextRune<=0&&R.length<3){R.push(rune());nextRune=3+Math.random()*4}
 R=R.filter(r=>(r.life+=dt)<r.dur);
 for(const r of R){const u=r.life/r.dur,al=Math.sin(u*Math.PI)*.22;
  cx.save();cx.translate(r.x,r.y-u*14);cx.rotate(r.rot);cx.scale(r.sc,r.sc);cx.strokeStyle=`rgba(${GOLD},${al})`;cx.lineWidth=1/r.sc;
  cx.shadowColor=`rgba(${GOLD},${al*2})`;cx.shadowBlur=8;cx.beginPath();SHAPES[r.k](cx);cx.stroke();cx.restore()}
 cx.globalCompositeOperation='source-over';requestAnimationFrame(f)}
requestAnimationFrame(f);
})();
