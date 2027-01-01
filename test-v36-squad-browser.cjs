const {chromium}=require('playwright-core'),bin=require('@sparticuz/chromium').default,assert=require('node:assert/strict');
(async()=>{const browser=await chromium.launch({executablePath:await bin.executablePath(),headless:true,args:[...bin.args,'--use-angle=swiftshader','--enable-unsafe-swiftshader']});
try{
for(const [label,opt] of [['PC',{viewport:{width:1280,height:720}}],['Touch',{viewport:{width:844,height:390},hasTouch:true,isMobile:true}]]){
 const ctx=await browser.newContext(opt),p=await ctx.newPage(),errors=[];p.on('pageerror',e=>errors.push(e.message));
 await p.route('**/api/accounts',r=>r.fulfill({json:{user:{id:'qa-squad',name:'TesteSquad',owner:false}}}));await p.route('**/.netlify/functions/accounts',r=>r.fulfill({json:{user:{id:'qa-squad',name:'TesteSquad',owner:false}}}));
 await p.goto('http://127.0.0.1:18974/',{waitUntil:'domcontentloaded'});await p.waitForFunction(()=>document.getElementById('loadingScreen').hidden&&document.getElementById('accountGate').hidden,{timeout:30000});
 await p.locator('#modeBtn').click();await p.locator('[data-act="mode:cs"]').click();assert((await p.locator('#modeTitle').textContent()).includes('4V4'));
 await p.locator('#start').click();await p.waitForFunction(()=>state==='play'&&jtSquadActive,{timeout:30000});
 assert(await p.evaluate(()=>jtSquadBlue.length===4&&jtSquadRed.length===4&&jtSquadBlue[0]===player&&jtSquadBlue.every(a=>a.hp===200)&&jtSquadRed.every(a=>a.hp===200)&&new Set([...jtSquadBlue,...jtSquadRed].map(a=>a.x+','+a.z)).size===8));
 assert.equal(await p.locator('#roundShop [data-weapon]').count(),8);assert.equal(await p.locator('#jtBlueCount').textContent(),'4/4');assert.equal(await p.locator('#jtRedCount').textContent(),'4/4');
 await p.screenshot({path:'/tmp/squad-shop-'+label+'.png'});
 const buy=async(id)=>label==='Touch'?p.locator(id).tap():p.locator(id).click();
 await buy('#jtBuy4');assert(await p.evaluate(()=>weapon===4&&roundCash===280&&roundOwned[4]));assert((await p.locator('#jtShopFeedback').textContent()).includes('UMP'));
 await buy('#buyGel');assert(await p.evaluate(()=>gelCount===1&&roundCash===230));
 await buy('#jtBuy2');assert(await p.evaluate(()=>weapon===2&&roundCash===230));await buy('#jtBuy4');assert(await p.evaluate(()=>weapon===4&&roundCash===230));
 assert(await p.locator('#jtBuy3').isDisabled());
 await buy('#shopClose');assert(await p.locator('#roundShop').isHidden());await buy('#roundShieldStatus');assert(await p.locator('#roundShop').isVisible());await buy('#shopClose');
 await p.screenshot({path:'/tmp/squad-arena-'+label+'.png'});
 // Actual elapsed gameplay; set remaining prep to a short time to avoid slow software rendering.
 await p.evaluate(()=>{shieldLeft=.15;safeElapsed=0;});await p.waitForFunction(()=>!prepActive());
 await p.waitForFunction(()=>jtSquadBlue.slice(1).some(a=>Math.abs(a.z+18)>1)&&jtSquadRed.some(a=>Math.abs(a.z-18)>1),{timeout:30000});
 await p.screenshot({path:'/tmp/squad-combate-'+label+'.png'});
 assert(await p.evaluate(()=>jtSquadBlue.concat(jtSquadRed).every(a=>Number.isFinite(a.x)&&Number.isFinite(a.z)&&a.hp>=0)));
 // Validate team rules in the browser without relying on chance.
 const checks=await p.evaluate(()=>{player.hp=0;for(const a of jtSquadBlue.slice(1))a.hp=200;for(const a of jtSquadRed)a.hp=200;update(.016);const still=state==='play';const m=medCount,hp=player.hp;heal();const noRevive=player.hp===hp&&medCount===m;const before=score[0];for(const a of jtSquadRed)a.hp=0;update(.016);const won=state==='round'&&score[0]===before+1;update(3.2);const newRound=state==='play'&&jtSquadBlue.length===4&&jtSquadRed.length===4&&jtSquadBlue.concat(jtSquadRed).every(a=>a.hp===200);return {still,noRevive,won,newRound}});
 assert.deepEqual(checks,{still:true,noRevive:true,won:true,newRound:true});assert.deepEqual(errors,[]);
 // Return to lobby and switch to classic to prove squad doesn't leak into other modes.
 await p.evaluate(()=>{hasGame=false;matchEnded=false;showMenu()});assert(await p.evaluate(()=>!jtSquadActive&&jtSquadBlue.length===0&&jtSquadRed.length===0));
 console.log('PASS',label,'8 actors; shop 8 cards, purchase/equip, credits, gels, close/reopen; real bot movement, team elimination, spectator, restart and cleanup');
 await ctx.close();
}
}finally{await browser.close()}})().catch(e=>{console.error(e);process.exitCode=1});
