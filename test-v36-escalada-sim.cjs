const {chromium}=require('playwright-core'),bin=require('@sparticuz/chromium').default,assert=require('node:assert/strict');
(async()=>{const b=await chromium.launch({executablePath:await bin.executablePath(),headless:true,args:[...bin.args,'--use-angle=swiftshader','--enable-unsafe-swiftshader']});try{
for(const touch of [false,true]){const ctx=await b.newContext({viewport:touch?{width:844,height:390}:{width:1280,height:720},hasTouch:touch,isMobile:touch}),p=await ctx.newPage(),err=[];p.on('pageerror',e=>err.push(e.message));for(const u of ['**/api/accounts','**/.netlify/functions/accounts'])await p.route(u,r=>r.fulfill({json:{user:{id:'qa-esc-sim',name:'Teste',owner:false}}}));await p.goto('http://127.0.0.1:18974/',{waitUntil:'domcontentloaded'});await p.waitForFunction(()=>document.getElementById('loadingScreen').hidden&&document.getElementById('accountGate').hidden);
const result=await p.evaluate(()=>{
 const init=JSON.stringify(profile),original=update,oldRandom=Math.random,rows=[];update=()=>{};
 function advance(seed){let s=seed>>>0;Math.random=()=>{s=(1664525*s+1013904223)>>>0;return s/4294967296;};}
 try{for(const seed of [23,51,107]){advance(seed);mode={type:'esc',rounds:8};beginMatch();let maxBot=0,last=[...score],minDist=Infinity,shots=0,resets=0,origAmmo=jtEscBotAmmo,botStages=new Set(),minHP=200;const t0=performance.now();for(let i=0;i<7000&&jtEscActive;i++){original(.05);if(!jtEscActive)break;if(state==='play'&&!prepActive()){botStages.add(bot.arm);minDist=Math.min(minDist,Math.hypot(bot.x-player.x,bot.z-player.z));minHP=Math.min(minHP,player.hp);if(jtEscBotAmmo<origAmmo)shots++;origAmmo=jtEscBotAmmo;}if(score[1]>last[1])maxBot=score[1];if(score[0]!==0)throw Error('idle player awarded a stage');last=[...score];resets=Math.max(resets,jtEscTurns)}
 rows.push({seed,minDist,minHP,shots,maxBot,botStages:[...botStages],resets,result:$('endtext').textContent,cpuMs:performance.now()-t0,clean:!jtEscActive&&state==='menu'});}
 }finally{Math.random=oldRandom;update=original}
 return {rows,profile:JSON.stringify(profile)===init};
});
console.log(touch?'touch':'pc',JSON.stringify(result));assert(result.profile);assert(result.rows.every(r=>r.clean&&r.shots>0&&r.minHP<200&&r.maxBot>0&&r.botStages.length>1),'bot makes real progress in all three seeded matches');
await ctx.close();
}}finally{await b.close()}})().catch(e=>{console.error(e);process.exitCode=1});
