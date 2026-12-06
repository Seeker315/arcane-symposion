// Link-Vorschau je Bericht (1200x630): node tools/og/accounts.js <json>  (von tools/og_accounts.py aufgerufen)
const {chromium}=require('playwright');const path=require('path');const fs=require('fs');
(async()=>{const items=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));
const css=fs.readFileSync(path.join(__dirname,'card.html'),'utf8').match(/<style>([\s\S]*?)<\/style>/)[1];
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1200,height:630}});
for(const it of items){
 const html=`<!DOCTYPE html><html><head><meta charset="utf-8"><style>${css}
 .k .txt{max-width:640px} .k h1{font-size:52px;white-space:nowrap} .k .t2{font:600 34px/1.15 Cinzel,serif;letter-spacing:.03em;color:#dfe4f7;margin-top:14px}
 .k .q{font:italic 500 27px/1.3 CG,serif;color:#c9b8ff;margin-top:26px;max-width:28ch}
 .k::after{background:linear-gradient(90deg,rgba(3,3,7,.93) 0%,rgba(3,3,7,.8) 42%,rgba(3,3,7,.1) 100%)}
 </style></head><body><div class="c b k" id="K"><img src="file://${it.img}" style="object-position:${it.pos||'60% 50%'}">
 <div class="txt"><div class="sub" style="margin:0 0 20px">Proceedings · ${it.date}</div><h1>${it.h1}</h1><div class="t2">${it.t2}</div><p class="q">${it.q}</p></div>
 <div class="url">arcane-symposion.org</div></div></body></html>`;
 const tmp=path.join(__dirname,'_tmp.html');fs.writeFileSync(tmp,html);
 await p.goto('file://'+tmp);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
 await p.locator('#K').screenshot({path:it.out,type:'jpeg',quality:88});fs.unlinkSync(tmp);}
await b.close()})();
