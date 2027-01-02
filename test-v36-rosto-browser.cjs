const assert=require('node:assert/strict'),{chromium}=require('playwright-core'),bin=require('@sparticuz/chromium').default;
const origin=process.env.JT_TEST_ORIGIN||'http://127.0.0.1:18974',label=process.env.JT_LABEL||'after';
(async()=>{const b=await chromium.launch({executablePath:await bin.executablePath(),headless:true,args:[...bin.args,'--use-angle=swiftshader','--enable-unsafe-swiftshader'],...(process.env.JT_TEST_ORIGIN&&process.env.HTTPS_PROXY?{proxy:{server:process.env.HTTPS_PROXY}}:{})});
try{for(const touch of [false,true]){const k=touch?'touch':'pc',c=await b.newContext({viewport:touch?{width:844,height:390}:{width:1280,height:720},hasTouch:touch,isMobile:touch,ignoreHTTPSErrors:!!process.env.JT_TEST_ORIGIN}),p=await c.newPage(),errors=[];p.on('pageerror',e=>errors.push(e.message));for(const u of ['**/api/accounts','**/.netlify/functions/accounts'])await p.route(u,r=>r.fulfill({json:{user:{id:'qa-face-'+k,name:'TesteVisual',owner:false}}}));await p.goto(origin+'/?v=rosto-test',{waitUntil:'domcontentloaded',timeout:90000});await p.waitForFunction(()=>document.getElementById('loadingScreen').hidden&&document.getElementById('accountGate').hidden);await p.waitForFunction(()=>characterTexture('classic')!==modelImage);await p.evaluate(()=>{jtPerfSet(false);heroAngle=0});await p.screenshot({path:'/tmp/rosto-'+label+'-'+k+'-lobby.png'});
const initial=await p.evaluate(()=>JSON.stringify(profile));
if(label!=='before'){
 const geometry=await p.evaluate(()=>['classic',...jtNewCollection.map(s=>s.id),'jt_eclipse','ravena','ciborgue'].map((id,i)=>{const hi=jtBareHeadMeshes(id,true),lo=jtBareHeadMeshes(id,false);return {id,hi:hi.length,lo:lo.length,ok:hi.every(([, [p,n,u],idx])=>p.length===n.length&&p.length===u.length&&p.flat().concat(n.flat(),u.flat()).every(Number.isFinite)&&idx.every(k=>k>=0&&k<p.length)&&Math.max(...p.map(v=>v[1]))<1.95)}}));
 assert(geometry.slice(0,7).every(x=>x.hi===3&&x.lo===0&&x.ok));assert(geometry.slice(7).every(x=>x.hi===0&&x.lo===0));
}

// Freeze the simulation, then take an explicit close view of the head at equal scale.
await p.evaluate(()=>{update=()=>{};elapsed=0;});
for(const id of ['classic','jt_mare_de_aco','jt_magenta_77','jt_vertice_artico','jt_asfalto_09','jt_rota_solar','jt_pulso_jade','jt_eclipse','ravena','ciborgue']){
 await p.evaluate(id=>{jtPreviewId=id;characterTexture(id)},id);
 await p.waitForFunction(id=>characterTexture(id)!==modelImage,id,{timeout:12000}).catch(()=>{});
 for(const [side,angle] of [['front',0],['profile',Math.PI/2],['back',Math.PI]]){const png=await p.evaluate(angle=>{
  jtPreviewAngle=angle;render();cam=[0,1.77,.94];dir=norm(sub([0,1.74,0],cam));gl.clearColor(.12,.18,.24,1);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);hero.angle=angle;character(hero,false);if(fallback)throw Error('requires GL');return cv.toDataURL('image/png')
 },angle);require('node:fs').writeFileSync('/tmp/rosto-'+label+'-'+k+'-'+id+'-'+side+'.png',Buffer.from(png.split(',')[1],'base64'));}
}
await p.evaluate(()=>{jtPreviewId=null;hero.angle=0;heroAngle=0;render()});assert.equal(await p.evaluate(()=>JSON.stringify(profile)),initial);assert.deepEqual(errors,[]);
await c.close();console.log('PASS',label,k,'10 representative heads front/profile/back, lobby and profile unchanged');
}}finally{await b.close()}})().catch(e=>{console.error(e);process.exitCode=1});
