const assert=require('node:assert/strict'),{chromium}=require('playwright-core'),bin=require('@sparticuz/chromium').default,fs=require('node:fs');
(async()=>{const b=await chromium.launch({executablePath:await bin.executablePath(),headless:true,args:[...bin.args,'--use-angle=swiftshader','--enable-unsafe-swiftshader']});try{
for(const touch of [false,true]){const k=touch?'touch':'pc';for(const port of [18975,18974]){const label=port===18975?'before':'after',ctx=await b.newContext({viewport:touch?{width:844,height:390}:{width:1280,height:720},hasTouch:touch,isMobile:touch}),p=await ctx.newPage(),err=[];p.on('pageerror',e=>err.push(e.message));for(const u of ['**/api/accounts','**/.netlify/functions/accounts'])await p.route(u,r=>r.fulfill({json:{user:{id:'qa-model-'+k,name:'TesteVisual',owner:false}}}));await p.goto('http://127.0.0.1:'+port+'/',{waitUntil:'domcontentloaded'});await p.waitForFunction(()=>document.getElementById('loadingScreen').hidden&&document.getElementById('accountGate').hidden);await p.waitForFunction(()=>characterTexture('classic')!==modelImage);await p.evaluate(()=>{jtPerfSet(false);heroAngle=0;update=()=>{};elapsed=0;});await p.screenshot({path:'/tmp/visual-'+label+'-'+k+'-lobby.png'});
const original=await p.evaluate(()=>JSON.stringify(profile));
const data=await p.evaluate(async after=>{
 const ids=['classic','jt_mare_de_aco','jt_rota_solar','jt_pulso_jade','jt_magenta_77','jt_vertice_artico','jt_asfalto_09','ravena','ciborgue'];for(const id of ids)characterTexture(id);
 const ready=()=>ids.every(id=>characterTexture(id)!==modelImage);for(let i=0;i<50&&!ready();i++)await new Promise(r=>setTimeout(r,50));
 const results=[];for(const id of ids){const old=profile.skin;profile.skin=id;heroAngle=0;hero.angle=0;jtLobbyRelaxed=true;render();cam=[0,1.12,2.30];dir=norm(sub([0,.98,0],cam));gl.clearColor(.12,.18,.24,1);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);gl.uniformMatrix4fv(U.vp,false,matmul(proj(1.12,cv.width/cv.height),view(cam,dir)));character(hero,false);results.push({type:'skin',id,png:cv.toDataURL('image/png')});profile.skin=old;}
 jtLobbyRelaxed=false;mode={type:'cs',rounds:4};beginMatch();mode.type='room';shieldLeft=0;shopClosed=true;player.x=0;player.z=0;player.angle=0;bot.x=0;bot.z=4;camera();const old=profile.skin;profile.skin='classic';const numbers=[];
 for(let id=0;id<8;id++){weapon=id;for(const pose of ['stand','run','jump','crouch']){
  Object.assign(player,{x:0,z:0,angle:0,y:pose==='jump'?.65:0,ground:0,pace:pose==='run'?1:0,walk:1.12,run:pose==='run',crouch:pose==='crouch'?1:0,jtGaitBlend:pose==='run'?1:0});aiming=false;fireHeld=false;player.emoteT=0;
  camera();const g=gunPose(player,false),run=jtSprintCarry(player,g,jtGaitFrame(player)),h=jtGripArm(player,run,1,[.375,.79,0],null);numbers.push({id,pose,grip:Math.hypot(...sub(h,run.grip)),finite:[...h,...g.muzzle].every(Number.isFinite)});
  render();cam=[1.68,1.48,2.70];dir=norm(sub([0,1.1+player.y,0],cam));gl.clearColor(.12,.18,.24,1);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);gl.uniformMatrix4fv(U.vp,false,matmul(proj(1.12,cv.width/cv.height),view(cam,dir)));character(player,false);results.push({type:'pose',id,pose,png:cv.toDataURL('image/png')});
 }}
 profile.skin=old;
 let meshes=[];if(after){for(let id=0;id<8;id++)for(const detail of [false,true]){const m=jtHeldMesh(id,detail);meshes.push({id,detail,verts:m.verts,draws:m.ranges.length});assertFinite(m.verts);}}
 function assertFinite(x){if(!Number.isFinite(x)||x<=0)throw Error('invalid mesh');}
 const error=gl.getError();return {results,numbers,meshes,error};
},label==='after');
for(const r of data.results){if(k==='pc'||(r.type==='skin'&&r.id==='classic')||(r.type==='pose'&&r.pose==='stand'))fs.writeFileSync('/tmp/visual-'+label+'-'+k+'-'+r.type+'-'+r.id+(r.pose?'-'+r.pose:'')+'.png',Buffer.from(r.png.split(',')[1],'base64'));}
assert(data.numbers.every(r=>r.finite&&r.grip<.16));console.log('GL',label,k,data.error);assert.equal(await p.evaluate(()=>JSON.stringify(profile)),original);assert.deepEqual(err,[]);console.log('PASS',label,k,data.results.length,'poses/skins',JSON.stringify(data.meshes));await ctx.close();
}}}finally{await b.close()}})().catch(e=>{console.error(e);process.exitCode=1});
