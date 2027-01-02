const {chromium}=require('playwright-core'),bin=require('@sparticuz/chromium').default,assert=require('node:assert/strict');
const origin='https://javali-tech-v35-online.onrender.com';
(async()=>{const b=await chromium.launch({executablePath:await bin.executablePath(),headless:true,args:[...bin.args,'--use-angle=swiftshader','--enable-unsafe-swiftshader','--disable-background-timer-throttling'],...(process.env.HTTPS_PROXY?{proxy:{server:process.env.HTTPS_PROXY}}:{})});try{
 const A=await b.newContext({viewport:{width:1280,height:720},ignoreHTTPSErrors:true}),B=await b.newContext({viewport:{width:844,height:390},hasTouch:true,isMobile:true,ignoreHTTPSErrors:true}),P=await A.newPage(),Q=await B.newPage(),err=[];
 for(const [p,name] of [[P,'QA_NET_HOST'],[Q,'QA_NET_GUEST']]){p.on('pageerror',e=>err.push(e.message));for(const u of ['**/api/accounts','**/.netlify/functions/accounts'])await p.route(u,r=>r.fulfill({json:{user:{id:name,name,owner:false}}}));}
 await P.goto(origin+'/?v=qa-net-team',{waitUntil:'domcontentloaded'});await P.waitForFunction(()=>$('loadingScreen').hidden&&$('accountGate').hidden);
 for(const [mode,count] of [['duel',4],['cs4',8]]){
 await P.locator('#modeBtn').click();await P.locator('[data-act="'+mode+'"]').click();await P.locator('#jtCreate').click();await P.locator('#jtInviteUrl').waitFor();const url=await P.locator('#jtInviteUrl').inputValue();await Q.goto(url,{waitUntil:'domcontentloaded'});await Q.locator('#jtJoin').waitFor();assert.equal(await Q.locator('#jtMode').inputValue(),mode);await Q.locator('#jtJoin').tap();
 for(const p of [P,Q]){await p.waitForFunction(()=>parseInt($('jtNetCount')?.textContent)>=4,null,{timeout:25000});assert(await p.locator('#jtNetCheck').isVisible());assert.equal(await p.locator('#jtDuelRoster p').count(),count);const v=await p.evaluate(()=>({status:$('jtNetStatus').textContent,ping:$('jtNetMedian').textContent,variation:$('jtNetVariation').textContent,transport:$('jtNetTransport').textContent,count:$('jtNetCount').textContent}));assert(['WS','HTTP'].includes(v.transport));console.log('PASS '+mode+' live host/guest',v);}
 await P.locator('#jtLeave').click();await Q.waitForFunction(()=>state==='menu'&&!hasGame&&$('lobbyModal').hidden,null,{timeout:15000});assert(await P.evaluate(()=>$('lobbyModal').hidden));console.log('PASS '+mode+' both browsers returned to lobby');
 }
 assert.deepEqual(err,[]);await A.close();await B.close();
}finally{await b.close()}})().catch(e=>{console.error(e);process.exitCode=1})
