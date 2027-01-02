const {chromium}=require('playwright-core'),bin=require('@sparticuz/chromium').default,assert=require('node:assert/strict');
(async()=>{const b=await chromium.launch({executablePath:await bin.executablePath(),headless:true,args:[...bin.args,'--use-angle=swiftshader','--enable-unsafe-swiftshader','--disable-background-timer-throttling','--disable-renderer-backgrounding']});try{
for(const touch of [false,true]){const c=await b.newContext({viewport:touch?{width:844,height:390}:{width:1280,height:720},hasTouch:touch,isMobile:touch}),p=await c.newPage(),errors=[];p.on('pageerror',e=>errors.push(e.message));for(const u of ['**/api/accounts','**/.netlify/functions/accounts'])await p.route(u,r=>r.fulfill({json:{user:{id:'qa-duel-bench',name:'Teste',owner:false}}}));await p.goto('http://127.0.0.1:18974/',{waitUntil:'domcontentloaded'});await p.waitForFunction(()=>document.getElementById('loadingScreen').hidden&&document.getElementById('accountGate').hidden);await p.waitForFunction(()=>characterTexture('classic')!==modelImage);
const rows=await p.evaluate(async()=>{
 jtPerfSet(false);mode={type:'classic',rounds:3};beginMatch();brRestore();mode.type='room';shieldLeft=0;shopClosed=true;jtSquadActive=true;player.squadAlly=true;
 const mate=actor(-2,-11,0),r1=actor(-2,-5,Math.PI),r2=actor(2,-5,Math.PI);mate.squadAlly=true;jtSquadBlue=[player,mate];jtSquadRed=[r1,r2];bot=r1;
 Object.assign(player,{x:2,z:-11,angle:0});yaw=0;pitch=-.055;const actors=[...jtSquadBlue,...jtSquadRed];for(let i=0;i<actors.length;i++){const a=actors[i];a.skinId='classic';a.walk=i*.63;a.pace=.8;a.run=i%2===0;a.arm=4;}
 update=dt=>{elapsed+=dt;for(const a of actors)a.walk+=dt*(a.run?14:9);};const orig=render,out=[];
 for(const quality of ['detail','light'])for(const id of ['steel','ferro','ferro','steel']){jtMaterialQuality=quality;valeSwitchV36(id==='ferro'?'ferro':false);jtSquadMapActive=id==='ferro'?'ferro':'station';let costs=[],num=0;await new Promise(resolve=>{render=function(){const t=performance.now();orig();if(num++>=10)costs.push(performance.now()-t);if(costs.length>=30){render=orig;resolve()}}});const median=costs.sort((a,b)=>a-b)[15];out.push({quality,map:id,cpu:+median.toFixed(2),boxes:staticBoxes.length,solids:solid.length,actors:actors.length});}
 return out;
});assert(rows.every(r=>r.actors===4));assert(rows.filter(x=>x.map==='ferro').every(x=>x.solids===13&&x.boxes===276));assert.deepEqual(errors,[]);console.log(touch?'touch':'pc',JSON.stringify(rows));await c.close();
}
}finally{await b.close()}})().catch(e=>{console.error(e);process.exitCode=1})
