const {chromium}=require('playwright-core');const bin=require('@sparticuz/chromium').default;const assert=require('node:assert/strict');
(async()=>{const browser=await chromium.launch({executablePath:await bin.executablePath(),headless:true,args:[...bin.args,'--use-angle=swiftshader','--enable-unsafe-swiftshader']});
try{
 const a=await browser.newContext({viewport:{width:844,height:390}}),b=await browser.newContext({viewport:{width:844,height:390},hasTouch:true,isMobile:true});
 const P=await a.newPage(),Q=await b.newPage();let errors=[];
 for(const [p,n] of [[P,'PlayerA'],[Q,'PlayerB']]){p.on('pageerror',e=>errors.push(e.message));p.on('console',m=>{if(m.type()==='error'&&m.text().includes('JAVALI X1'))errors.push(m.text())});await p.route('**/api/accounts',r=>r.fulfill({json:{user:{id:n,name:n,owner:false}}}));await p.route('**/.netlify/functions/accounts',r=>r.fulfill({json:{user:{id:n,name:n,owner:false}}}));}
 await Promise.all([P,Q].map(p=>p.goto('http://127.0.0.1:18974/',{waitUntil:'domcontentloaded'})));
 await Promise.all([P,Q].map(p=>p.waitForFunction(()=>document.getElementById('loadingScreen').hidden&&document.getElementById('accountGate').hidden,{timeout:30000})));
 await P.locator('#lobbyNav button[data-page="rooms"]').click();await P.locator('#jtCreate').click();
 await P.locator('#jtCopy').waitFor();const code=(await P.locator('#panelBody strong').textContent()).trim();assert(/^[A-F0-9]{6}$/.test(code));
 await Q.locator('#lobbyNav button[data-page="rooms"]').click();await Q.locator('#jtCode').fill(code);await Q.locator('#jtJoin').click();
 await Promise.all([P,Q].map(p=>p.waitForFunction(()=>state==='play'&&hasGame&&document.getElementById('gameModeTag').textContent.includes('X1'),{timeout:30000})));
 await Promise.all([P,Q].map(p=>p.waitForFunction(()=>!prepActive(),{timeout:25000})));
 await P.keyboard.press('v');await P.locator('#jtEmoteWheel').waitFor();await P.keyboard.press('2');
 await P.waitForFunction(()=>player.emoteId===2&&player.emoteT>0);
 await Q.waitForFunction(()=>bot.emoteId===2&&bot.emoteT>0,{timeout:5000});
 const ammo=await P.evaluate(()=>ammo[weapon]);await P.evaluate(()=>shoot());assert.equal(await P.evaluate(()=>ammo[weapon]),ammo);
 await P.keyboard.down('w');await P.waitForFunction(()=>player.emoteT===0);await P.keyboard.up('w');await Q.waitForFunction(()=>bot.emoteT===0,{timeout:5000});
 await Q.locator('#emote').tap();await Q.locator('[data-emote="3"]').tap();await Q.waitForFunction(()=>player.emoteId===3&&player.emoteT>0);await P.waitForFunction(()=>bot.emoteId===3&&bot.emoteT>0,{timeout:5000});
 // Actual touchscreen pointer presses on joystick, not injected movement state.
 const j=await Q.locator('#joy').boundingBox(),cdp=await b.newCDPSession(Q);
 await cdp.send('Input.dispatchTouchEvent',{type:'touchStart',touchPoints:[{x:j.x+j.width/2,y:j.y+j.height/2-j.height*.28}]});
 await Q.waitForFunction(()=>player.emoteT===0,{timeout:5000});await cdp.send('Input.dispatchTouchEvent',{type:'touchEnd',touchPoints:[]});
 await P.waitForFunction(()=>bot.emoteT===0,{timeout:5000});
 assert.deepEqual(errors,[]); console.log('PASS: real X1 rooms through the browser, emote 2 PC to touch and emote 3 touch to PC, no shot during emote, cancellation on actual W and touchscreen joystick');
 await a.close();await b.close();
}finally{await browser.close()}})().catch(e=>{console.error(e);process.exitCode=1});
