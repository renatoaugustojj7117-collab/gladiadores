'use strict';
const {chromium}=require('playwright-core'),bin=require('@sparticuz/chromium').default,assert=require('node:assert/strict');
(async()=>{const b=await chromium.launch({executablePath:await bin.executablePath(),headless:true,args:[...bin.args,'--use-angle=swiftshader','--enable-unsafe-swiftshader','--disable-background-timer-throttling','--disable-renderer-backgrounding']});const ctxs=[],pages=[],errors=[];try{
 for(let i=0;i<4;i++){let opts=i%2?{viewport:{width:844,height:390},hasTouch:true,isMobile:true,deviceScaleFactor:1}:{viewport:{width:1100,height:660}};const ctx=await b.newContext(opts),p=await ctx.newPage(),name=['DuplaA','DuplaB','RivalA','RivalB'][i];ctxs.push(ctx);pages.push(p);p.on('pageerror',e=>errors.push(e.message));p.on('console',m=>{if(m.type()==='error'&&m.text().includes('JAVALI X1'))errors.push(m.text())});if(i===1)await p.addInitScript(()=>{const Real=window.WebSocket;window.__qaWS=class extends Real{constructor(...a){super(...a);(window.__qaSockets??=[]).push(this)}};window.WebSocket=window.__qaWS;});for(const route of ['**/.netlify/functions/accounts','**/api/accounts'])await p.route(route,r=>r.fulfill({json:{user:{id:name,name,owner:false}}}));}
 await Promise.all(pages.map(p=>p.goto('http://127.0.0.1:18974/',{waitUntil:'domcontentloaded',timeout:45000})));
 await Promise.all(pages.map(p=>p.waitForFunction(()=>document.getElementById('loadingScreen').hidden&&document.getElementById('accountGate').hidden,{timeout:45000})));
 await Promise.all(pages.map((p,i)=>p.evaluate(id=>{profile.owned.push(id);profile.skin=id;saveProfile();characterTexture(id);},i%2?'jt_asfalto_09':'jt_vertice_artico')));
 for(const p of pages){await p.locator('#modeBtn').click();await p.locator('[data-act="duel"]').click();assert.equal(await p.locator('#jtMode').inputValue(),'duel');}
 const [A,B,C,D]=pages;await A.locator('#jtCreate').click();await A.locator('#jtCopy').waitFor();const code=(await A.locator('#jtRoomCode').inputValue()).trim();assert(/^[A-F0-9]{6}$/.test(code));
 await A.waitForFunction(()=>document.getElementById('jtRoomStatus').textContent.includes('1/4'));
 for(let i=1;i<3;i++){const p=pages[i];await p.locator('#jtCode').fill(code);await p.locator('#jtJoin').click();await A.waitForFunction(n=>document.getElementById('jtRoomStatus').textContent.includes(n+'/4'),i+1,{timeout:12000});}
 assert((await A.locator('#jtDuelRoster').textContent()).includes('DuplaB'));assert((await A.locator('#jtDuelRoster').textContent()).includes('RivalA'));await A.screenshot({path:'/tmp/duel-sala.png'});
 await D.locator('#jtCode').fill(code);await D.locator('#jtJoin').click();
 await Promise.all(pages.map(p=>p.waitForFunction(()=>state==='play'&&hasGame&&jtSquadActive&&jtSquadBlue.length===2&&jtSquadRed.length===2,{timeout:40000})));
 await Promise.all(pages.map(p=>p.waitForFunction(()=>[...jtSquadBlue,...jtSquadRed].filter(a=>a!==player).every(a=>['jt_asfalto_09','jt_vertice_artico'].includes(a.skinId)&&characterTexture(a.skinId)!==modelImage))));console.log('PASS 2v2 remote skin textures');
 for(const p of pages){assert.equal(await p.locator('#jtBlueCount').textContent(),'2/2');assert.equal(await p.locator('#jtRedCount').textContent(),'2/2');assert.match(await p.locator('#gameModeTag').textContent(),/DUELO RELÂMPAGO 2V2/);}
 const rosters=await Promise.all(pages.map(p=>p.evaluate(()=>({me:[player.x,player.z],ally:jtSquadBlue[1].squadName,rivals:jtSquadRed.map(a=>a.squadName)}))));assert.equal(rosters[0].ally,'DuplaB');assert.equal(rosters[2].ally,'RivalB');console.log('PASS browser: four real contexts joined; teams and 2/2 HUD',rosters);
 for(const p of pages){await p.locator('#roundShop').waitFor({state:'visible'});assert.equal(await p.locator('#roundShop [data-weapon]').count(),8);assert.match(await p.locator('.jtShopHead strong').textContent(),/GRATUITO/);assert.equal(await p.locator('#shopGelCount').textContent(),'3');assert.match(await p.locator('.jtShopBottom small').textContent(),/gratuito/);await p.locator('#jtBuy4').click();assert.equal(await p.evaluate(()=>weapon),4);}await A.screenshot({path:'/tmp/duel-equip.png'});for(const p of pages)await p.locator('#shopClose').click();await A.screenshot({path:'/tmp/duel-PC.png'});await B.screenshot({path:'/tmp/duel-touch.png'});
 await Promise.all(pages.map(p=>p.waitForFunction(()=>!prepActive(),{timeout:30000})));
 await Promise.all(pages.map(p=>p.waitForFunction(()=>document.getElementById('jtPing').textContent.includes('WS'),{timeout:15000})));
 const bx=await B.evaluate(()=>player.x),az=await A.evaluate(()=>player.z);const cdp=await ctxs[1].newCDPSession(B);const joy=await B.locator('#joy').boundingBox();const cx=joy.x+joy.width/2,cy=joy.y+joy.height/2;
 await A.keyboard.down('w');await cdp.send('Input.dispatchTouchEvent',{type:'touchStart',touchPoints:[{x:cx+joy.width*.32,y:cy}]});
 await Promise.all([A.waitForFunction(z=>player.z>z+1,az,{timeout:15000}),B.waitForFunction(x=>Math.abs(player.x-x)>.75,bx,{timeout:15000})]);await A.keyboard.up('w');await cdp.send('Input.dispatchTouchEvent',{type:'touchEnd',touchPoints:[]});
 await Promise.all([C.waitForFunction(z=>jtSquadRed.find(a=>a.squadName==='DuplaA').z>z+.6,az,{timeout:10000}),D.waitForFunction(x=>Math.abs(jtSquadRed.find(a=>a.squadName==='DuplaB').x-x)>.5,bx,{timeout:10000})]);
 console.log('PASS browser: keyboard+touch movement replicated to both rivals');
 await B.evaluate(()=>{for(const s of window.__qaSockets||[])s.close();window.WebSocket=undefined;});
 await B.waitForFunction(()=>document.getElementById('jtPing').textContent.includes('HTTP'),{timeout:10000});
 await B.evaluate(()=>{window.WebSocket=window.__qaWS});await B.waitForFunction(()=>document.getElementById('jtPing').textContent.includes('WS'),{timeout:12000});console.log('PASS reconnect/fallback in same four-player room');
 await A.evaluate(()=>{player.angle=yaw;fireCD=0;shoot()});await A.waitForFunction(()=>/TIRO CONFIRMADO|TIRO NA COBERTURA|ACERTO|HEADSHOT|ALIADO/.test(document.getElementById('jtShotStatus').textContent),{timeout:10000});console.log('PASS browser: shot acknowledgment');
 await A.screenshot({path:'/tmp/duel-combate-PC.png'});await B.screenshot({path:'/tmp/duel-combate-touch.png'});
 assert.deepEqual(errors,[]);A.once('dialog',d=>d.accept());await A.keyboard.press('Escape');await Promise.all([B,C,D].map(p=>p.waitForFunction(()=>state==='menu'&&!jtSquadActive,{timeout:15000})));
 console.log('PASS all browser checks');
 }finally{for(const ctx of ctxs)await ctx.close();await b.close()}})().catch(e=>{console.error(e);process.exitCode=1});
