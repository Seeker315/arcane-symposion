// Kristallklang (On Sound and Silence: "glass and crystal ring long and pure").
// Standardmäßig an (Seeker 05.12.); Browser lassen Ton erst nach dem ersten Klick oder Tastendruck zu.
// Der Schalter unten rechts stellt ihn ab; die Wahl wird gemerkt.
// Jedes Element hat seinen eigenen Ton ("every ringing body has a proper note"),
// bestimmt aus seinem Namen, immer auf derselben Leiter D E Fis A H in reiner Stimmung.
(()=>{
const KEY='symposion-sound';
const ME=document.currentScript,NOTOG=ME&&ME.dataset.toggle==='hidden'; // Rheography-Werkzeuge: eigene Bedienelemente in den Ecken
const store={get(){try{return localStorage.getItem(KEY)}catch(e){return null}},set(v){try{localStorage.setItem(KEY,v)}catch(e){}}};
const AC=window.AudioContext||window.webkitAudioContext;if(!AC)return;
let on=store.get()!=='off',ac=null,master,dry,verb;
const LEVEL=.32;

// ---- Schalter
const css=document.createElement('style');
css.textContent=`.snd{position:fixed;right:max(16px,env(safe-area-inset-right));bottom:max(16px,env(safe-area-inset-bottom));z-index:20;width:44px;height:44px;display:grid;place-items:center;
 background:rgba(6,6,18,.72);border:1px solid var(--rule,rgba(226,210,170,.17));color:var(--soft,#b7b1c2);cursor:pointer;padding:0;transition:border-color .3s,color .3s,box-shadow .3s;-webkit-backdrop-filter:blur(4px);backdrop-filter:blur(4px)}
.snd:hover{border-color:rgba(var(--violet,172,146,255),.8);color:var(--lilac,#c9b8ff)}
.snd svg{width:24px;height:24px;overflow:visible}
.snd .w{opacity:0;transition:opacity .4s}
.snd[aria-pressed=true]{color:rgb(var(--gold,172,206,255));border-color:rgba(var(--gold,172,206,255),.5)}
.snd[aria-pressed=true] .d{fill:currentColor;fill-opacity:.35}
.snd[aria-pressed=true] .w{opacity:1}
.snd.ring .w{animation:snd-ring 1.6s ease-out}
@keyframes snd-ring{0%{opacity:.2;transform:scale(.7)}30%{opacity:1}100%{opacity:1;transform:scale(1)}}
.snd .w{transform-origin:12px 12px;transform-box:view-box}
@media(prefers-reduced-motion:reduce){.snd.ring .w{animation:none}}
@media print{.snd{display:none}}
.snd{transition:transform .35s cubic-bezier(.16,1,.3,1),opacity .35s,border-color .2s,color .2s}
.snd.away{transform:translateY(90px);opacity:0;pointer-events:none}`;
document.head.appendChild(css);
const btn=document.createElement('button');
btn.className='snd';btn.type='button';
btn.innerHTML='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.2" aria-hidden="true"><path class="d" d="M12 6.5 17.5 12 12 17.5 6.5 12Z"/><path class="w" d="M3.2 9a6.5 6.5 0 0 0 0 6M20.8 9a6.5 6.5 0 0 1 0 6" stroke-opacity=".7"/><path class="w" d="M.6 7a10 10 0 0 0 0 10M23.4 7a10 10 0 0 1 0 10" stroke-opacity=".35"/></svg>';
function label(){btn.setAttribute('aria-pressed',on);btn.setAttribute('aria-label',on?'Sound on. Turn off':'Sound off. Turn on');btn.title=on?'Sound on':'Sound off'}
label();if(!NOTOG)document.body.appendChild(btn);
// Auf schmalen Schirmen beim Runterscrollen ausweichen, damit er keinen Text verdeckt
{const mq=matchMedia('(max-width:720px)');let y=scrollY;addEventListener('scroll',()=>{const n=scrollY,end=n+innerHeight>=document.documentElement.scrollHeight-40;btn.classList.toggle('away',mq.matches&&n>y+2&&!end&&n>80);if(n<y-2||end||!mq.matches)btn.classList.remove('away');y=n},{passive:true})}

// ---- Klang
const BASE=293.66; // D4
const LADDER=[1,9/8,5/4,3/2,5/3,2,9/4,5/2,3,10/3];
function noteOf(el){const s=(el.getAttribute('aria-label')||el.textContent||el.getAttribute('href')||'').trim().toLowerCase();
 let h=0;for(const c of s)h=(h*31+c.charCodeAt(0))>>>0;return BASE*LADDER[h%LADDER.length]}
function hall(sec=3){const n=Math.floor(ac.sampleRate*sec),b=ac.createBuffer(2,n,ac.sampleRate),a=ac.sampleRate*.012;
 for(let c=0;c<2;c++){const d=b.getChannelData(c);for(let i=0;i<n;i++)d[i]=(Math.random()*2-1)*Math.pow(1-i/n,3.2)*(i<a?i/a:1)}return b}
function wake(){
 if(!ac){ac=new AC();master=ac.createGain();master.gain.value=LEVEL;
  const comp=ac.createDynamicsCompressor();comp.threshold.value=-18;comp.ratio.value=4;master.connect(comp).connect(ac.destination);
  dry=ac.createGain();dry.connect(master);
  verb=ac.createConvolver();verb.buffer=hall();const hp=ac.createBiquadFilter();hp.type='highpass';hp.frequency.value=220;
  const wet=ac.createGain();wet.gain.value=.55;verb.connect(hp).connect(wet).connect(master)}
 if(ac.state!=='running')ac.resume().catch(()=>{});
 return ac.state==='running'}
function tone(f,{t=ac.currentTime,a=.005,d=1.5,peak=.2,send=.6,pan=0,detune=0}={}){
 const o=ac.createOscillator(),g=ac.createGain();o.frequency.value=f;o.detune.value=detune;
 g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(peak,t+a);g.gain.setTargetAtTime(0,t+a,d/4);
 let n=g;if(ac.createStereoPanner){const p=ac.createStereoPanner();p.pan.value=pan;g.connect(p);n=p}
 o.connect(g);n.connect(dry);const s=ac.createGain();s.gain.value=send;n.connect(s).connect(verb);o.start(t);o.stop(t+a+d+.2)}
const S={
 hover:f=>{tone(f*2,{a:.06,d:.5,peak:.035,send:.8});tone(f*2,{a:.06,d:.5,peak:.03,detune:7,send:.8,pan:.3})},
 click:f=>{const t=ac.currentTime;[[1,.16,2.6],[2.756,.06,1.4],[5.404,.03,.7],[8.933,.012,.35]].forEach(([r,p,d],i)=>{
  tone(f*r,{t,peak:p,d,pan:i%2?.25:-.25});tone(f*r,{t,peak:p*.6,d,detune:4+i*2,pan:i%2?-.2:.2})})},
 tap:f=>{const t=ac.currentTime;[[1,.12,.45],[2.756,.04,.3],[5.404,.02,.18]].forEach(([r,p,d],i)=>tone(f*r,{t,peak:p,d,send:.25,pan:i%2?.2:-.2}))},
 arrive:f=>{const t=ac.currentTime;tone(f,{t,a:.08,peak:.06,d:2.2,send:.9});tone(f*1.5,{t:t+.1,a:.1,peak:.04,d:2.4,send:.9,pan:.3});tone(f*2,{t:t+.2,a:.12,peak:.03,d:2.6,send:.9,pan:-.3})},
 on:f=>{const t=ac.currentTime;tone(f,{t,peak:.1,d:1.6});tone(f*1.5,{t:t+.14,peak:.09,d:2});tone(f*2,{t:t+.28,peak:.06,d:2.4})},
 off:f=>{const t=ac.currentTime;tone(f*2,{t,peak:.07,d:.9});tone(f*1.5,{t:t+.12,peak:.06,d:.7});tone(f,{t:t+.24,peak:.05,d:.5,send:.2})}};
const play=(k,f)=>{if(on&&ac&&ac.state==='running'&&!document.hidden)S[k](f)};

btn.addEventListener('click',()=>{on=!on;store.set(on?'on':'off');label();wake();
 if(ac){const k=on?'on':'off';if(ac.state==='running')S[k](BASE);else ac.resume().then(()=>S[k](BASE)).catch(()=>{})}
 btn.classList.remove('ring');void btn.offsetWidth;if(on)btn.classList.add('ring')});

// ---- Was klingt
// Alles, was man klicken kann
const SEL='a[href],button,summary,[role=button],[role=tab],select,label[for],input[type=checkbox],input[type=radio],input[type=submit],input[type=button],[data-sound]';
const last=new WeakMap();let lastAny=0;
function hover(el){const now=performance.now();if(now-(last.get(el)||0)<150||now-lastAny<50)return;last.set(el,now);lastAny=now;const f=noteOf(el);
 if(ac&&ac.state==='running')play('hover',f);else if(!navigator.userActivation||navigator.userActivation.hasBeenActive){wake();ac.resume().then(()=>play('hover',f)).catch(()=>{})}}
document.addEventListener('pointerover',e=>{if(!on||e.pointerType==='touch')return;const el=e.target.closest(SEL);
 if(el&&!el.matches(':disabled,.snd')&&!(e.relatedTarget&&el.contains(e.relatedTarget)))hover(el)},{passive:true});
document.addEventListener('focusin',e=>{if(!on)return;const el=e.target.closest(SEL);if(el&&el.matches(':focus-visible'))hover(el)});
// Erste Geste weckt den Klang (Browser erlauben Ton erst danach)
const first=()=>{if(on)wake()};
addEventListener('pointerdown',first,{passive:true,capture:true});addEventListener('keydown',first,{capture:true});
// Führt ein Klick auf eine andere Seite, klingt hier nur ein kurzer Anschlag, der vor dem Seitenwechsel
// verklingt; der volle Nachklang kommt erst auf der neuen Seite, wenn sie wirklich da ist.
function leaves(e,el){if(el.tagName!=='A'||e.defaultPrevented||e.button||e.metaKey||e.ctrlKey||e.shiftKey||e.altKey)return false;
 if(el.target&&el.target!=='_self'||el.hasAttribute('download'))return false;
 const h=el.getAttribute('href');if(h===null||h[0]==='#')return false; // href="" lädt die Seite neu, gilt also als Wechsel
 return !(el.origin===location.origin&&el.pathname===location.pathname&&el.search===location.search&&el.hash)}
document.addEventListener('click',e=>{if(!on)return;const el=e.target.closest(SEL);if(!el||el.matches(':disabled')||e.target.closest('.snd'))return;
 const f=noteOf(el),go=leaves(e,el),k=go?'tap':'click';
 if(wake())play(k,f);else ac.resume().then(()=>play(k,f)).catch(()=>{});
 if(go&&el.origin===location.origin){try{sessionStorage.setItem(KEY+'-arrive',JSON.stringify({f,t:Date.now()}))}catch(_){}}});
// Ankommen: erst wenn die neue Seite gezeigt wird, nur kurz nach dem Klick, der hierher geführt hat
function arrive(){let a=null;try{a=JSON.parse(sessionStorage.getItem(KEY+'-arrive'));sessionStorage.removeItem(KEY+'-arrive')}catch(_){}
 if(!on||!a||!a.f||Date.now()-a.t>6000||matchMedia('(prefers-reduced-motion: reduce)').matches)return;
 wake();ac.resume().then(()=>play('arrive',a.f/2)).catch(()=>{})}
addEventListener('pageshow',e=>{if(ac){master.gain.cancelScheduledValues(ac.currentTime);master.gain.setValueAtTime(LEVEL,ac.currentTime)}arrive()});
// Beim Verlassen nicht abhacken, sondern in 80 ms ausblenden
addEventListener('pagehide',()=>{if(ac&&ac.state==='running')master.gain.setTargetAtTime(0,ac.currentTime,.025)});
document.addEventListener('visibilitychange',()=>{if(!ac)return;if(document.hidden)ac.suspend().catch(()=>{});else if(on)ac.resume().catch(()=>{})});
})();
