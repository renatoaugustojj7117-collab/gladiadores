const {chromium}=require('playwright-core'),bin=require('@sparticuz/chromium').default,assert=require('node:assert/strict');
const origin=process.env.JT_TEST_ORIGIN||'http://127.0.0.1:18974';
(async()=>{const browser=await chromium.launch({executablePath:await bin.executablePath(),headless:true,args:[...bin.args,'--use-angle=swiftshader','--enable-unsafe-swiftshader'],...(process.env.JT_TEST_ORIGIN?{proxy:{server:process.env.HTTPS_PROXY}}:{})});
try{
for(const [label,opt] of [['PC',{viewport:{width:1280,height:720}}],['Touch',{viewport:{width:844,height:390},hasTouch:true,isMobile:true}]]){
 const ctx=await browser.newContext({...opt,ignoreHTTPSErrors:!!process.env.JT_TEST_ORIGIN}),p=await ctx.newPage(),errors=[];p.on('pageerror',e=>errors.push(e.message));
 for(const route of ['**/api/accounts','**/.netlify/functions/accounts'])await p.route(route,r=>r.fulfill({json:{user:{id:'qa-dom',name:'TesteDom',owner:false}}}));
 await p.goto(origin+'/',{waitUntil:'domcontentloaded'});await p.waitForFunction(()=>document.getElementById('loadingScreen').hidden&&document.getElementById('accountGate').hidden,null,{timeout:30000});
 const click=async s=>label==='Touch'?p.locator(s).tap():p.locator(s).click();
 await click('#modeBtn');await p.locator('[data-act="mode:dom"]').scrollIntoViewIfNeeded();await p.screenshot({path:'/tmp/dom-menu-'+label+'.png'});await click('[data-act="mode:dom"]');
 assert.match(await p.locator('#modeTitle').textContent(),/DOMINAÇÃO/);
 const account=await p.evaluate(()=>JSON.stringify(profile));
 await click('#start');await p.waitForFunction(()=>state==='play'&&jtDomActive,null,{timeout:30000});
 assert(await p.evaluate(()=>jtSquadActive&&jtSquadBlue.length===4&&jtSquadRed.length===4&&jtDomZones.length===3&&goal===100&&time===150&&jtStatsRun===null&&jtSquadMapActive==='station'));
 await click('#jtBuy4');await click('#buyGel');await click('#shopClose');assert(await p.evaluate(()=>weapon===4&&gelCount===1));
 await p.evaluate(()=>{shieldLeft=.1});await p.waitForFunction(()=>!prepActive());await p.waitForFunction(()=>jtSquadBlue.slice(1).some(a=>a.z>-16)&&jtSquadRed.some(a=>a.z<16),null,{timeout:30000});
 const position=await p.evaluate(()=>[player.x,player.z]);
 if(label==='PC'){await p.keyboard.down('KeyW');await p.waitForFunction(z=>player.z>z+.4,position[1]);await p.keyboard.up('KeyW');}
 else{const b=await p.locator('#joy').boundingBox(),x=b.x+b.width/2,y=b.y+b.height/2,cdp=await ctx.newCDPSession(p);await cdp.send('Input.dispatchTouchEvent',{type:'touchStart',touchPoints:[{x,y}]});await cdp.send('Input.dispatchTouchEvent',{type:'touchMove',touchPoints:[{x,y:y-b.height*.35}]});await p.waitForFunction(z=>player.z>z+.4,position[1]);await cdp.send('Input.dispatchTouchEvent',{type:'touchEnd',touchPoints:[]});await cdp.detach();}
 await click('#pause');assert(await p.evaluate(()=>state==='menu'&&hasGame&&jtDomActive));const paused=await p.evaluate(()=>time);await p.waitForTimeout(150);assert.equal(await p.evaluate(()=>time),paused);await click('#start');assert(await p.evaluate(()=>state==='play'&&jtDomActive));
 
 const sim=await p.evaluate(()=>{let occ=[0,0,0],capture=0,dispute=0,resp=0,prev=[...jtSquadBlue,...jtSquadRed].map(a=>a.hp);const t0=performance.now();for(let i=0;i<1400&&state==='play';i++){
 update(.05);for(const [j,z] of jtDomZones.entries()){if(z.counts[0]+z.counts[1])occ[j]++;if(z.owner>=0)capture++;if(z.contested)dispute++}
 for(const [j,a] of [...jtSquadBlue,...jtSquadRed].entries()){if(prev[j]<=0&&a.hp>0)resp++;prev[j]=a.hp}
 }return {occ,capture,dispute,resp,score:[...score],time,state,cpu:performance.now()-t0,positions:[...jtSquadBlue,...jtSquadRed].map(a=>[a.x,a.z,a.hp,a.domSlot])}});
 console.log(label,'simulation',JSON.stringify(sim));assert(sim.occ.every(n=>n>0),'each point reachable');assert(sim.dispute>0&&sim.capture>0,'bots capture/dispute');assert(sim.resp>0,'real bot respawn');assert(sim.score.some(n=>n>0));
 // Place camera at an open lane for visible objective markers; preserve controlled snapshot of live scene.
 await p.evaluate(()=>{if(state!=='play'){state='play';time=70}Object.assign(player,{x:0,z:-5.8,y:0,hp:200,angle:0});notice='';yaw=0;pitch=-.055;render();updateHUD()});
 await p.screenshot({path:'/tmp/dom-arena-'+label+'.png'});
 // Deterministic rule checks in actual page, independent of RNG.
 const result=await p.evaluate(()=>{
  jtDomStart();jtDomReset();shieldLeft=0;state='play';const [a,b,c]=jtDomZones;
  for(const p of [...jtSquadBlue,...jtSquadRed]){p.x=0;p.z=p.squadAlly?-18:18;p.hp=200;}
  player.x=a.x;player.z=0;jtDomStep(1);const pending=a.owner===-1&&a.progress===1;jtDomStep(1);const captured=a.owner===0&&score[0]===1;
  const red=jtSquadRed[1];red.x=a.x;red.z=0;const before=score[0];jtDomStep(1);const contest=a.contested&&a.capturing===-1&&before===score[0];
  player.z=-18;jtDomStep(1);const partial=a.capturing===1&&a.progress===1;jtDomStep(1);const stolen=a.owner===1&&score[1]===1;
  red.z=18;jtDomStep(1);const held=a.owner===1&&score[1]===2;
  player.hp=0;red.hp=0;const x=player.domSpawn[0],z=player.domSpawn[1];jtDomRespawns(3.9);const waiting=!player.hp&&!red.hp;const beforeActive=state==='play';jtDomRespawns(.1);const respawn=player.hp===200&&red.hp===200&&player.z===z&&Math.abs(player.x-x)<=9&&ammo[weapon]===weapons[weapon].mag&&medCount===2;
  score=[12,12];time=0;jtDomStep(.01);const tie=state==='round'&&jtDomResult==='EMPATE';update(3.2);const clean=state==='menu'&&!jtDomActive&&!jtSquadActive&&$('jtDomHUD').hidden&&$('endtext').textContent.includes('EMPATE');
  return {pending,captured,contest,partial,stolen,held,waiting,beforeActive,respawn,tie,clean};
 });assert(Object.values(result).every(Boolean),JSON.stringify(result));assert.equal(await p.evaluate(()=>JSON.stringify(profile)),account,'no profile/economy change');
 // Second mode, victory at goal, then regular mode is still independent.
 await click('#start');await p.waitForFunction(()=>jtDomActive&&state==='play');
 const won=await p.evaluate(()=>{shieldLeft=0;state='play';jtDomZones[0].owner=0;score=[99,5];jtDomClock=.99;jtDomStep(.02);const ok=state==='round'&&jtDomResult.includes('AZUL')&&score[0]===100;update(3.2);return ok&&state==='menu'&&$('endtext').textContent.includes('100 × 5')});assert(won);
 await click('#modeBtn');await click('[data-act="mode:cs"]');await click('#start');assert(await p.evaluate(()=>jtSquadActive&&!jtDomActive&&goal===4&&time===90&&jtDomZones.length===0));
 console.log('PASS',label,JSON.stringify(result),'victory, cleanup, economy unchanged, ordinary 4v4 independent',errors);assert.deepEqual(errors,[]);await ctx.close();
}
}finally{await browser.close()}})().catch(e=>{console.error(e);process.exitCode=1});
