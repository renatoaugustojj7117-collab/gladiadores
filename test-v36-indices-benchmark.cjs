const {chromium}=require('playwright-core'),bin=require('@sparticuz/chromium').default,assert=require('node:assert/strict');
const url='http://127.0.0.1:18974/';
(async()=>{const b=await chromium.launch({executablePath:await bin.executablePath(),headless:true,args:[...bin.args,'--use-angle=swiftshader','--enable-unsafe-swiftshader']});try{
for(const config of [{viewport:{width:1100,height:660},name:'pc'},{viewport:{width:844,height:390},isMobile:true,hasTouch:true,name:'touch'}]){
 const c=await b.newContext(config),p=await c.newPage(),errors=[];p.on('pageerror',e=>errors.push(e.message));for(const a of ['**/api/accounts','**/.netlify/functions/accounts'])await p.route(a,r=>r.fulfill({json:{user:{id:'qa-perf-'+config.name,name:'TesteFPS',owner:false}}}));await p.goto(url,{waitUntil:'domcontentloaded'});await p.waitForFunction(()=>document.getElementById('loadingScreen').hidden&&document.getElementById('accountGate').hidden);await p.waitForFunction(()=>characterTexture('classic')!==modelImage);
 // Freeze gameplay solely in this deterministic benchmark; all visual calls still happen on normal RAF.
 await p.evaluate(()=>{jtPerfSet(false);window.__originalUpdate=update;update=()=>{};});
 for(const scenario of ['lobby','ferro','neon','terminal']){
  if(scenario!=='lobby'){
   await p.evaluate(map=>{hasGame=false;matchEnded=false;showMenu();if(map==='ferro'){mode={type:'classic',rounds:5};beginMatch();}else{mode={type:'cs',rounds:3};jtSquadMapChoice=map;beginMatch();} },scenario);
   await p.waitForFunction(()=>state==='play');await p.evaluate(()=>{shopClosed=true;updateHUD()});
  }
  const metrics=await p.evaluate(async({scenario})=>{
   const max=(arr)=>Math.max(...arr),q=(arr,k)=>+arr.slice().sort((a,b)=>a-b)[Math.min(arr.length-1,Math.floor(arr.length*k))].toFixed(2);
   const original=render;
   // Same scene and dimensions; compare buffer contents before and after in the same task.
   const capture=(flag)=>{jtIndexedEnabled=flag;original();const a=new Uint8Array(cv.width*cv.height*4);gl.readPixels(0,0,cv.width,cv.height,gl.RGBA,gl.UNSIGNED_BYTE,a);return {a,n:jtIndexedLast.vertices,e:gl.getError()};};
   while(gl.getError()!==gl.NO_ERROR){} const base=capture(false),next=capture(true),w=cv.width,h=cv.height;let diff=0,large=0,abs=0,high=0;
   for(let i=0;i<base.a.length;i+=4){let d=Math.max(Math.abs(base.a[i]-next.a[i]),Math.abs(base.a[i+1]-next.a[i+1]),Math.abs(base.a[i+2]-next.a[i+2]));if(d>0)diff++;if(d>8)large++;abs+=d;high=Math.max(high,d);}
   const batches=[];
   for(const enabled of [false,true,true,false]){
    jtIndexedEnabled=enabled;await new Promise(r=>setTimeout(r,150));const cpu=[],frame=[];let last=performance.now(),count=0,n=0;
    await new Promise(resolve=>{render=function(){const st=performance.now();original();const elapsed=performance.now()-st,delta=st-last;last=st;n=jtIndexedLast.vertices;if(count++>=4){cpu.push(elapsed);frame.push(delta)}if(cpu.length>=20){render=original;resolve()}}});
    batches.push({enabled,drawn:n,cpuP50:q(cpu,.5),cpuP90:q(cpu,.9),frameP50:q(frame,.5),frameP90:q(frame,.9)});
   }
   jtIndexedEnabled=true;return {scenario,w,h,vertices:next.n,legacyVertices:base.n,errors:[base.e,next.e],pixelDiffPct:diff/(w*h)*100,largeDiffPct:large/(w*h)*100,meanAbs:abs/(w*h),maxDiff:high,batches};
  },{scenario});
  console.log(config.name,JSON.stringify(metrics));assert(metrics.vertices<metrics.legacyVertices,'index reduction');assert.deepEqual(metrics.errors,[0,0]);assert(metrics.pixelDiffPct===0,'visible difference '+metrics.largeDiffPct);if(scenario==='neon'||scenario==='ferro')await p.screenshot({path:'/tmp/jt-indices-'+config.name+'-'+scenario+'.png'});
 }
 assert.deepEqual(errors,[]);await c.close();
}
}finally{await b.close()}})().catch(e=>{console.error(e);process.exitCode=1});
