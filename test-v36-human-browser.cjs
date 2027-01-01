const {chromium}=require('playwright-core'),bin=require('@sparticuz/chromium').default,assert=require('node:assert/strict');
(async()=>{const b=await chromium.launch({executablePath:await bin.executablePath(),headless:true,args:[...bin.args,'--use-angle=swiftshader','--enable-unsafe-swiftshader']});try{
const p=await b.newPage({viewport:{width:1280,height:720}}),errors=[];p.on('pageerror',e=>errors.push(e.message));await p.route('**/api/accounts',r=>r.fulfill({json:{user:{id:'qa-human',name:'TesteHumano',owner:false}}}));await p.route('**/.netlify/functions/accounts',r=>r.fulfill({json:{user:{id:'qa-human',name:'TesteHumano',owner:false}}}));
await p.goto('http://127.0.0.1:18974/',{waitUntil:'domcontentloaded'});await p.waitForFunction(()=>document.getElementById('loadingScreen').hidden&&document.getElementById('accountGate').hidden,{timeout:30000});
await p.waitForFunction(()=>characterTexture('classic')!==modelImage);await p.waitForTimeout(500);await p.screenshot({path:'/tmp/human-front.png'});
await p.evaluate(()=>{heroAngle=Math.PI/2});await p.waitForTimeout(350);await p.screenshot({path:'/tmp/human-side.png'});
await p.evaluate(()=>{heroAngle=Math.PI});await p.waitForTimeout(350);await p.screenshot({path:'/tmp/human-back.png'});
await p.locator('#modeBtn').click();await p.locator('[data-act="mode:cs"]').click();await p.locator('#start').click();await p.waitForFunction(()=>state==='play'&&jtSquadActive);
await p.locator('#jtBuy4').click();await p.locator('#shopClose').click();
await p.evaluate(()=>{shieldLeft=0;safeElapsed=0});await p.waitForTimeout(500);await p.screenshot({path:'/tmp/human-game.png'});
const r=await p.evaluate(()=>{let a=[];for(let i=0;i<weapons.length;i++){weapon=i;const g=gunPose(player,false),h1=jtGripArm(player,g,1,[.375,.79,0],null),h2=jtGripArm(player,g,-1,[-.375,.79,0],null);a.push({i,valid:[...g.muzzle,...h1,...h2].every(Number.isFinite),right:Math.hypot(...sub(h1,g.grip)),left:Math.hypot(...sub(h2,g.at(-.064,-.038,weapons[i].pistol?.035:Math.min(.28,g.length*.34))))})}return a});
assert(r.every(x=>x.valid&&x.right<.15&&x.left<.15));assert.equal(await p.evaluate(()=>jtSquadBlue.length+jtSquadRed.length),8);console.log('PASS',r);
await p.evaluate(()=>{weapon=4;jtEmoteChoose(2)});await p.waitForTimeout(600);await p.screenshot({path:'/tmp/human-emote.png'});assert.deepEqual(errors,[]);
}finally{await b.close()}})().catch(e=>{console.error(e);process.exitCode=1});
