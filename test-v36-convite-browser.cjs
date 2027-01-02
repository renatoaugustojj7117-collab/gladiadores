const {chromium}=require('playwright-core'),bin=require('@sparticuz/chromium').default,assert=require('node:assert/strict');
const origin=process.env.JT_ORIGIN||'http://127.0.0.1:18974';
const live=origin.startsWith('https'), sleep=ms=>new Promise(r=>setTimeout(r,ms));
async function post(a,b){const r=await fetch(origin+'/api/room/'+a,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(b)});const j=await r.json();assert.equal(r.status,200,JSON.stringify(j));return j;}
(async()=>{const br=await chromium.launch({executablePath:await bin.executablePath(),headless:true,args:[...bin.args,'--use-angle=swiftshader','--enable-unsafe-swiftshader'],...(live?{proxy:{server:process.env.HTTPS_PROXY}}:{})});
try{
 const errors=[],aux=[];
 async function ctx(touch,name,late=false,deny=false){const c=await br.newContext({viewport:touch?{width:844,height:390}:{width:1280,height:720},hasTouch:touch,isMobile:touch,ignoreHTTPSErrors:live});const p=await c.newPage();const user={id:'qa-'+name,name,owner:false};let joins=0;
 p.on('pageerror',e=>errors.push(e.message));p.on('request',r=>{if(r.url().endsWith('/api/room/join'))joins++});
 for(const r of ['**/api/accounts','**/.netlify/functions/accounts'])await p.route(r,route=>route.fulfill({json:{user:late&&route.request().postDataJSON().action==='session'?null:user}}));
 await p.addInitScript(d=>{Object.defineProperty(navigator,'clipboard',{configurable:true,value:{writeText:async x=>{if(d)throw Error('denied');window.__copied=x;}}})},deny);
 return {c,p,joins:()=>joins};}
 async function ready(p){await p.waitForFunction(()=>document.getElementById('loadingScreen').hidden,null,{timeout:35000});}
 async function lobby(p){await ready(p);await p.waitForFunction(()=>document.getElementById('accountGate').hidden);}
 for(const [mode,cap] of [['x1',2],['duel',4],['cs4',8]]){
  const H=await ctx(true,'Host'+mode,false,true),G=await ctx(false,'Guest'+mode,mode==='duel'),P=H.p,Q=G.p;
  try{
   await P.goto(origin+'/',{waitUntil:'domcontentloaded'});await lobby(P);await P.locator('#lobbyNav button[data-page="rooms"]').tap();await P.locator('#jtMode').selectOption(mode);
   await P.evaluate(()=>document.getElementById('lobbyPanel').scrollTop=900);
   await P.locator('#jtCreate').tap();await P.locator('#jtInviteUrl').waitFor();const link=await P.locator('#jtInviteUrl').inputValue(),code=await P.locator('#jtRoomCode').inputValue();
   assert.match(code,/^[0-9A-F]{6}$/);const url=new URL(link);assert.equal(url.origin,origin);assert.deepEqual([...url.searchParams],[['sala',code],['modo',mode]]);assert.equal(url.hash,'');assert.equal(await P.locator('#lobbyPanel').evaluate(e=>e.scrollTop),0);
   const box=await P.locator('#jtCopyLink').boundingBox();assert(box.y>=0&&box.y+box.height<=390,JSON.stringify(box));
   await P.locator('#jtCopyLink').tap();await P.waitForFunction(()=>document.getElementById('jtCopyStatus').textContent.includes('manualmente'));assert(await P.locator('#jtInviteUrl').evaluate(e=>e.selectionStart===0&&e.selectionEnd===e.value.length));await sleep(400);assert.match(await P.locator('#jtCopyStatus').textContent(),/manualmente/);
   if(mode==='cs4')await P.screenshot({path:'/tmp/jt-invite-sala-touch.png'});
   await Q.goto(link,{waitUntil:'domcontentloaded'});await ready(Q);
   if(mode==='duel'){assert(await Q.locator('#accountGate').isVisible());assert.equal(await Q.locator('#jtCode').count(),0);await Q.locator('#accName').fill('Guestduel');await Q.locator('#accPass').fill('synthetic-test-only');await Q.locator('#accLogin').click();}
   await Q.locator('#jtCode').waitFor();assert.equal(await Q.locator('#jtCode').inputValue(),code);assert.equal(await Q.locator('#jtMode').inputValue(),mode);assert.equal(G.joins(),0);assert.equal(await P.locator('.jtRoomProgress').getAttribute('aria-valuenow'),'1');assert(await Q.locator('#jtJoinTile').evaluate(e=>e.classList.contains('jtInviteReady')));if(mode==='cs4')await Q.screenshot({path:'/tmp/jt-invite-recebido-pc.png'});
   // For team modes, leave a slot before filling to check clipboard success and actual mode.
   await Q.locator('#jtJoin').click();await Q.waitForFunction(()=>state==='play'||!!document.getElementById('jtRoomCode'),null,{timeout:15000});assert.equal(G.joins(),1);
   if(cap>2){await Q.locator('#jtCopyLink').click();await Q.waitForFunction(()=>document.getElementById('jtCopyStatus').textContent.includes('copiado'));assert.equal(await Q.evaluate(()=>window.__copied),link);await Q.locator('#jtCopy').click();await Q.waitForFunction(()=>document.getElementById('jtCopyStatus').textContent.includes('Código copiado'));assert.equal(await Q.evaluate(()=>window.__copied),code);await P.waitForFunction(()=>document.getElementById('jtRoomStatus').textContent.includes('2/'));assert.equal(await P.locator('.jtRoomProgress').getAttribute('aria-valuenow'),'2');
    for(let i=2;i<cap;i++){const a=await post('join',{code,name:'Aux-'+i,mapVersion:'ferro_v1',teamVersion:'cs4_v1',mode});aux.push(a);}
   }
   await Promise.all([P,Q].map(p=>p.waitForFunction(m=>state==='play'&&hasGame&&jtStatsRun?.type===m,mode,{timeout:25000})));assert(await P.locator('#jtPing').isVisible());assert(await Q.locator('#jtPing').isVisible());
   Q.once('dialog',d=>d.accept());await Q.keyboard.press('Escape');await Q.waitForFunction(()=>state==='menu'&&!hasGame,null,{timeout:12000});await P.waitForFunction(()=>state==='menu'&&!hasGame,null,{timeout:12000});
   assert.equal(await P.locator('#lobbyModal').evaluate(e=>e.hidden),true);console.log('PASS',mode,cap,'invite, explicit join, mode, roster, mobile scroll, copy fallback and safe leave');
  }finally{for(const a of aux.splice(0))await post('leave',{code:a.code,token:a.token}).catch(()=>{});await H.c.close();await G.c.close();}
 }
 const Z=await ctx(false,'Invalid');try{await Z.p.goto(origin+'/?sala=%3Cscript%3E&modo=evil',{waitUntil:'domcontentloaded'});await lobby(Z.p);await Z.p.locator('#jtCode').waitFor();assert.equal(await Z.p.locator('#jtCode').inputValue(),'');assert.match(await Z.p.locator('#jtRoomStatus').textContent(),/inválido/);assert.equal(Z.joins(),0);await Z.p.locator('#closePanel').click();await sleep(400);assert(await Z.p.locator('#lobbyModal').evaluate(e=>e.hidden));}finally{await Z.c.close()}
 assert.deepEqual(errors,[]);console.log('PASS invalid invite, no automatic join or unexpected reopen; zero page errors');
}finally{await br.close()}})().catch(e=>{console.error(e);process.exitCode=1})
