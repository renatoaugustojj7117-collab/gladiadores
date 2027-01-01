const {chromium}=require('playwright-core'),bin=require('@sparticuz/chromium').default,assert=require('node:assert/strict');
(async()=>{const browser=await chromium.launch({executablePath:await bin.executablePath(),headless:true,args:[...bin.args,'--use-angle=swiftshader','--enable-unsafe-swiftshader']});
try{for(const [label,opt] of [['PC',{viewport:{width:1280,height:720}}],['Touch',{viewport:{width:844,height:390},hasTouch:true,isMobile:true}]]){
 const ctx=await browser.newContext(opt),p=await ctx.newPage(),errors=[];p.on('pageerror',e=>errors.push(e.message));
 for(const route of ['**/api/accounts','**/.netlify/functions/accounts'])await p.route(route,r=>r.fulfill({json:{user:{id:'qa-emotes',name:'TesteEmotes',owner:false}}}));
 await p.goto('http://127.0.0.1:18974/',{waitUntil:'domcontentloaded'});
 await p.waitForFunction(()=>document.getElementById('loadingScreen').hidden&&document.getElementById('accountGate').hidden,{timeout:30000});
 await p.locator('#jtLobbyEmote').click();await p.locator('#jtEmoteWheel').waitFor({state:'visible'});assert.equal(await p.locator('#jtEmoteWheel [data-emote]').count(),6);
 await p.screenshot({path:'/tmp/emotes-novos-menu-'+label+'.png'});
 if(label==='PC')await p.keyboard.press('5');else await p.locator('[data-emote="5"]').tap();
 await p.waitForFunction(()=>hero.emoteId===5&&hero.emoteT>0);await p.waitForTimeout(650);await p.screenshot({path:'/tmp/emotes-novos-coracao-'+label+'.png'});
 await p.waitForFunction(()=>hero.emoteT===0,{timeout:15000});
 await p.locator('#jtLobbyEmote').click();await p.locator('[data-emote="4"]').click();await p.waitForFunction(()=>hero.emoteId===4&&hero.emoteT>0);
 await p.locator('#start').click();await p.waitForFunction(()=>state==='play'&&hasGame,{timeout:30000});assert(await p.evaluate(()=>hero.emoteT===0&&player.emoteT===0&&jtValeSelection==='ferro'));
 await p.locator('#shopClose').click();
 const open=async()=>{if(label==='PC')await p.keyboard.press('v');else await p.locator('#emote').tap();await p.waitForFunction(()=>!document.getElementById('jtEmoteWheel').hidden)};
 for(const id of [1,2,3,4,5,6]){
 await open();await p.locator('[data-emote="'+id+'"]').click();await p.waitForFunction(i=>player.emoteId===i&&player.emoteT>0,id);
 await p.waitForTimeout(700);if(id>=4)await p.screenshot({path:'/tmp/emotes-novos-'+id+'-'+label+'.png'});
 if(label==='PC'){await p.keyboard.down('w');await p.waitForFunction(()=>player.emoteT===0);await p.keyboard.up('w')}else{await p.evaluate(()=>{joy=[0,-1]});await p.waitForFunction(()=>player.emoteT===0);await p.evaluate(()=>{joy=[0,0]});}
 }
 assert.deepEqual(errors,[]);console.log('PASS',label,'lobby preview, all six emotes, transition to round and move cancel');await ctx.close();
 }}finally{await browser.close()}})().catch(e=>{console.error(e);process.exitCode=1})
