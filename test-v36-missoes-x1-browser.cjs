const {chromium}=require('playwright-core'),bin=require('@sparticuz/chromium').default,assert=require('node:assert/strict');
const ORIGIN='http://127.0.0.1:18974',sleep=ms=>new Promise(r=>setTimeout(r,ms));
async function api(path,body){const r=await fetch(ORIGIN+'/api/room/'+path,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)});assert.equal(r.status,200);return r.json()}
(async()=>{const b=await chromium.launch({executablePath:await bin.executablePath(),headless:true,args:[...bin.args,'--use-angle=swiftshader','--enable-unsafe-swiftshader']});try{const p=await b.newPage({viewport:{width:1100,height:660}}),errors=[];p.on('pageerror',e=>errors.push(e.message));
for(const route of ['**/api/accounts','**/.netlify/functions/accounts'])await p.route(route,r=>r.fulfill({json:{user:{id:'qa-mission-x1',name:'TesteOnline',owner:false}}}));
await p.goto(ORIGIN,{waitUntil:'domcontentloaded'});await p.waitForFunction(()=>document.getElementById('loadingScreen').hidden&&document.getElementById('accountGate').hidden);
await p.locator('#modeBtn').click();await p.locator('[data-act="rooms"]').first().click();await p.locator('#jtGoal').selectOption('1');await p.locator('#jtCreate').click();await p.locator('#jtCopy').waitFor();const code=(await p.locator('#panelBody strong').textContent()).trim();
const guest=await api('join',{code,name:'TesteRival'});assert.equal(guest.phase,'play');let poseSeq=0,actionSeq=0,s;
const poll=(x,z,actions=[])=>api('poll',{code,token:guest.token,round:1,poseSeq:++poseSeq,pose:{x,y:0,z,angle:Math.PI,visualYaw:Math.PI,ground:0,crouch:false,pace:1,walk:poseSeq,run:true,skinId:'classic',arm:3},actions});
await p.waitForFunction(()=>state==='play'&&hasGame);
const before=await p.evaluate(()=>({gold:profile.gold,dimas:profile.diamonds,games:profile.jtMissions.day.progress.d_games}));
do{s=await poll(1,18);await sleep(400);}while(s.age<15.3);
for(let n=0;n<42;n++){const x=Math.min(6,1+(n+1)*.45),z=Math.max(3,18-Math.max(0,n-11)*.65);await p.evaluate(([x,z])=>{player.x=x;player.z=-z;yaw=0;player.angle=0},[x,z]);s=await poll(x,z);await sleep(150)}
assert(Math.abs(s.players[0].x-6)<.5&&Math.abs(s.players[0].z+3)<.6,JSON.stringify(s.players.map(x=>({x:x.x,z:x.z,hp:x.hp}))));
assert(Math.abs(s.players[1].x-6)<.5&&Math.abs(s.players[1].z-3)<.6);
for(let i=0;i<3&&s.phase!=='done';i++){const r=s.players[1];s=await poll(6,3,[{type:'shot',seq:++actionSeq,round:1,weapon:3,o:[r.x,1.76,r.z],d:[0,0,-1],stamp:Math.round(performance.now())}]);if(s.phase!=='done')await sleep(1500)}
assert.equal(s.phase,'done');assert.equal(s.winner,1);await p.waitForFunction(()=>state==='menu'&&!hasGame&&profile.jtMissions.day.progress.d_games===1,{timeout:20000});
assert.equal(await p.evaluate(()=>profile.jtMissions.day.progress.d_win),0);assert.equal(await p.evaluate(()=>profile.jtMissions.week.progress.w_games),1);assert.equal(await p.evaluate(()=>profile.gold),before.gold);assert.equal(await p.evaluate(()=>profile.diamonds),before.dimas);await p.waitForTimeout(1200);assert.equal(await p.evaluate(()=>profile.jtMissions.day.progress.d_games),1);
await p.locator('#jtMissionEvent').click();await p.screenshot({path:'/tmp/missoes-online.png'});assert.deepEqual(errors,[]);console.log('PASS confirmed X1 server round completion increments once, loss no win, currency unchanged; no production accounts');
}finally{await b.close()}})().catch(e=>{console.error(e);process.exitCode=1});
