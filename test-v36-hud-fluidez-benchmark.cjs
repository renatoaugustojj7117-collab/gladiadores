'use strict';
const {chromium}=require('playwright-core'),bin=require('@sparticuz/chromium').default,assert=require('node:assert/strict'),{execFileSync}=require('node:child_process');
const base=execFileSync('unzip',['-p',process.env.JT_BASE_ZIP||'JAVALI_TECH_V35_PUBLICACAO_WEB (1).zip','v35-online/index.html'],{encoding:'utf8',maxBuffer:12e6});
const ends={paintSafe:'function prepActive',jtQuickResetMatch:'function jtQuickNextRound',jtQuickNextRound:'function jtQuickNotice',jtQuickPaint:'function paintRoundShop',paintRoundShop:'function jtBuyWeapon',jtDomHud:'function jtDomMap',jtSquadHud:'function jtSquadMap',jtTrainHud:'function jtTrainPanelToggle',jtTrainTick:'function jtTrainDraw',paintStanceButtons:'function toggleAutoRun',updateHUD:'function update(dt)'};
const src={};for(const [n,end] of Object.entries(ends)){let a=base.indexOf('function '+n+'('),b=base.indexOf(end,a+1);assert(a>=0&&b>a);src[n]=base.slice(a,b).trim()}
(async()=>{const b=await chromium.launch({executablePath:await bin.executablePath(),headless:true,args:[...bin.args,'--use-angle=swiftshader','--enable-unsafe-swiftshader']});try{for(const cfg of [{viewport:{width:1100,height:660},name:'pc'},{viewport:{width:844,height:390},hasTouch:true,isMobile:true,name:'touch'}]){const p=await b.newPage(cfg),errors=[];p.on('pageerror',e=>errors.push(e.message));for(const u of ['**/api/accounts','**/.netlify/functions/accounts'])await p.route(u,r=>r.fulfill({json:{user:{id:'qa-hud-'+cfg.name,name:'TesteHUD',owner:false}}}));await p.goto('http://127.0.0.1:18974/',{waitUntil:'domcontentloaded'});await p.waitForFunction(()=>document.getElementById('loadingScreen').hidden&&document.getElementById('accountGate').hidden);
const results=await p.evaluate(src=>{
 const names=Object.keys(src),original=Object.fromEntries(names.map(n=>[n,window[n]])),baseline=Object.fromEntries(names.map(n=>[n,window.eval('('+src[n]+')')]));
 const realUpdate=update;update=()=>{};render=()=>{};jtPerfSet(false);
 function choose(flag){for(const n of names)window[n]=(flag?original:baseline)[n];jtHudBatchEnabled=flag;jtRoundShopCacheKey='';jtHudDirty=false;jtHudBatch=false}
 function rng(seed){let n=seed>>>0;return()=>((n=Math.imul(n,1664525)+1013904223>>>0)/4294967296)}
 const oldRandom=Math.random;
 function prepare(scenario,flag){choose(flag);Math.random=rng(7);hasGame=false;matchEnded=false;showMenu();elapsed=0;const [map,phase,quality]=scenario.split('-');jtMaterialQuality=quality||'detail';if(map==='train')mode={type:'train',rounds:1};else if(map==='dom')mode={type:'dom',rounds:100};else {mode={type:'cs',rounds:4};jtSquadMapChoice=map}beginMatch();shopClosed=phase!=='shop';shieldLeft=phase==='shop'||phase==='closed'?15:0;safeElapsed=0;updateHUD();}
 const hudIds=['jtActionStatus','ps','bs','round','clock','hptext','hpfill','weaponName','ammo','reserve','gc','mc','killCount','aliveCount','medTouch','gel','w0','w1','w2','w3','w4','w5','w6','w7','roundShieldStatus','roundShop','roundCash','shopGelCount','jtShopTime','jtShopFeedback','jtShopTimerBar','jtQuickGrid','buyGel','safeStatus','notice','cross','hurt','damage','reloadStatus','jtTeamHUD','jtBlueCount','jtRedCount','jtBlueDots','jtRedDots','jtTrainHUD','jtTrainShots','jtTrainHits','jtTrainAccuracy','jtTrainBull','jtTrainDamage','jtChallengeBtn','jtDomHUD','run','pcRun','crouch','pcCrouch'];
 function snapshot(){return hudIds.map(id=>{const e=$(id);return [id,e.textContent,e.hidden,e.disabled??null,e.className,e.getAttribute('aria-pressed'),e.style.opacity,e.style.width,getComputedStyle(e).backgroundColor]})}
 function simstate(){const actors=jtSquadActive?[...jtSquadBlue,...jtSquadRed]:[player,bot];return {actors:actors.map(a=>[a.x,a.z,a.y,a.hp,a.angle,a.walk]),shieldLeft,time,score:[...score],ammo:[...ammo],reserve:[...reserve],gelCount,roundCash,state,weapon,shot:jtTrainActive?{...jtTrainStats}:null}}
 const out=[];
 for(const sc of ['terminal-shop-detail','terminal-closed-detail','terminal-combat-detail','terminal-combat-light','neon-combat-detail','train-combat-detail','dom-combat-detail']){
  prepare(sc,false);const snap0=snapshot();choose(true);updateHUD();const snap1=snapshot();
  // Hidden shop internals are intentionally not repainted until the panel opens.
  const diff=snap0.filter((a,i)=>JSON.stringify(a)!==JSON.stringify(snap1[i])); 
  const steady=[];
  for(const flag of [false,true,true,false]){prepare(sc,flag);const obs=new MutationObserver(()=>{});obs.observe($('hud'),{subtree:true,attributes:true,childList:true,characterData:true});for(let i=0;i<30;i++)updateHUD();obs.takeRecords();let t=performance.now();for(let i=0;i<300;i++)updateHUD();const ms=performance.now()-t,muts=obs.takeRecords().length;obs.disconnect();steady.push({flag,ms:+ms.toFixed(2),muts});}
  const simulation=[];
  for(const flag of [false,true,true,false]){prepare(sc,flag);update=realUpdate;let t=performance.now();for(let i=0;i<50&&state==='play';i++)jtStepHudFrame(.10);const ms=performance.now()-t,ss=simstate();update=()=>{};simulation.push({flag,ms:+ms.toFixed(2),ss})}
  out.push({sc,diff,steady,sim:simulation.map(({flag,ms})=>({flag,ms})),same:simulation.every(x=>JSON.stringify(x.ss)===JSON.stringify(simulation[0].ss)),states:simulation.map(x=>x.ss)});
 }
 choose(true);Math.random=oldRandom;return out;
},src);
for(const r of results){console.log(cfg.name,r.sc,JSON.stringify({steady:r.steady,sim:r.sim,same:r.same,diff:r.diff.map(x=>x[0])}));assert(r.same,'simulation changed '+r.sc);assert.equal(r.diff.length,0,'HUD parity '+r.sc+' '+JSON.stringify(r.diff));assert(r.steady.filter(x=>x.flag).every(x=>x.muts<=Math.max(...r.steady.filter(x=>!x.flag).map(x=>x.muts))));}assert.deepEqual(errors,[]);await p.close();}
}finally{await b.close()}})().catch(e=>{console.error(e);process.exitCode=1});
