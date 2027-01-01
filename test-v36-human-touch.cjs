const {chromium}=require('playwright-core'),bin=require('@sparticuz/chromium').default,assert=require('node:assert/strict');
(async()=>{const b=await chromium.launch({executablePath:await bin.executablePath(),headless:true,args:[...bin.args,'--use-angle=swiftshader','--enable-unsafe-swiftshader']});try{
const p=await b.newPage({viewport:{width:844,height:390},hasTouch:true,isMobile:true}),errors=[];p.on('pageerror',e=>errors.push(e.message));await p.route('**/api/accounts',r=>r.fulfill({json:{user:{id:'qa-humantouch',name:'TesteHumanoTouch',owner:false}}}));await p.route('**/.netlify/functions/accounts',r=>r.fulfill({json:{user:{id:'qa-humantouch',name:'TesteHumanoTouch',owner:false}}}));
await p.goto('http://127.0.0.1:18974/',{waitUntil:'domcontentloaded'});await p.waitForFunction(()=>document.getElementById('loadingScreen').hidden&&document.getElementById('accountGate').hidden,{timeout:30000});
await p.waitForFunction(()=>characterTexture('classic')!==modelImage);await p.screenshot({path:'/tmp/human-touch-lobby.png'});
// Inspect previously owned skins without altering production inventory.
await p.evaluate(()=>{profile.skin='jt_vexia';});await p.waitForFunction(()=>characterTexture('jt_vexia')!==modelImage);await p.waitForTimeout(250);await p.screenshot({path:'/tmp/human-touch-skin.png'});await p.evaluate(()=>{profile.skin='classic'});
await p.locator('#modeBtn').tap();await p.locator('[data-act="mode:cs"]').tap();await p.locator('#start').tap();await p.waitForFunction(()=>state==='play'&&jtSquadActive);
await p.locator('#jtBuy4').tap();await p.locator('#shopClose').tap();await p.evaluate(()=>{shieldLeft=0;safeElapsed=0});await p.waitForFunction(()=>!prepActive());
await p.locator('#crouch').tap();await p.waitForFunction(()=>player.crouch===true);await p.screenshot({path:'/tmp/human-touch-crouch.png'});
await p.locator('#crouch').tap();await p.locator('#jump').tap();await p.waitForFunction(()=>player.y>.02);await p.waitForFunction(()=>Math.abs(player.y-(player.ground||0))<.04);
await p.locator('#emote').tap();await p.locator('[data-emote="3"]').tap();await p.waitForFunction(()=>player.emoteId===3&&player.emoteT>0);
await p.screenshot({path:'/tmp/human-touch-emote.png'});
const stats=await p.evaluate(()=>({squad:jtSquadBlue.length+jtSquadRed.length,shop:weapons.length,shape:jtHumanShape([.25,1.75,.25],'cabeca'),noBR:!brActive}));assert(stats.squad===8&&stats.shop===8&&stats.noBR&&stats.shape.every(Number.isFinite));assert.deepEqual(errors,[]);
console.log('PASS touch lobby, prior skin sample, squad purchase, crouch, jump, and emotes');
}finally{await b.close()}})().catch(e=>{console.error(e);process.exitCode=1});
