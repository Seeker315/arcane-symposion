// Lumen: ein Licht folgt dem Zeiger und enthüllt eine in den Saal gravierte Figur.
// Dazu der Leyfaden am Rand, der sich mit dem Lesen zeichnet, und ein Funkenstoß beim Klick.
// Bei reduzierter Bewegung bleibt das Licht stehen und der Faden ist ganz gezeichnet.
(()=>{
const still=matchMedia('(prefers-reduced-motion: reduce)').matches;
const NS='http://www.w3.org/2000/svg';
const el=(n,a,p)=>{const x=document.createElementNS(NS,n);for(const k in a)x.setAttribute(k,a[k]);if(p)p.appendChild(x);return x};

/* ---------- Gravur ---------- */
const eng=document.createElement('div');eng.className='engraving';eng.setAttribute('aria-hidden','true');
const svg=el('svg',{viewBox:'-500 -500 1000 1000',preserveAspectRatio:'xMidYMid slice'},eng);
const g=el('g',{fill:'none',stroke:'#ffe096','stroke-linecap':'round'},svg);
[[470,.9],[440,.5],[330,.7],[210,.7],[120,.6],[44,.9]].forEach(([r,w])=>el('circle',{r,'stroke-width':w},g));
el('circle',{r:455,'stroke-width':.6,'stroke-dasharray':'1.5 7'},g);
const pt=(r,a)=>[r*Math.sin(a),-r*Math.cos(a)];
const star=(n,k,r,w)=>{let d='';for(let i=0;i<n;i++){const[x,y]=pt(r,(i*k%n)*2*Math.PI/n);d+=(i?'L':'M')+x.toFixed(1)+' '+y.toFixed(1)}el('path',{d:d+'Z','stroke-width':w},g)};
star(12,5,330,.8);star(12,1,210,.6);star(7,3,120,.8);
for(let i=0;i<72;i++){const a=i*Math.PI/36,l=i%6?7:16,[x1,y1]=pt(440,a),[x2,y2]=pt(440-l,a);el('line',{x1,y1,x2,y2,'stroke-width':.7},g)}
// zwölf Zeichen auf dem äußeren Ring
const S=[
 'M-7 -3A8 8 0 1 0 6 6A6 6 0 1 1 -7 -3Z',
 'M0-9L6 0L0 9L-6 0Z',
 'M-8 4Q0 -10 8 4M0 8v.1',
 'M-6-6L0 6L6-6M-3 0H3',
 'M-8 0H8M0-8V8M-5-5L5 5M5-5L-5 5',
 'M0-9V9M-6-3Q0 3 6-3M-6 4Q0 10 6 4'];
for(let i=0;i<12;i++){const[x,y]=pt(392,i*Math.PI/6);const q=el('g',{transform:`translate(${x} ${y}) rotate(${i*30}) scale(1.5)`,'stroke-width':.6},g);el('path',{d:S[i%S.length]},q)}
document.body.prepend(eng);

const fine=matchMedia('(pointer: fine)').matches;
let tx=innerWidth*.5,ty=innerHeight*.32,x=tx,y=ty,seen=false,T0=performance.now();
addEventListener('pointermove',e=>{if(e.pointerType==='touch')return;tx=e.clientX;ty=e.clientY;seen=true},{passive:true});
const root=document.documentElement;
function set(){root.style.setProperty('--px',x.toFixed(1)+'px');root.style.setProperty('--py',y.toFixed(1)+'px')}
set();
if(!still){
 let run=true;
 document.addEventListener('visibilitychange',()=>{run=!document.hidden;if(run)requestAnimationFrame(tick)});
 function tick(now){if(!run)return;
  if(!seen){const t=(now-T0)/1000;tx=innerWidth*(.5+.28*Math.sin(t*.21));ty=innerHeight*(.34+.2*Math.sin(t*.33+1))}
  x+=(tx-x)*.07;y+=(ty-y)*.07;set();
  // Siegel neigt sich dem Licht zu
  const sw=document.querySelector('.seal-wrap');
  if(sw){const r=sw.getBoundingClientRect(),dx=(x-(r.left+r.width/2))/innerWidth,dy=(y-(r.top+r.height/2))/innerHeight;
   sw.style.transform=`perspective(900px) rotateY(${(dx*14).toFixed(2)}deg) rotateX(${(-dy*14).toFixed(2)}deg)`}
  requestAnimationFrame(tick)}
 requestAnimationFrame(tick);
}

/* ---------- Leyfaden ---------- */
const main=document.querySelector('main');
if(main){
 const th=document.createElement('div');th.className='thread';th.setAttribute('aria-hidden','true');
 const ts=el('svg',{width:'20'},th);
 const base=el('line',{class:'t0',x1:10,x2:10,y1:0},ts),lit=el('line',{class:'t1',x1:10,x2:10,y1:0},ts);
 main.prepend(th);
 let nodes=[];
 function layout(){
  const mt=main.getBoundingClientRect().top+scrollY,H=main.offsetHeight;
  ts.setAttribute('height',H);base.setAttribute('y2',H);
  nodes.forEach(n=>n.remove());nodes=[];
  main.querySelectorAll(':scope>section:not(.hero) h2, :scope>section.account h1').forEach(h=>{
   const y=h.getBoundingClientRect().top+scrollY-mt+h.offsetHeight/2;
   const d=el('rect',{class:'node',x:6,y:y-4,width:8,height:8,transform:`rotate(45 10 ${y})`},ts);d._y=y;nodes.push(d)});
  paint()}
 function paint(){
  const mt=main.getBoundingClientRect().top+scrollY;
  const y=still?main.offsetHeight:Math.max(0,Math.min(main.offsetHeight,scrollY+innerHeight*.62-mt));
  lit.setAttribute('y2',y);nodes.forEach(n=>n.classList.toggle('on',n._y<=y))}
 addEventListener('scroll',paint,{passive:true});
 addEventListener('resize',layout);
 addEventListener('load',layout);
 if(document.fonts&&document.fonts.ready)document.fonts.ready.then(layout);
 layout();
}

/* ---------- Licht auf Verzeichniseinträgen ---------- */
document.addEventListener('pointermove',e=>{
 const t=e.target.closest&&e.target.closest('.entry,.inst,.work');if(!t)return;
 const r=t.getBoundingClientRect();t.style.setProperty('--mx',(e.clientX-r.left)+'px');t.style.setProperty('--my',(e.clientY-r.top)+'px')},{passive:true});

/* ---------- Funkenstoß beim Klick ---------- */
if(!still&&fine){
 const cv=document.createElement('canvas');cv.className='sparks';cv.setAttribute('aria-hidden','true');document.body.appendChild(cv);
 const c=cv.getContext('2d');let S=[],on=false,last=0;
 function fit(){const d=Math.min(devicePixelRatio||1,2);cv.width=innerWidth*d;cv.height=innerHeight*d;c.setTransform(d,0,0,d,0,0)}
 fit();addEventListener('resize',fit);
 addEventListener('pointerdown',e=>{
  for(let i=0;i<26;i++){const a=Math.random()*Math.PI*2,v=40+Math.random()*190;
   S.push({x:e.clientX,y:e.clientY,vx:Math.cos(a)*v,vy:Math.sin(a)*v-30,l:0,d:.7+Math.random()*.8,r:.6+Math.random()*1.4,v:Math.random()<.3})}
  if(!on){on=true;last=performance.now();requestAnimationFrame(step)}});
 function step(now){const dt=Math.min(.05,(now-last)/1000);last=now;c.clearRect(0,0,innerWidth,innerHeight);c.globalCompositeOperation='lighter';
  S=S.filter(s=>(s.l+=dt)<s.d);
  for(const s of S){s.vx*=.95;s.vy=s.vy*.95+60*dt;s.x+=s.vx*dt;s.y+=s.vy*dt;const u=1-s.l/s.d;
   const gr=c.createRadialGradient(s.x,s.y,0,s.x,s.y,s.r*5);const col=s.v?'176,166,255':'255,224,150';
   gr.addColorStop(0,`rgba(${col},${.9*u})`);gr.addColorStop(1,`rgba(${col},0)`);c.fillStyle=gr;c.beginPath();c.arc(s.x,s.y,s.r*5,0,7);c.fill()}
  if(S.length)requestAnimationFrame(step);else{on=false;c.clearRect(0,0,innerWidth,innerHeight)}}
}
})();
