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

// Das Weave wie in der Projektion: ein Tuch aus Weisen und Fäden. Oben auf der Seite liegt es
// zusammengefaltet im Zauberkreis; beim Hinabscrollen entfaltet es sich Falte um Falte, bis es ausgebreitet
// hinter der ganzen Seite liegt. Die Falten sind echte Spiegelungen: jeder Faden behält seine Länge.
let seedV=20261205;const rr=()=>{seedV=(seedV*1664525+1013904223)>>>0;return seedV/4294967296};
const COLS=W<700?20:28,ROWS=W<700?16:20,NN=COLS*ROWS;
const flat=new Float32Array(NN*3),EDG=[],LEY=[];
for(let j=0;j<ROWS;j++)for(let i=0;i<COLS;i++){const k=(j*COLS+i)*3;
 flat[k]=i-(COLS-1)/2+(rr()-.5)*.35;flat[k+1]=(j-(ROWS-1)/2)*.92+(rr()-.5)*.35;flat[k+2]=0}
for(let j=0;j<ROWS;j++)for(let i=0;i<COLS;i++){const a=j*COLS+i;
 if(i<COLS-1)EDG.push(a,a+1);if(j<ROWS-1)EDG.push(a,a+COLS);
 if(i<COLS-1&&j<ROWS-1){if((i+j)%2)EDG.push(a,a+COLS+1);else EDG.push(a+1,a+COLS)}}
// zwei Leylinien durchs Tuch, wie im ausgebreiteten Bild der Projektion: quer und schräg
const mid=Math.floor(ROWS/2),LEYSET=new Set();
for(let i=2;i<COLS-3;i++)LEYSET.add(Math.min(mid*COLS+i,mid*COLS+i+1)+'|'+Math.max(mid*COLS+i,mid*COLS+i+1));
for(let t=0;t<Math.min(COLS,ROWS)-4;t++){const a=(2+t)*COLS+(4+t),b2=a+COLS+1;if(4+t+1<COLS&&2+t+1<ROWS){const lo=Math.min(a,b2),hi=Math.max(a,b2);LEYSET.add(lo+'|'+hi)}}
const E1=[],E2=[];for(let q=0;q<EDG.length;q+=2){const a=EDG[q],b2=EDG[q+1],k=Math.min(a,b2)+'|'+Math.max(a,b2);(LEYSET.has(k)?E2:E1).push(a,b2)}
// Knoten: wo das Wirken sich sammelt
const KNOT=new Set([mid*COLS+Math.floor(COLS/2),mid*COLS+3,(mid-4)*COLS+Math.floor(COLS*.7),(mid+5)*COLS+Math.floor(COLS*.3)]);
// Knüllen wie in der Projektion: die Fäden halten ihre Länge, alles zieht zur Mitte, Weisen halten Abstand.
// Jeder Schritt wird gemerkt; beim Scrollen läuft das Knüllen rückwärts, das Tuch entfaltet sich.
const ITER=110,SNAP=[],pos=new Float32Array(flat),vel=new Float32Array(NN*3);
for(let k=0;k<NN;k++)pos[k*3+2]=(rr()-.5)*.6;
const REST=[];for(let q=0;q<EDG.length;q+=2){const a=EDG[q]*3,b2=EDG[q+1]*3;REST.push(Math.hypot(flat[a]-flat[b2],flat[a+1]-flat[b2+1]))}
SNAP.push(new Float32Array(pos));
const DMIN=.62,cell=new Map();
for(let it=1;it<ITER;it++){const g=.0035+.012*it/ITER;
 for(let k=0;k<NN;k++){const i3=k*3;for(let d=0;d<3;d++){vel[i3+d]=vel[i3+d]*.86-pos[i3+d]*g+(d===2?(rr()-.5)*.02:0);pos[i3+d]+=vel[i3+d]}}
 for(let pass=0;pass<3;pass++)for(let q=0;q<EDG.length;q+=2){const a=EDG[q]*3,b2=EDG[q+1]*3,dx=pos[b2]-pos[a],dy=pos[b2+1]-pos[a+1],dz=pos[b2+2]-pos[a+2],L=Math.hypot(dx,dy,dz)||1e-6,c=(L-REST[q/2])/L*.5;
  pos[a]+=dx*c;pos[a+1]+=dy*c;pos[a+2]+=dz*c;pos[b2]-=dx*c;pos[b2+1]-=dy*c;pos[b2+2]-=dz*c}
 cell.clear();for(let k=0;k<NN;k++){const key=Math.floor(pos[k*3]/DMIN)+','+Math.floor(pos[k*3+1]/DMIN)+','+Math.floor(pos[k*3+2]/DMIN);(cell.get(key)||cell.set(key,[]).get(key)).push(k)}
 for(let k=0;k<NN;k++){const x=pos[k*3],y=pos[k*3+1],z=pos[k*3+2],cx0=Math.floor(x/DMIN),cy0=Math.floor(y/DMIN),cz0=Math.floor(z/DMIN);
  for(let a=-1;a<=1;a++)for(let b2=-1;b2<=1;b2++)for(let c2=-1;c2<=1;c2++){const L=cell.get((cx0+a)+','+(cy0+b2)+','+(cz0+c2));if(!L)continue;
   for(const m of L){if(m<=k)continue;const dx=pos[m*3]-x,dy=pos[m*3+1]-y,dz=pos[m*3+2]-z,d=Math.hypot(dx,dy,dz);
    if(d<DMIN&&d>1e-6){const c=(DMIN-d)/d*.5;pos[k*3]-=dx*c;pos[k*3+1]-=dy*c;pos[k*3+2]-=dz*c;pos[m*3]+=dx*c;pos[m*3+1]+=dy*c;pos[m*3+2]+=dz*c}}}}
 SNAP.push(new Float32Array(pos))}
