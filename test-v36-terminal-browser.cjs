'use strict';
const {chromium}=require('playwright-core'),bin=require('@sparticuz/chromium').default,assert=require('node:assert/strict');
(async()=>{const browser=await chromium.launch({executablePath:await bin.executablePath(),headless:true,args:[...bin.args,'--use-angle=swiftshader','--enable-unsafe-swiftshader']});
try{for(const [label,opt] of [['PC',{viewport:{width:1280,height:720}}],['Touch',{viewport:{width:844,height:390},hasTouch:true,isMobile:true,deviceScaleFactor:1}]]){
 const ctx=await browser.newContext(opt),p=await ctx.newPage(),errors=[];p.on('pageerror',e=>errors.push(e.message));
 await p.route('**/api/accounts',r=>r.fulfill({json:{user:{id:'qa-terminal',name:'TesteTerminal',owner:false}}}));
 await p.route('**/.netlify/functions/accounts',r=>r.fulfill({json:{user:{id:'qa-terminal',name:'TesteTerminal',owner:false}}}));
 await p.goto('http://127.0.0.1:18974/',{waitUntil:'domcontentloaded'});await p.waitForFunction(()=>document.getElementById('loadingScreen').hidden&&document.getElementById('accountGate').hidden,{timeout:30000});
 await p.locator('#modeBtn').click();assert.equal(await p.locator('#jtSquadMapSelect').inputValue(),'neon');await p.locator('#jtSquadMapSelect').selectOption('station');await p.locator('#jtSquadMapSelect').selectOption('terminal');await p.screenshot({path:'/tmp/terminal-selector-'+label+'.png'});
 await p.locator('[data-act="mode:cs"]').click();assert((await p.locator('#modeDesc').textContent()).includes('TERMINAL MARÍTIMO'));await p.locator('#start').click();await p.waitForFunction(()=>state==='play'&&jtSquadActive&&jtSquadMapActive==='terminal',{timeout:30000});
 const geo=await p.evaluate(()=>{const units=jtSquadBlue.concat(jtSquadRed),open=units.every(a=>!solid.some(b=>overlap(a.x,a.z,b))),symmetric=solid.every(b=>solid.some(q=>b.x===-q.x&&b.z===-q.z&&b.w===q.w&&b.d===q.d&&b.h===q.h));const paths=jtSquadBlue.map((a,i)=>jtSquadPath(a,jtSquadRed[i]).length);return {open,symmetric,paths,boxes:staticBoxes.length,solids:solid.length,actors:units.length,map:jtSquadMapActive}});
 assert(geo.open&&geo.symmetric&&geo.paths.every(n=>n>0)&&geo.actors===8);console.log(label,'geometry',geo);
 assert.equal(await p.locator('#roundShop [data-weapon]').count(),8);assert.equal(await p.locator('#jtBlueCount').textContent(),'4/4');assert.equal(await p.locator('#jtRedCount').textContent(),'4/4');
 const click=async(sel)=>label==='Touch'?p.locator(sel).tap():p.locator(sel).click();
 await click('#jtBuy4');assert(await p.evaluate(()=>weapon===4&&roundCash===280&&roundOwned[4]));await click('#shopClose');await p.screenshot({path:'/tmp/terminal-arena-'+label+'.png'});
 await p.evaluate(()=>{shieldLeft=.12;safeElapsed=0;});await p.waitForFunction(()=>!prepActive());
 await p.waitForFunction(()=>jtSquadBlue.slice(1).some(a=>Math.abs(a.z+18)>1)&&jtSquadRed.some(a=>Math.abs(a.z-18)>1),{timeout:30000});
 if(label==='PC'){await p.keyboard.down('w');await p.waitForTimeout(500);await p.keyboard.up('w');}
 await p.screenshot({path:'/tmp/terminal-combate-'+label+'.png'});
 // Full round simulation (the game loop, not geometry-only); actual movement, damage and outcome.
 const sim=await p.evaluate(()=>{shieldLeft=0;safeElapsed=0;let moving=false,damaged=false;for(let i=0;i<1800&&state==='play';i++){update(.05);if(i===99)moving=jtSquadBlue.slice(1).some(a=>Math.abs(a.z+18)>3)&&jtSquadRed.some(a=>Math.abs(a.z-18)>3);if(jtSquadBlue.concat(jtSquadRed).some(a=>a.hp<200))damaged=true;}return {moving,damaged,state,time,alive:jtSquadBlue.concat(jtSquadRed).filter(a=>a.hp>0).length,finite:jtSquadBlue.concat(jtSquadRed).every(a=>Number.isFinite(a.x)&&Number.isFinite(a.z)&&Number.isFinite(a.hp))}});
 assert(sim.moving&&sim.damaged&&sim.finite);assert(sim.state==='round'||sim.time<=.1||sim.alive<8);console.log(label,'simulation',sim);
 await p.evaluate(()=>{hasGame=false;matchEnded=false;showMenu()});assert(await p.evaluate(()=>!jtSquadActive));
 await p.locator('#modeBtn').click();await p.locator('#jtSquadMapSelect').selectOption('rotate');await p.locator('[data-act="mode:cs"]').click();await p.locator('#start').click();await p.waitForFunction(()=>state==='play'&&jtSquadMapActive==='neon'&&jtSquadActive);assert(await p.evaluate(()=>jtSquadBlue.length===4&&jtSquadRed.length===4));
 for(const map of ['station','terminal']){await p.evaluate(()=>{hasGame=false;matchEnded=false;showMenu()});await p.locator('#start').click();await p.waitForFunction(map=>state==='play'&&jtSquadMapActive===map&&jtSquadActive,map);}
 await p.evaluate(()=>{hasGame=false;matchEnded=false;showMenu()});await p.reload({waitUntil:'domcontentloaded'});await p.waitForFunction(()=>document.getElementById('loadingScreen').hidden&&document.getElementById('accountGate').hidden);await p.locator('#modeBtn').click();assert.equal(await p.locator('#jtSquadMapSelect').inputValue(),'rotate');
 assert.deepEqual(errors,[]);console.log('PASS',label,'selection, 8 actors, purchases, AI in both teams, full round, three-arena rotation and persistence, no page errors');await ctx.close()
}}finally{await browser.close()}})().catch(e=>{console.error(e);process.exitCode=1});
