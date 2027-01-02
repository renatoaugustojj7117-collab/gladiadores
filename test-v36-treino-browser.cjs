const {chromium}=require('playwright-core'),bin=require('@sparticuz/chromium').default,assert=require('node:assert/strict');
(async()=>{const b=await chromium.launch({executablePath:await bin.executablePath(),headless:true,args:[...bin.args,'--use-angle=swiftshader','--enable-unsafe-swiftshader']});try{
for(const [label,opt] of [['PC',{viewport:{width:1280,height:720}}],['Touch',{viewport:{width:844,height:390},hasTouch:true,isMobile:true}]]){
 const ctx=await b.newContext(opt),p=await ctx.newPage(),errors=[],yt=[];p.on('pageerror',e=>errors.push(e.message));p.on('request',r=>{if(r.url().includes('youtube'))yt.push(r.url())});
 await p.addInitScript(()=>localStorage.setItem('preview29_glad_lobby_music_v20',JSON.stringify({enabled:true,volume:100})));
 await p.route('**/api/accounts',r=>r.fulfill({json:{user:{id:'qa-treino',name:'TesteTreino',owner:false}}}));await p.route('**/.netlify/functions/accounts',r=>r.fulfill({json:{user:{id:'qa-treino',name:'TesteTreino',owner:false}}}));
 await p.goto('http://127.0.0.1:18974/',{waitUntil:'domcontentloaded'});await p.waitForFunction(()=>document.getElementById('loadingScreen').hidden&&document.getElementById('accountGate').hidden,{timeout:30000});
 await p.waitForFunction(()=>characterTexture('classic')!==modelImage);assert.equal(await p.locator('#lobbyMusicDock').count(),0);
 await p.screenshot({path:'/tmp/treino-lobby-'+label+'.png'});
 await p.evaluate(()=>{heroAngle=Math.PI/2});await p.waitForTimeout(350);await p.screenshot({path:'/tmp/treino-lobby-lado-'+label+'.png'});
 const feet=await p.evaluate(()=>jtFootMeshes().map(m=>({min:Math.min(...m[1][0].map(v=>v[2])),max:Math.max(...m[1][0].map(v=>v[2])),verts:m[1][0].length})));
 console.log('current shoe bounds',feet);assert(feet.length===2&&feet.every(x=>Number.isFinite(x.max)&&Number.isFinite(x.min)&&x.max-x.min>.20&&x.min<-.06&&x.verts>50));
 await p.locator('#lobbyTop button[data-page="settings"]').click();assert.equal(await p.locator('#musicEnabledUi').count(),0);await p.locator('#closePanel').click();
 await p.locator('#modeBtn').click();await p.locator('[data-act="mode:train"]').click();await p.locator('#start').click();await p.waitForFunction(()=>state==='play'&&jtTrainActive,{timeout:30000});
 assert(await p.evaluate(()=>roundOwned.every(Boolean)&&reserve.every(n=>n===999)&&!prepActive()&&jtTrainTargets.length===4&&!jtSquadActive));
 await p.waitForTimeout(650);await p.screenshot({path:'/tmp/treino-campo-'+label+'.png'});
 // Deterministic aim at central target through game camera, fire through actual game shoot().
 const result=await p.evaluate(()=>{let startGold=profile.gold,startD=profile.diamonds;player.x=.72;player.z=-10;yaw=0;pitch=-.12;weapon=2;fireCD=0;camera();let shot0=jtTrainStats.shots;shoot();const after={...jtTrainStats};return {after,startGold,startD,unchanged:profile.gold===startGold&&profile.diamonds===startD}});assert(result.after.shots===1&&result.after.hits===1&&result.unchanged); 
 // Verify the target ray and scoring handler directly as well as the actual shot.
 assert(await p.evaluate(()=>{const o=[0,1.33,-5],d=[0,0,1],h=jtTrainRay(o,d);return h.actor===jtTrainTargets[1]&&h.head}));
 assert(await p.evaluate(()=>jtTrainStats.hits===1&&jtTrainStats.damage>0));
 const open=label==='Touch'?()=>p.locator('#jtTrainToggle').tap():()=>p.keyboard.press('t');await open();await p.locator('#jtTrainPanel').waitFor();
 assert.equal(await p.locator('#jtTrainPanel [data-train-weapon]').count(),8);await p.screenshot({path:'/tmp/treino-opcoes-'+label+'.png'});
 await p.locator('[data-train-weapon="7"]').click();assert(await p.evaluate(()=>weapon===7));
 await p.locator('#jtTrainMove').click();const x=await p.evaluate(()=>jtTrainTargets[3].x);await p.waitForFunction(v=>Math.abs(jtTrainTargets[3].x-v)>.1,x);await p.locator('#jtTrainClear').click();assert(await p.evaluate(()=>jtTrainStats.shots===0&&jtTrainStats.hits===0&&ammo[7]===weapons[7].mag));
 await p.locator('#jtTrainClose').click();assert(await p.locator('#jtTrainPanel').isHidden());await p.evaluate(()=>{hasGame=false;matchEnded=false;showMenu()});assert(await p.evaluate(()=>!jtTrainActive&&!jtSquadActive));assert.deepEqual(yt,[]);assert.deepEqual(errors,[]);
 console.log('PASS',label,'music absent even with stored preference, shoe volume, lobby rotation, practice, free weapons, shot/ray/scoring, moving target, reset, cleanup');
 await ctx.close();
}
}finally{await b.close()}})().catch(e=>{console.error(e);process.exitCode=1});
