const {chromium}=require('playwright-core'),bin=require('@sparticuz/chromium').default,assert=require('node:assert/strict'),{WebSocket}=require('ws');
const origin='http://127.0.0.1:18974',sleep=ms=>new Promise(r=>setTimeout(r,ms)),aux=[];
async function post(a,b){const r=await fetch(origin+'/api/room/'+a,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(b)});const j=await r.json();assert.equal(r.status,200,JSON.stringify(j));return j;}
async function join(code,name){const m=await post('join',{code,name,mapVersion:'ferro_v1',teamVersion:'cs4_v1'});const ws=new WebSocket(origin.replace('http','ws')+'/x1socket',{origin});await new Promise((r,j)=>{ws.once('open',r);ws.once('error',j)});aux.push({m,ws});return m}
(async()=>{const br=await chromium.launch({executablePath:await bin.executablePath(),headless:true,args:[...bin.args,'--use-angle=swiftshader','--enable-unsafe-swiftshader']});try{
 const pc=await br.newContext({viewport:{width:1280,height:720}}),mob=await br.newContext({viewport:{width:844,height:390},hasTouch:true,isMobile:true}),P=await pc.newPage(),Q=await mob.newPage(),errs=[];
 for(const [p,name] of [[P,'PC-Azul'],[Q,'Touch-Rival']]){p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error'&&m.text().includes('JAVALI X1'))errs.push(m.text())});for(const r of ['**/api/accounts','**/.netlify/functions/accounts'])await p.route(r,route=>route.fulfill({json:{user:{id:name,name,owner:false}}}));}
 await Promise.all([P,Q].map(p=>p.goto(origin+'/',{waitUntil:'domcontentloaded'})));await Promise.all([P,Q].map(p=>p.waitForFunction(()=>document.getElementById('loadingScreen').hidden&&document.getElementById('accountGate').hidden,{timeout:30000})));
 await Promise.all([P,Q].map((p,i)=>p.evaluate(id=>{profile.owned.push(id);profile.skin=id;saveProfile();characterTexture(id);},i?'jt_asfalto_09':'jt_vertice_artico')));
 await P.locator('#modeBtn').click();await P.locator('[data-act="cs4"]').click();assert.equal(await P.locator('#jtMode').inputValue(),'cs4');
 await P.screenshot({path:'/tmp/contra-squad-modo-pc.png'});await P.locator('#jtCreate').click();await P.locator('#jtCopy').waitFor();let code=(await P.locator('#jtRoomCode').inputValue()).trim();assert(/^[0-9A-F]{6}$/.test(code));assert.equal(await P.locator('#jtDuelRoster p').count(),8);
 // Fill three remaining members of blue team; touch client joins first in red team.
 for(let n=1;n<4;n++)await join(code,'AZUL-'+n);
 await P.waitForFunction(()=>document.getElementById('jtRoomStatus').textContent.includes('4/8'));await P.screenshot({path:'/tmp/contra-squad-sala-pc.png'});
 await Q.locator('#lobbyNav button[data-page="rooms"]').tap();await Q.locator('#jtCode').fill(code);await Q.locator('#jtJoin').tap();await Q.locator('#jtCopy').waitFor();await Q.waitForFunction(()=>document.getElementById('jtRoomStatus').textContent.includes('5/8'));assert.equal(await Q.locator('#jtDuelRoster p').count(),8);await Q.screenshot({path:'/tmp/contra-squad-sala-touch.png'});
 for(let n=5;n<8;n++)await join(code,'RIVAL-'+n);
 await Promise.all([P,Q].map(p=>p.waitForFunction(()=>state==='play'&&hasGame&&jtSquadBlue.length===4&&jtSquadRed.length===4&&document.getElementById('gameModeTag').textContent.includes('4V4 ONLINE'),{timeout:30000})));
 await Promise.all([P.waitForFunction(()=>jtSquadRed.some(a=>a.squadName==='Touch-Rival'&&a.skinId==='jt_asfalto_09'&&characterTexture(a.skinId)!==modelImage)),Q.waitForFunction(()=>jtSquadRed.some(a=>a.squadName==='PC-Azul'&&a.skinId==='jt_vertice_artico'&&characterTexture(a.skinId)!==modelImage))]);console.log('PASS 4v4 remote new skin textures');
 for(const [p,t] of [[P,false],[Q,true]]){
 assert(await p.evaluate(()=>jtValeActiveMap==='ferro'&&solid.length===13&&jtStatsRun.type==='cs4'&&jtStatsRun.online&&player.hp===200&&roundOwned.every(Boolean)&&gelCount===3));
 assert.equal(await p.locator('#jtBlueCount').textContent(),'4/4');assert.equal(await p.locator('#jtRedCount').textContent(),'4/4');
 assert.equal(await p.locator('#roundShop .jtShopHead strong').textContent(),'EQUIPAMENTO GRATUITO');await p.locator('[data-weapon="4"]').click();assert.equal(await p.evaluate(()=>weapon),4);await p.locator('#shopClose').click();
 await p.screenshot({path:'/tmp/contra-squad-partida-'+(t?'touch':'pc')+'.png'});
 }
 // Monitor six other real WebSockets at 10 Hz using the server-assigned starting coordinates.
 let id=0;for(const a of aux){let n=0;const sp=[-2.1,-.7,.7,2.1][a.m.side%4],z=a.m.team?18:-18;a.timer=setInterval(()=>{if(a.ws.readyState===WebSocket.OPEN)a.ws.send(JSON.stringify({id:++n,body:{code,token:a.m.token,round:1,poseSeq:n,pose:{x:sp,y:0,z,angle:a.m.team?Math.PI:0,ground:0,pace:0,walk:0,skinId:'classic',arm:2},actions:[]}}))},100);}
 await P.keyboard.press('v');await P.locator('#jtEmoteWheel').waitFor();await P.keyboard.press('6');await P.waitForFunction(()=>player.emoteId===6&&player.emoteT>0);await Q.waitForFunction(()=>jtSquadRed.some(a=>a.squadName==='PC-Azul'&&a.emoteId===6&&a.emoteT>0),null,{timeout:8000});
 await P.keyboard.down('d');await P.waitForFunction(()=>player.emoteT===0);await P.keyboard.up('d');await Q.waitForFunction(()=>jtSquadRed.find(a=>a.squadName==='PC-Azul').emoteT===0,null,{timeout:8000});
 await Q.locator('#emote').tap();await Q.locator('[data-emote="5"]').tap();await P.waitForFunction(()=>jtSquadRed.some(a=>a.squadName==='Touch-Rival'&&a.emoteId===5&&a.emoteT>0),null,{timeout:8000});
 const j=await Q.locator('#joy').boundingBox(),cdp=await mob.newCDPSession(Q);await cdp.send('Input.dispatchTouchEvent',{type:'touchStart',touchPoints:[{x:j.x+j.width*.5,y:j.y+j.height*.22}]});await Q.waitForFunction(()=>player.emoteT===0);await cdp.send('Input.dispatchTouchEvent',{type:'touchEnd',touchPoints:[]});await P.waitForFunction(()=>jtSquadRed.find(a=>a.squadName==='Touch-Rival').emoteT===0,null,{timeout:8000});
 await Promise.all([P,Q].map(p=>p.waitForFunction(()=>!prepActive(),null,{timeout:25000})));
 const x0=await P.evaluate(()=>player.x);await P.keyboard.down('d');await P.waitForFunction(x=>Math.abs(player.x-x)>.8,x0);await P.keyboard.up('d');await Q.waitForFunction(x=>Math.abs(jtSquadRed.find(a=>a.squadName==='PC-Azul').x-x)>.5,x0);
 await Q.locator('#jump').tap();await Q.waitForFunction(()=>player.y>.2);await P.waitForFunction(()=>jtSquadRed.some(a=>a.squadName==='Touch-Rival'&&a.y>.1),null,{timeout:7000});
 // Each team can see all four rivals; receipt and transport HUD remain usable.
 assert(await P.locator('#jtPing').isVisible());assert(await Q.locator('#jtPing').isVisible());assert.deepEqual(errs,[]);
 console.log('PASS real PC and touch browser + six WS clients, dedicated mode and 8-slot join, opposite 4-member teams, Arena de Ferro, free equipment, synchronized emotes, keyboard movement, jump and ping');
 await post('leave',{code,token:aux[0].m.token});await Promise.all([P,Q].map(p=>p.waitForFunction(()=>state==='menu'&&!hasGame,null,{timeout:10000})));console.log('PASS both browsers return safely when room is abandoned');
 await pc.close();await mob.close();
}finally{for(const a of aux){clearInterval(a.timer);a.ws.terminate();await post('leave',{code:a.m.code,token:a.m.token}).catch(()=>{});}await br.close()}})().catch(e=>{console.error(e);process.exitCode=1})