const FOLDS=ITER-1;
const CUR=new Float32Array(NN*3),SX=new Float32Array(NN),SY=new Float32Array(NN),SZ=new Float32Array(NN);
function cloth(fl,T){const j=Math.min(FOLDS-1,Math.floor(fl)),t=Math.min(1,fl-j),A=SNAP[j],B=SNAP[j+1];
 for(let i=0;i<NN*3;i++)CUR[i]=A[i]+(B[i]-A[i])*t;
 // das ausgebreitete Tuch zittert leise (Kapitel V), das geknüllte atmet
 const sp=1-fl/FOLDS;for(let k=0;k<NN;k++){CUR[k*3+2]+=Math.sin(CUR[k*3]*.45+T*.7)*Math.cos(CUR[k*3+1]*.4-T*.5)*.3*sp}}
let scaleS=0,cxS=0,cyS=0;const hasSeal=!!document.querySelector('.seal-wrap');
// Leuchtpunkt als Stempel, damit hunderte Punkte billig bleiben
const dot=document.createElement('canvas');dot.width=dot.height=32;{const d=dot.getContext('2d'),g=d.createRadialGradient(16,16,0,16,16,16);
 g.addColorStop(0,'rgba(235,238,255,1)');g.addColorStop(.18,'rgba(190,198,255,.8)');g.addColorStop(.5,'rgba(150,160,255,.18)');g.addColorStop(1,'rgba(150,160,255,0)');d.fillStyle=g;d.fillRect(0,0,32,32)}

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
 // Wie weit das Tuch entfaltet ist, folgt dem Scrollen
 const docH=document.documentElement.scrollHeight,prog=Math.min(1,Math.max(0,scrollY/Math.max(1,docH-H)));
 const s0=hasSeal?0:.55,u=s0+(1-s0)*prog,ue=u*u*(3-2*u),fl=FOLDS*Math.pow(1-ue,.6);
 cloth(fl,T);
 let ax=0,ay=0;for(let k=0;k<NN;k++){ax+=CUR[k*3];ay+=CUR[k*3+1]}ax/=NN;ay/=NN;
 const DST=new Float32Array(NN);for(let k=0;k<NN;k++)DST[k]=Math.hypot(CUR[k*3]-ax,CUR[k*3+1]-ay,CUR[k*3+2]);DST.sort();const ext=DST[Math.floor(NN*.92)];
 // Mitte: oben im Siegelkreis, später in der Mitte des Fensters
 let tx=W/2,ty=H*.5,small=Math.min(W,H)*(W<700?.34:.17);
 const anchor=document.querySelector(hasSeal?'.seal-wrap':'main h1');
 if(anchor){const r=anchor.getBoundingClientRect(),m=Math.min(1,u*2.2);tx=r.left+r.width/2;const ay0=hasSeal?r.top+r.height/2:r.bottom+40;ty=ay0+(H*.5-ay0)*m*m*(3-2*m);
  if(hasSeal)small=r.width*.46}
 const big=Math.max(W,H)*.62,want=(small+(big-small)*ue)/Math.max(ext,.001);
 const ke=1-Math.exp(-dt*4);scaleS=scaleS?scaleS+(want-scaleS)*ke:want;cxS=cxS?cxS+(tx-cxS)*ke*1.6:tx;cyS=cyS?cyS+(ty-cyS)*ke*1.6:ty;
 const yaw=T*.045+(hand.x/W-.5)*.35,pitch=.35+ue*.75+(hand.y/H-.5)*.15,cyw=Math.cos(yaw),syw=Math.sin(yaw),cp=Math.cos(pitch),spp=Math.sin(pitch),FOC=1100;
 for(let k=0;k<NN;k++){let x=(CUR[k*3]-ax)*scaleS,y=(CUR[k*3+1]-ay)*scaleS,z=CUR[k*3+2]*scaleS;
  const x1=x*cyw-y*syw,y1=x*syw+y*cyw,y2=y1*cp-z*spp,z2=y1*spp+z*cp,pf=FOC/(FOC+z2);
  SX[k]=cxS+x1*pf;SY[k]=cyS+y2*pf;SZ[k]=z2}
 // Fäden: gefaltet heller (es ist klein), ausgebreitet leiser (es liegt hinter dem Text)
 const dimm=1-.5*Math.sin(Math.PI*Math.min(1,ue*1.3))**2-.25*ue,lum=(.4-.25*ue)*(W<700&&ue>.05?.6:1),p1=new Path2D(),p2=new Path2D();
 for(let q=0;q<E1.length;q+=2){const a=E1[q],b2=E1[q+1];p1.moveTo(SX[a],SY[a]);p1.lineTo(SX[b2],SY[b2])}
 for(let q=0;q<E2.length;q+=2){const a=E2[q],b2=E2[q+1];p2.moveTo(SX[a],SY[a]);p2.lineTo(SX[b2],SY[b2])}
 cx.lineCap='round';cx.lineWidth=.7;cx.strokeStyle=`rgba(150,165,255,${lum*.55*dimm})`;cx.stroke(p1);
 const lg=cx.createRadialGradient(hand.x,hand.y,0,hand.x,hand.y,300);
 lg.addColorStop(0,`rgba(215,220,255,${.32*hand.glow*dimm*(W<700?.6:1)})`);lg.addColorStop(1,'rgba(160,170,255,0)');cx.strokeStyle=lg;cx.lineWidth=.9;cx.stroke(p1);
 const br=.85+.15*Math.sin(T*.6);
 const lf=dimm*(W<700&&ue>.05?.55:1);cx.lineWidth=5;cx.strokeStyle=`rgba(170,160,255,${.08*br*lf})`;cx.stroke(p2);
 cx.lineWidth=1.3;cx.strokeStyle=`rgba(232,230,255,${(.3+.2*(1-ue))*br*lf})`;cx.stroke(p2);
 // Weisen als Lichtpunkte; die Hand lässt sie aufleuchten
 const ds=(W<700?7:9)*(1-.45*ue),_d=1-.55*Math.sin(Math.PI*Math.min(1,ue*1.3))**2-.25*ue;
 for(let k=0;k<NN;k++){const x=SX[k],y=SY[k];if(x<-20||x>W+20||y<-20||y>H+20)continue;
  const dd=Math.hypot(x-hand.x,y-hand.y),lit=dd<220?(1-dd/220)*hand.glow:0,kn=KNOT.has(k);
  const sz=ds*(kn?2.6:1)*(1+lit*.8),al=Math.min(1,dimm*(lum+.15)*(1+lit*1.6)*(kn?1.2:1)*(FOC/(FOC+SZ[k])));
  cx.globalAlpha=al;cx.drawImage(dot,x-sz,y-sz,sz*2,sz*2)}
 cx.globalAlpha=1;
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
