// Rendert die Link-Vorschau (1200x630): node tools/og/render.js A|B (Startseite), R assets/og-rheography.jpg (Rheography)
const {chromium}=require('playwright');const path=require('path');
(async()=>{const v=process.argv[2]||'A',out=process.argv[3]||path.join(__dirname,'../../assets/og.jpg');
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1200,height:630}});
await p.goto('file://'+path.join(__dirname,'card.html'));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
await p.locator('#'+v).screenshot({path:out,type:out.endsWith('.png')?'png':'jpeg',quality:out.endsWith('.png')?undefined:88});await b.close()})();
