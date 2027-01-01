const {chromium}=require('playwright-core'),bin=require('@sparticuz/chromium').default,assert=require('node:assert/strict');
(async()=>{const b=await chromium.launch({executablePath:await bin.executablePath(),headless:true,args:[...bin.args,'--use-angle=swiftshader','--enable-unsafe-swiftshader']});try{
const p=await b.newPage({viewport:{width:844,height:390},hasTouch:true,isMobile:true}),errors=[];p.on('pageerror',e=>errors.push(e.message));await p.route('**/api/accounts',r=>r.fulfill({json:{user:{id:'qa-sim',name:'TesteSim',owner:false}}}));await p.route('**/.netlify/functions/accounts',r=>r.fulfill({json:{user:{id:'qa-sim',name:'TesteSim',owner:false}}}));
await p.goto('http://127.0.0.1:18974/',{waitUntil:'domcontentloaded'});await p.waitForFunction(()=>document.getElementById('loadingScreen').hidden&&document.getElementById('accountGate').hidden,{timeout:30000});
await p.locator('#modeBtn').click();await p.locator('[data-act="mode:cs"]').click();await p.locator('#start').click();await p.waitForFunction(()=>state==='play'&&jtSquadActive);
await p.screenshot({path:'/tmp/squad-shop-final-Touch.png'});
// Geometry: equal mirrored solids, free spawns, a connected path across each flank.
const geo=await p.evaluate(()=>{const units=jtSquadBlue.concat(jtSquadRed),open=units.every(a=>!solid.some(b=>overlap(a.x,a.z,b)));const symmetric=solid.every(b=>solid.some(q=>b.x===-q.x&&b.z===-q.z&&b.w===q.w&&b.d===q.d&&b.h===q.h));const paths=jtSquadBlue.map((a,i)=>jtSquadPath(a,jtSquadRed[i]).length);return {open,symmetric,paths}});
assert(geo.open&&geo.symmetric&&geo.paths.every(n=>n>0));
await p.locator('#shopClose').tap();await p.screenshot({path:'/tmp/squad-arena-final-Touch.png'});
const sim=await p.evaluate(()=>{shieldLeft=0;safeElapsed=0;const start=jtSquadBlue.concat(jtSquadRed).map(a=>a.hp),damage=[];let moving=false;for(let i=0;i<1800&&state==='play';i++){update(.05);if(i===99)moving=jtSquadBlue.slice(1).some(a=>Math.abs(a.z+18)>3)&&jtSquadRed.some(a=>Math.abs(a.z-18)>3);if(i%100===0)damage.push(jtSquadBlue.concat(jtSquadRed).reduce((n,a)=>n+200-a.hp,0));}return {moving,damage,state,score:[...score],time,alive:jtSquadBlue.concat(jtSquadRed).filter(a=>a.hp>0).length,finite:jtSquadBlue.concat(jtSquadRed).every(a=>Number.isFinite(a.x)&&Number.isFinite(a.z)&&Number.isFinite(a.hp))}});
assert(sim.moving&&sim.damage.some(d=>d>0)&&sim.finite);assert(sim.state==='round'||sim.time<=.1||sim.alive<8);console.log('PASS geometry',geo,'simulated full round',sim);
assert.deepEqual(errors,[]);
}finally{await b.close()}})().catch(e=>{console.error(e);process.exitCode=1});
