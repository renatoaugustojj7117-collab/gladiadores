const {chromium}=require('playwright-core'),bin=require('@sparticuz/chromium').default,assert=require('node:assert/strict');
(async()=>{const b=await chromium.launch({executablePath:await bin.executablePath(),headless:true,args:[...bin.args,'--use-angle=swiftshader','--enable-unsafe-swiftshader']});try{
for(const [label,opt] of [['PC',{viewport:{width:1280,height:720}}],['Touch',{viewport:{width:844,height:390},hasTouch:true,isMobile:true}]]){
 const ctx=await b.newContext(opt),p=await ctx.newPage(),errors=[];p.on('pageerror',e=>errors.push(e.message));p.on('console',m=>{if(m.type()==='error'&&m.text().includes('shader'))errors.push(m.text())});
 await p.route('**/api/accounts',r=>r.fulfill({json:{user:{id:'qa-materiais',name:'TesteMateriais',owner:false}}}));await p.route('**/.netlify/functions/accounts',r=>r.fulfill({json:{user:{id:'qa-materiais',name:'TesteMateriais',owner:false}}}));
 await p.goto('http://127.0.0.1:18974/',{waitUntil:'domcontentloaded'});await p.waitForFunction(()=>document.getElementById('loadingScreen').hidden&&document.getElementById('accountGate').hidden,{timeout:30000});
 await p.waitForFunction(()=>jtAtlasGPU&&gl.getProgramParameter(prog,gl.LINK_STATUS),{timeout:30000});
 assert(await p.evaluate(()=>!fallback));await p.screenshot({path:'/tmp/mat-lobby-'+label+'.png'});
 // User can select the lightweight mode in the real settings menu; the choice persists.
 await p.locator('#lobbyTop button[data-page="settings"]').click();await p.locator('#jtMaterialUi').selectOption('light');
 assert(await p.evaluate(()=>jtMaterialQuality==='light'&&gameStorage.getItem('jt_material_quality_v36')==='light'));await p.locator('#closePanel').click();
 await p.locator('#modeBtn').click();await p.locator('[data-act="mode:cs"]').click();await p.locator('#start').click();await p.waitForFunction(()=>state==='play'&&jtSquadActive,{timeout:25000});
 await p.locator('#shopClose').click();await p.evaluate(()=>{yaw=0;pitch=-.055;player.x=0;player.z=-18;shieldLeft=13});
 await p.waitForTimeout(300);await p.screenshot({path:'/tmp/mat-station-light-'+label+'.png'});
 // Same camera/arena, detailed textures enabled.
 const low=await p.evaluate(()=>new Promise(resolve=>{let t=performance.now(),n=0;function step(){if(++n>=9)resolve((performance.now()-t)/8);else requestAnimationFrame(step)}requestAnimationFrame(step)}));
 await p.evaluate(()=>{jtMaterialQuality='detail';jtSaveMaterials();shieldLeft=13;yaw=0;pitch=-.055});await p.waitForFunction(()=>jtShadowSource===solid);
 await p.waitForTimeout(300);await p.screenshot({path:'/tmp/mat-station-detail-'+label+'.png'});
 const high=await p.evaluate(()=>new Promise(resolve=>{let t=performance.now(),n=0;function step(){if(++n>=9)resolve((performance.now()-t)/8);else requestAnimationFrame(step)}requestAnimationFrame(step)}));
 const facts=await p.evaluate(()=>({materials:[...new Set(staticBoxes.map(b=>jtMaterialClass(b,false)))],solid:solid.length,texture:!!jtAtlasGPU,shadow:jtShadowSource===solid,err:gl.getError(),actors:jtSquadBlue.length+jtSquadRed.length}));
 assert(facts.materials.includes(1)&&facts.materials.includes(2)&&facts.materials.includes(3)&&facts.texture&&facts.shadow&&facts.actors===8);
 assert.deepEqual(errors,[]);console.log(label,{low,high,...facts});
 // Visit second arena, and verify distinct materials regenerated on map change.
 await p.evaluate(()=>{hasGame=false;matchEnded=false;showMenu()});await p.locator('#modeBtn').click();await p.locator('[data-act="mode:classic"]').click();await p.locator('#start').click();await p.waitForFunction(()=>state==='play'&&valeActiveV36,{timeout:35000});await p.locator('#shopClose').click();await p.waitForFunction(()=>jtShadowSource===solid);
 await p.evaluate(()=>{yaw=0;pitch=-.06;player.x=0;player.z=-18;shieldLeft=14});await p.waitForTimeout(300);await p.screenshot({path:'/tmp/mat-gasoduto-detail-'+label+'.png'});
 assert(await p.evaluate(()=>jtMaterialClass(staticBoxes[0],false)===1&&jtShadowSource===solid&&weapons.length===8&&jtEmoteNames.length===4));
 await p.evaluate(()=>{hasGame=false;matchEnded=false;showMenu()});await p.locator('#modeBtn').click();await p.locator('[data-act="mode:train"]').click();await p.locator('#start').click();await p.waitForFunction(()=>jtTrainActive&&state==='play');await p.waitForTimeout(300);await p.screenshot({path:'/tmp/mat-training-detail-'+label+'.png'});assert(await p.evaluate(()=>jtShadowSource===solid&&jtTrainTargets.length===4&&roundOwned.every(Boolean)));
 assert.deepEqual(errors,[]);await ctx.close();
}
}finally{await b.close()}})().catch(e=>{console.error(e);process.exitCode=1});
