const {chromium}=require('playwright-core'),bin=require('@sparticuz/chromium').default,assert=require('node:assert/strict');
(async()=>{const b=await chromium.launch({executablePath:await bin.executablePath(),headless:true,args:[...bin.args,'--use-angle=swiftshader','--enable-unsafe-swiftshader']});try{
 for(const touch of [false,true])for(const port of [18974,18975,18975,18974]){const candidate=port===18975,c=await b.newContext({viewport:touch?{width:844,height:390}:{width:1100,height:660},hasTouch:touch,isMobile:touch}),p=await c.newPage(),errors=[];p.on('pageerror',e=>errors.push(e.message));for(const u of ['**/api/accounts','**/.netlify/functions/accounts'])await p.route(u,r=>r.fulfill({json:{user:{id:'qa-pose-bench',name:'Teste',owner:false}}}));await p.goto('http://127.0.0.1:'+port+'/',{waitUntil:'domcontentloaded'});await p.waitForFunction(()=>document.getElementById('loadingScreen').hidden&&document.getElementById('accountGate').hidden);await p.waitForFunction(()=>characterTexture('classic')!==modelImage);
 const stats=await p.evaluate(async()=>{jtPerfSet(false);jtSquadMapChoice='neon';mode={type:'cs',rounds:5};beginMatch();shopClosed=true;updateHUD();let frames=0;
 // Deterministically animate all eight avatars in their visible spawn/near-mid positions, no simulation or networking.
 const actors=[...jtSquadBlue,...jtSquadRed];for(let i=0;i<actors.length;i++){const a=actors[i];a.walk=i*.63;a.pace=.86;a.run=i%2===0;a.angle=i<4?0:Math.PI;a.x=(i%4-1.5)*1.3;a.z=i<4?-14:-4;}
 update=dt=>{elapsed+=dt;for(const a of actors)a.walk+=dt*(a.run?14:9);};
 const original=render,characterOriginal=newCharacter;let costs=[],chars=[],starts=[],num=0;
 await new Promise(resolve=>{render=function(){let t=performance.now();let sum=0;newCharacter=(...args)=>{const s=performance.now(),v=characterOriginal(...args);sum+=performance.now()-s;return v};original();newCharacter=characterOriginal;const delta=performance.now()-t;if(num++>=18){costs.push(delta);chars.push(sum);starts.push(t);}if(costs.length>=40){render=original;resolve()}}});
 const p50=a=>+a.slice().sort((x,y)=>x-y)[Math.floor(a.length/2)].toFixed(2);return {samples:costs.length,cpu:p50(costs),actorCpu:p50(chars),frame:p50(starts.slice(1).map((v,i)=>v-starts[i])),index:jtIndexedLast.indices,verts:jtIndexedLast.vertices};
 });assert.deepEqual(errors,[]);assert(stats.index>stats.verts);console.log(touch?'touch':'pc',candidate?'candidate':'base',JSON.stringify(stats));await c.close();
 }
}finally{await b.close()}})().catch(e=>{console.error(e);process.exitCode=1});
