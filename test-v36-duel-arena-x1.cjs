const {chromium}=require('playwright-core'),bin=require('@sparticuz/chromium').default,assert=require('node:assert/strict');
(async()=>{const browser=await chromium.launch({executablePath:await bin.executablePath(),headless:true,args:[...bin.args,'--use-angle=swiftshader','--enable-unsafe-swiftshader']});try{
const A=await browser.newContext({viewport:{width:1280,height:720}}),B=await browser.newContext({viewport:{width:844,height:390},hasTouch:true,isMobile:true}),P=await A.newPage(),Q=await B.newPage();let errors=[],abortHTTP=false;
await Q.addInitScript(()=>{const Real=window.WebSocket;window.__realWs=Real;window.__testSockets=[];window.__qaWS=class extends Real{constructor(...args){if(window.__qaBlockWS)throw Error('QA network unavailable');super(...args);window.__testSockets.push(this)}};window.WebSocket=window.__qaWS;});
for(const [p,n] of [[P,'TestePC'],[Q,'TesteTouch']]){p.on('pageerror',e=>errors.push(e.message));p.on('console',m=>{if(m.type()==='error'&&m.text().includes('JAVALI X1'))errors.push(m.text())});await p.route('**/api/accounts',r=>r.fulfill({json:{user:{id:n,name:n,owner:false}}}));await p.route('**/.netlify/functions/accounts',r=>r.fulfill({json:{user:{id:n,name:n,owner:false}}}));}
await Q.route('**/api/room/poll',async r=>{if(abortHTTP)return r.abort();await new Promise(yes=>setTimeout(yes,125));return r.continue()});
await Promise.all([P,Q].map(p=>p.goto('http://127.0.0.1:18974/',{waitUntil:'domcontentloaded'})));
await Promise.all([P,Q].map(p=>p.waitForFunction(()=>document.getElementById('loadingScreen').hidden&&document.getElementById('accountGate').hidden,{timeout:30000})));
await P.locator('#lobbyNav button[data-page="rooms"]').click();await P.locator('#jtCreate').click();
await P.locator('#jtCopy').waitFor();const code=(await P.locator('#jtRoomCode').inputValue()).trim();assert(/^[A-F0-9]{6}$/.test(code));
await Q.locator('#lobbyNav button[data-page="rooms"]').click();await Q.locator('#jtCode').fill(code);await Q.locator('#jtJoin').click();
await Promise.all([P,Q].map(p=>p.waitForFunction(()=>state==='play'&&hasGame&&document.getElementById('gameModeTag').textContent.includes('X1'),{timeout:30000})));
for(const [p,t] of [[P,false],[Q,true]]){await p.locator('#roundShop').waitFor({state:'visible'});assert.equal(await p.locator('#roundShop .jtShopHead strong').textContent(),'EQUIPAMENTO GRATUITO');assert.equal(await p.locator('#buyGel').isHidden(),true);assert.match(await p.locator('[data-quick="1"] span').textContent(),/GRÁTIS/);const choose=async sel=>t?p.locator(sel).tap():p.locator(sel).click();await choose('[data-quick="1"]');assert(await p.evaluate(()=>weapon===4&&roundOwned.every(Boolean)&&roundCash===0&&gelCount===3));await choose('[data-quick="1"]');assert(await p.evaluate(()=>weapon===4&&roundCash===0&&gelCount===3));await p.screenshot({path:'/tmp/quick-x1-'+t+'.png'});await choose('#shopClose');}
console.log('PASS X1 actual free quick menu in PC and touch; no charge/gels duplicated');
await P.keyboard.press('p');await Q.locator('#jtPerspective').tap();assert(await P.evaluate(()=>jtFirstViewActive()));assert(await Q.evaluate(()=>jtFirstViewActive()));console.log('PASS 2 perspectives independently selected');
await Promise.all([P,Q].map(p=>p.waitForFunction(()=>!prepActive(),{timeout:25000})));
assert.deepEqual(await Promise.all([P,Q].map(p=>p.evaluate(()=>({map:jtValeActiveMap,stat:jtStatsRun.map,blocks:solid.length})))),[{map:'ferro',stat:'Arena de Ferro',blocks:13},{map:'ferro',stat:'Arena de Ferro',blocks:13}]);
await Promise.all([P,Q].map(p=>p.waitForFunction(()=>document.getElementById('jtPing').textContent.includes('WS'),{timeout:10000})));
const cdp=await B.newCDPSession(Q),joy=await Q.locator('#joy').boundingBox(),cx=joy.x+joy.width/2,cy=joy.y+joy.height/2;
const touchStart=async(dx,dz)=>cdp.send('Input.dispatchTouchEvent',{type:'touchStart',touchPoints:[{x:cx+dx*joy.width*.32,y:cy+dz*joy.height*.32}]});
const touchEnd=async()=>cdp.send('Input.dispatchTouchEvent',{type:'touchEnd',touchPoints:[]});
await P.keyboard.down('a');await touchStart(1,0);
await Promise.all([P.waitForFunction(()=>player.x>12.75,null,{timeout:25000}).then(()=>P.keyboard.up('a')),Q.waitForFunction(()=>player.x>12.75,null,{timeout:25000}).then(touchEnd)]);console.log('lateral',await Promise.all([P,Q].map(p=>p.evaluate(()=>({x:player.x,z:player.z,fps:jtPerfFps})))))
await P.keyboard.down('w');await touchStart(0,-1);
try{await Promise.all([P.waitForFunction(()=>player.z>-5.4,null,{timeout:30000}).then(()=>P.keyboard.up('w')),Q.waitForFunction(()=>player.z<5.4,null,{timeout:30000}).then(touchEnd)])}catch(e){console.log('forward positions',await Promise.all([P,Q].map(p=>p.evaluate(()=>({x:player.x,z:player.z,hp:player.hp,yaw,joy,keys:Object.keys(keys).filter(k=>keys[k]),fps:jtPerfFps,notice})))));throw e}
await Promise.all([P.waitForFunction(()=>bot.z<7&&bot.x>12.5,{timeout:7000}),Q.waitForFunction(()=>bot.z>-7&&bot.x>12.5,{timeout:7000})]);
const positions=await Promise.all([P,Q].map(p=>p.evaluate(()=>({me:[player.x,player.z],other:[bot.x,bot.z],hp:player.hp}))));
console.log('Two players moved via keyboard and touchscreen:',positions);
const aim=async p=>p.evaluate(()=>{weapon=2;aiming=true;player.angle=yaw=Math.atan2(bot.x-player.x,bot.z-player.z);pitch=0;for(let i=0;i<5;i++){camera();const dx=bot.x-cam[0],dz=bot.z-cam[2],dy=bot.y+1.25-cam[1];yaw=Math.atan2(dx,dz);pitch=Math.atan2(dy,Math.hypot(dx,dz));player.angle=yaw;}camera()});
const hp0=await Q.evaluate(()=>player.hp);
await aim(P);await P.evaluate(()=>shoot());
await P.waitForFunction(()=>{const e=document.getElementById('jtShotStatus');return !e.hidden&&/ACERTO|HEADSHOT/.test(e.textContent)},{timeout:7000});
await Q.waitForFunction(h=>player.hp<h,hp0,{timeout:7000});await P.screenshot({path:'/tmp/x1-acerto-PC.png'});assert.equal(await P.evaluate(()=>ammo[2]),11);
console.log('PASS: WS shot confirmation and actual opponent damage');await P.keyboard.press('p');assert.equal(await P.evaluate(()=>jtFirstViewActive()),false);assert(await Q.evaluate(()=>jtFirstViewActive()));
// Force mobile transport down, then check HTTP fallback under simulated latency.
await Q.evaluate(()=>{window.__qaBlockWS=true;for(const s of window.__testSockets)try{s.close()}catch{};});
await Q.waitForFunction(()=>document.getElementById('jtPing').textContent.includes('HTTP'),{timeout:8000});await Q.screenshot({path:'/tmp/x1-http-touch.png'});
const hp1=await P.evaluate(()=>player.hp);
await aim(Q);await Q.locator('#fire').tap();
await Q.waitForFunction(()=>{const e=document.getElementById('jtShotStatus');return !e.hidden&&/ACERTO|HEADSHOT/.test(e.textContent)},{timeout:9000});
await P.waitForFunction(h=>player.hp<h,hp1,{timeout:9000});await Q.screenshot({path:'/tmp/x1-acerto-touch.png'});
console.log('PASS: touch shot confirmed through HTTP fallback with 125ms delay');
// Temporary break in transport: prevent shooting while stale, preserve room, reconnect.
abortHTTP=true;
await Q.waitForFunction(()=>document.getElementById('jtShotStatus').textContent.includes('CONEXÃO INSTÁVEL'),{timeout:7000});
const ammo=await Q.evaluate(()=>ammo[weapon]);await Q.evaluate(()=>{fireCD=0;shoot()});assert.equal(await Q.evaluate(()=>ammo[weapon]),ammo);
assert(await Q.evaluate(()=>hasGame&&state==='play'));
abortHTTP=false;await Q.evaluate(()=>{window.__qaBlockWS=false});
await Q.waitForFunction(()=>document.getElementById('jtPing').textContent.includes('WS')&&hasGame&&state==='play',{timeout:12000});
assert((await Q.locator('#gameModeTag').textContent()).includes(code));assert.deepEqual(errors,[]);
console.log('PASS: stale transport blocks queued shot, room preserved and socket reconnected');
await P.evaluate(()=>$('abandon').click());await Q.evaluate(()=>$('abandon').click());await A.close();await B.close();
}finally{await browser.close()}})().catch(e=>{console.error(e);process.exitCode=1});
