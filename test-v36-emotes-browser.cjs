const {chromium}=require('playwright-core');const bin=require('@sparticuz/chromium').default;const assert=require('node:assert/strict');
(async()=>{
const browser=await chromium.launch({executablePath:await bin.executablePath(),headless:true,args:[...bin.args,'--use-angle=swiftshader','--enable-unsafe-swiftshader']});
try{
for(const [label,opt] of [['PC',{viewport:{width:1280,height:720}}],['Touch',{viewport:{width:844,height:390},hasTouch:true,isMobile:true}]]){
 const ctx=await browser.newContext(opt),p=await ctx.newPage(),errors=[];p.on('pageerror',e=>errors.push(e.message));
 await p.route('**/api/accounts',r=>r.fulfill({json:{user:{id:'qa-emotes',name:'TesteEmotes',owner:false}}}));await p.route('**/.netlify/functions/accounts',r=>r.fulfill({json:{user:{id:'qa-emotes',name:'TesteEmotes',owner:false}}}));
 await p.goto('http://127.0.0.1:18974/',{waitUntil:'domcontentloaded'});
 await p.waitForFunction(()=>document.getElementById('loadingScreen').hidden&&document.getElementById('accountGate').hidden,{timeout:25000});
 assert((await p.locator('#lobbyNote').textContent()).includes('EMOTES'));
 await p.locator('#start').click();await p.waitForFunction(()=>state==='play'&&hasGame,{timeout:25000});
 assert(await p.evaluate(()=>player.emoteT===0&&valeActiveV36&&weapons.length===8));
 await p.locator('#shopClose').click();
 const open=async()=>{if(label==='PC')await p.keyboard.press('v');else await p.locator('#emote').tap();await p.waitForFunction(()=>!document.getElementById('jtEmoteWheel').hidden)};
 await open();assert.equal(await p.locator('#jtEmoteWheel [data-emote]').count(),3);await p.screenshot({path:'/tmp/emotes-seletor-'+label+'.png'});
 if(label==='PC')await p.keyboard.press('2');else await p.locator('[data-emote="2"]').tap();
 await p.waitForFunction(()=>player.emoteId===2&&player.emoteT>0);
 await p.waitForTimeout(500);await p.screenshot({path:'/tmp/emotes-saudacao-'+label+'.png'});
 const a=await p.evaluate(()=>jtEmoteArm(player,1));await p.waitForTimeout(250);assert.notEqual(await p.evaluate(()=>jtEmoteArm(player,1)),a);
 if(label==='PC'){await p.keyboard.down('w');await p.waitForFunction(()=>player.emoteT===0);await p.keyboard.up('w');}else {let j=await p.locator('#joy').boundingBox();await p.evaluate(()=>{joy=[0,-1]});await p.waitForFunction(()=>player.emoteT===0);await p.evaluate(()=>{joy=[0,0]});}
 await open();await p.locator('[data-emote="3"]').click();await p.waitForFunction(()=>player.emoteId===3&&player.emoteT>0);
 await p.waitForTimeout(650);await p.screenshot({path:'/tmp/emotes-ritmo-'+label+'.png'});
 const oldAmmo=await p.evaluate(()=>ammo[weapon]);await p.evaluate(()=>shoot());assert.equal(await p.evaluate(()=>ammo[weapon]),oldAmmo);
 await p.waitForFunction(()=>player.emoteT===0,{timeout:15000});
 await open();await p.locator('[data-emote="1"]').click();await p.waitForFunction(()=>player.emoteId===1&&player.emoteT>0);await p.waitForTimeout(650);await p.screenshot({path:'/tmp/emotes-estandarte-'+label+'.png'});
 // Toggling the button while performing cancels. No reload or page error.
 if(label==='PC')await p.keyboard.press('v');else await p.locator('#emote').tap();
 await p.waitForFunction(()=>player.emoteT===0);assert.deepEqual(errors,[]);
 console.log('PASS',label,'lobby, actual match, visible picker, all 3 choices, animation, movement cancel, no fire, expiry, original standard');
 await ctx.close();
}
}finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
