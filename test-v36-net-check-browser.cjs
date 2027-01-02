'use strict';
const {chromium}=require('playwright-core'),bin=require('@sparticuz/chromium').default,assert=require('node:assert/strict');
const origin=process.env.JT_TEST_ORIGIN||'http://127.0.0.1:18974',sleep=ms=>new Promise(r=>setTimeout(r,ms)),production=!!process.env.JT_TEST_ORIGIN;
(async()=>{const b=await chromium.launch({executablePath:await bin.executablePath(),headless:true,args:[...bin.args,'--use-angle=swiftshader','--enable-unsafe-swiftshader','--disable-background-timer-throttling','--disable-renderer-backgrounding'],...(production&&process.env.HTTPS_PROXY?{proxy:{server:process.env.HTTPS_PROXY}}:{})});try{
 const A=await b.newContext({viewport:{width:1280,height:720},ignoreHTTPSErrors:production}),B=await b.newContext({viewport:{width:844,height:390},hasTouch:true,isMobile:true,ignoreHTTPSErrors:production}),P=await A.newPage(),Q=await B.newPage(),err=[];let delay=125,block=false,jitter=false,httpCount=0;
 for(const [p,name] of [[P,'QA_REDE_PC'],[Q,'QA_REDE_TOUCH']]){
  p.on('pageerror',e=>err.push(e.message));await p.addInitScript(()=>{const Real=window.WebSocket;window.__wsPolls=0;window.__qaSockets=[];window.__qaBlockWS=false;window.__qaWS=class extends Real{constructor(...a){if(window.__qaBlockWS)throw Error('QA controlled network');super(...a);window.__qaSockets.push(this)}send(data){try{if(JSON.parse(data)?.body?.poseSeq)window.__wsPolls++}catch{}return super.send(data)}};window.WebSocket=window.__qaWS;});
  for(const u of ['**/api/accounts','**/.netlify/functions/accounts'])await p.route(u,r=>r.fulfill({json:{user:{id:name,name,owner:false}}}));
 }
 await Q.addInitScript(()=>{window.addEventListener('DOMContentLoaded',()=>{window.__qaBlockWS=true},{once:true})});
 await Q.route('**/api/room/poll',async r=>{httpCount++;if(block)return r.abort();await sleep(jitter?(httpCount%2?20:180):delay);return r.continue()});
 await Promise.all([P,Q].map(p=>p.goto(origin+'/?v=qa-net',{waitUntil:'domcontentloaded'})));
 await Promise.all([P,Q].map(p=>p.waitForFunction(()=>document.getElementById('loadingScreen').hidden&&document.getElementById('accountGate').hidden,null,{timeout:45000})));
 for(const p of [P,Q]){await p.evaluate(()=>{jtMaterialQuality='light';jtPerfSet(true)});await p.locator('#lobbyNav button[data-page="rooms"]').click();await p.locator('#jtCreate').click();await p.locator('#jtCopy').waitFor();}
 const get=async p=>p.evaluate(()=>({status:$('jtNetStatus')?.textContent,ping:$('jtNetMedian')?.textContent,variation:$('jtNetVariation')?.textContent,transport:$('jtNetTransport')?.textContent,count:$('jtNetCount')?.textContent}));
 const enough=async p=>p.waitForFunction(()=>parseInt($('jtNetCount')?.textContent)>=4,null,{timeout:20000});
 await Promise.all([P.waitForFunction(()=>$('jtNetTransport')?.textContent==='WS'&&parseInt($('jtNetCount')?.textContent)>=4,null,{timeout:25000}),enough(Q)]);
 let pc=await get(P),mob=await get(Q);assert.equal(pc.transport,'WS');assert.equal(mob.transport,'HTTP');assert(parseInt(mob.ping)>=100);
 console.log('PASS independent lobby paths',pc,mob);await P.screenshot({path:'/tmp/net-check-PC.png'});await Q.screenshot({path:'/tmp/net-check-touch.png'});
 assert(await Q.locator('#jtCopyLink').isVisible());assert(await Q.locator('#jtLeave').isVisible());
 const start=await P.evaluate(()=>window.__wsPolls);await sleep(3000);const ticks=await P.evaluate(()=>window.__wsPolls)-start;assert(ticks<=10&&ticks>=3,'unexpected waiting cadence '+ticks);console.log('PASS existing wait cadence only',ticks,'polls/3s');
 // Wait enough for controlled HTTP route to replace old RTT samples.
 jitter=true;await Q.waitForFunction(()=>parseInt($('jtNetVariation')?.textContent)>=60&&$('jtNetStatus')?.textContent==='INSTÁVEL',null,{timeout:20000});console.log('PASS actual RTT variation',await get(Q));
 block=true;await Q.bringToFront();await Q.waitForFunction(()=>$('jtNetStatus')?.textContent==='SEM RESPOSTA',null,{timeout:10000});assert.equal((await get(Q)).ping,'—');assert(!/SEM RESPOSTA/.test((await get(P)).status));console.log('PASS waiting room disconnect displayed only on own connection');
 block=false;jitter=false;await Q.waitForFunction(()=>$('jtNetMedian')?.textContent!=='—',null,{timeout:10000});assert.equal((await get(Q)).transport,'HTTP');await Q.evaluate(()=>{window.__qaBlockWS=false});await Q.waitForFunction(()=>$('jtNetTransport')?.textContent==='WS'&&parseInt($('jtNetCount')?.textContent)>=4,null,{timeout:15000});console.log('PASS waiting room reconnect and WS transport',await get(Q));
 const invite=await P.locator('#jtInviteUrl').inputValue(),room=await P.locator('#jtRoomCode').inputValue();await Q.locator('#jtLeave').click();await Q.waitForFunction(()=>!$('jtNetCheck')||$('lobbyModal').hidden,null,{timeout:10000});await Q.goto(invite,{waitUntil:'domcontentloaded'});await Q.locator('#jtJoin').waitFor({state:'visible'});assert.equal(await Q.locator('#jtCode').inputValue(),room);assert(await Q.evaluate(()=>!hasGame));await Q.evaluate(()=>{window.__qaBlockWS=false});await Q.locator('#jtJoin').click();
 await Promise.all([P,Q].map(p=>p.waitForFunction(()=>state==='play'&&hasGame&&document.getElementById('jtPing')?.textContent.includes('WS'),null,{timeout:45000})));
 for(const p of [P,Q]){await p.locator('#shopClose').click();assert(await p.locator('#jtPing').isVisible());}
 console.log('PASS invite and match HUD',await Promise.all([P,Q].map(p=>p.locator('#jtPing').textContent())));
 await P.evaluate(()=>$('abandon').click());await Q.evaluate(()=>$('abandon').click());
 await Promise.all([P,Q].map(p=>p.waitForFunction(()=>state==='menu'&&!hasGame,null,{timeout:10000})));
 // Ensure both team modes share the waiting view and do not leak prior RTT samples.
 for(const [mode,action] of [['duel','duel'],['cs4','cs4']]){
  await P.locator('#modeBtn').click();await P.locator('[data-act="'+action+'"]').click();assert.equal(await P.locator('#jtMode').inputValue(),mode);await P.locator('#jtCreate').click();await P.locator('#jtNetCheck').waitFor();await enough(P);assert(['WS','HTTP'].includes((await get(P)).transport));assert.equal(await P.locator('#jtDuelRoster p').count(),mode==='duel'?4:8);await P.locator('#jtLeave').click();
  await P.waitForFunction(()=>state==='menu'&&!hasGame,null,{timeout:10000});console.log('PASS independent '+mode+' lobby diagnostics, roster and leaving');
 }
 assert.deepEqual(err,[]);await A.close();await B.close();
}finally{await b.close()}})().catch(e=>{console.error(e);process.exitCode=1});
