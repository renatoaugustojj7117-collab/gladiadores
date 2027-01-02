const assert=require('node:assert/strict'),{chromium}=require('playwright-core'),bin=require('@sparticuz/chromium').default;
const origin='https://javali-tech-v35-online.onrender.com';
(async()=>{const browser=await chromium.launch({executablePath:await bin.executablePath(),headless:true,args:[...bin.args,'--use-angle=swiftshader','--enable-unsafe-swiftshader','--disable-background-timer-throttling','--disable-renderer-backgrounding'],...(process.env.HTTPS_PROXY?{proxy:{server:process.env.HTTPS_PROXY}}:{})});try{
const A=await browser.newContext({viewport:{width:1100,height:660},ignoreHTTPSErrors:true}),B=await browser.newContext({viewport:{width:844,height:390},hasTouch:true,isMobile:true,ignoreHTTPSErrors:true}),P=await A.newPage(),Q=await B.newPage();let block=false,err=[];
await Q.addInitScript(()=>{const Real=window.WebSocket;window.__qaSockets=[];window.__qaWS=class extends Real{constructor(...a){if(window.__qaBlockWS)throw Error('QA simulated transport unavailable');super(...a);window.__qaSockets.push(this)}};window.WebSocket=window.__qaWS;});
for(const [p,n] of [[P,'QA_LINK_PC'],[Q,'QA_LINK_MOBILE']]){p.on('pageerror',e=>err.push(e.message));for(const r of ['**/api/accounts','**/.netlify/functions/accounts'])await p.route(r,x=>x.fulfill({json:{user:{id:n,name:n,owner:false}}}));}
await Q.route('**/api/room/poll',async r=>{if(block)return r.abort();await new Promise(r=>setTimeout(r,125));return r.continue()});
await Promise.all([P,Q].map(p=>p.goto(origin+'/?v=qa-reconnect',{waitUntil:'domcontentloaded'})));
await Promise.all([P,Q].map(p=>p.waitForFunction(()=>document.getElementById('loadingScreen').hidden&&document.getElementById('accountGate').hidden,null,{timeout:45000})));
await P.locator('#lobbyNav button[data-page="rooms"]').click();await P.locator('#jtCreate').click();await P.locator('#jtCopy').waitFor();const code=await P.locator('#jtRoomCode').inputValue();await Q.locator('#lobbyNav button[data-page="rooms"]').click();await Q.locator('#jtCode').fill(code);await Q.locator('#jtJoin').click();
await Promise.all([P,Q].map(p=>p.waitForFunction(()=>state==='play'&&hasGame,null,{timeout:35000})));for(const p of [P,Q]){await p.evaluate(()=>{jtMaterialQuality='light';jtPerfSet(true)});await p.locator('#shopClose').click();}
await Q.waitForFunction(()=>document.getElementById('jtPing').textContent.includes('WS'),null,{timeout:12000});
await Q.bringToFront();block=true;await Q.evaluate(()=>{window.__qaBlockWS=true;for(const s of window.__qaSockets)s.close();});
const start=Date.now();try{await Q.waitForFunction(()=>document.getElementById('jtShotStatus')?.textContent.includes('CONEXÃO INSTÁVEL'),null,{timeout:10000})}catch(e){console.log('DEBUG',await Q.evaluate(()=>({state,hasGame,ping:$('jtPing')?.textContent,shot:$('jtShotStatus')?.textContent,elapsed,sockets:window.__qaSockets.map(s=>s.readyState)})),err);throw e;}
assert(await Q.evaluate(()=>hasGame&&state==='play'));const x=await Q.evaluate(()=>ammo[weapon]);await Q.evaluate(()=>shoot());assert.equal(await Q.evaluate(()=>ammo[weapon]),x);
console.log('PASS interrupted mobile connection detected',Date.now()-start,'ms, shot blocked, room preserved');
block=false;await Q.evaluate(()=>{window.__qaBlockWS=false});await Q.waitForFunction(()=>document.getElementById('jtPing')?.textContent.includes('WS')&&hasGame&&state==='play',null,{timeout:20000});assert((await Q.locator('#gameModeTag').textContent()).includes(code));assert(await P.evaluate(()=>hasGame&&state==='play'));console.log('PASS reconnected same X1 room, other player stayed');
await P.evaluate(()=>$('abandon').click());await Q.evaluate(()=>$('abandon').click());assert.deepEqual(err,[]);await A.close();await B.close();
}finally{await browser.close()}})().catch(e=>{console.error(e);process.exitCode=1});
