'use strict';
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
function jtAimCorrection(error,dt,aiming){
 if(!Number.isFinite(error)||!Number.isFinite(dt)||dt<=0)return 0;
 dt=Math.min(dt,.05);
 const blend=1-Math.exp(-dt*(aiming?13:17)),limit=dt*(aiming?1.3:1.85);
 return Math.max(-limit,Math.min(limit,error*blend));
}
function jtSkinRound(len,key,detail){
 len=Math.max(1,len);
 if(key==='cabeca')return detail?(1+.55*(len-1))/len:1/len;
 return .80+.20/len;
}
function jtInsetSkinUV(uv,original,k,w,h){
 const f=Math.floor(k/32)*4,face=original.slice(f,f+4),q=uv[k];
 if(face.length!==4)return q;
 const loX=Math.min(...face.map(v=>v[0])),hiX=Math.max(...face.map(v=>v[0])),loY=Math.min(...face.map(v=>v[1])),hiY=Math.max(...face.map(v=>v[1]));
 const inset=(v,lo,hi,size)=>Math.max(lo+.5/size,Math.min(hi-.5/size,v));
 return [inset(q[0],loX,hiX,w),inset(q[1],loY,hiY,h)];
}
function replace(s,a,b){assert.equal(s.split(a).length,2,'Unexpected base: '+a.slice(0,110));return s.replace(a,b);}
function patchHTML(s){
 s=replace(s,'function aimTarget(){',jtAimCorrection.toString()+'\nfunction aimTarget(){');
 s=replace(s,'if(dist>42||dist<.1)return null;','if(dist>Math.min(42,weapons[weapon].range)||dist<.1)return null;');
 s=replace(s,'if(angle>(aiming?.065:.105)||obstacleRay(cam,d)<len-.28)return null;','if(angle>(aiming?.105:.145)||obstacleRay(cam,d)<len-.28)return null;const muzzle=gunPose(player,false).muzzle,md=sub(target,muzzle);if(!clearLine(muzzle,target)||Math.hypot(...md)>weapons[weapon].range)return null;');
 const old='function assistAim(dt){if(!combatPrefs.assist||!fireHeld||reloadT>0)return;const target=aimTarget();if(!target)return;const hit=brActive?brRay(cam,dir):targetRay(cam,dir,bot);if(Number.isFinite(hit.t)&&hit.t<obstacleRay(cam,dir))return;const d=target.d,desired=Math.atan2(d[0],d[2]),dy=Math.atan2(Math.sin(desired-yaw),Math.cos(desired-yaw)),dp=Math.asin(clamp(d[1],-1,1))-pitch,blend=Math.min(.3,dt*8);yaw+=dy*blend;pitch=clamp(pitch+dp*blend,-.75,.65);player.angle=yaw;}';
 const next='function assistAim(dt){if(!combatPrefs.assist||(!fireHeld&&!aiming)||reloadT>0||player.hp<=0||player.emoteT>0||prepActive())return;const target=aimTarget();if(!target)return;const d=target.d,desired=Math.atan2(d[0],d[2]),dy=Math.atan2(Math.sin(desired-yaw),Math.cos(desired-yaw)),dp=Math.asin(clamp(d[1],-1,1))-pitch;yaw+=jtAimCorrection(dy,dt,aiming);pitch=clamp(pitch+jtAimCorrection(dp,dt,aiming),-.75,.65);player.angle=yaw;}';
 s=replace(s,old,next);
 s=replace(s,'function jtHumanShape(q,key,detail=false){',jtSkinRound.toString()+'\n'+jtInsetSkinUV.toString()+'\nfunction jtHumanShape(q,key,detail=false){');
 s=replace(s,"const round=detail?1:key==='cabeca'?1/len:.80+.20/len;","const round=jtSkinRound(len,key,detail);");
 const uv="const coords=derived&&!name.endsWith('_detail')?uv.map((q,k)=>{const f=Math.floor(k/4)*4,cx=(uv[f][0]+uv[f+1][0]+uv[f+2][0]+uv[f+3][0])/4,cy=(uv[f][1]+uv[f+1][1]+uv[f+2][1]+uv[f+3][1])/4;return [q[0]+(q[0]<cx?.5:-.5)/skinImage.naturalWidth,q[1]+(q[1]<cy?.5:-.5)/skinImage.naturalHeight];}):uv;";
 s=replace(s,uv,"const coords=derived&&!name.endsWith('_detail')?uv.map((q,k)=>jtInsetSkinUV(uv,sourceMesh[1][2],k,skinImage.naturalWidth,skinImage.naturalHeight)):uv;");
 // All attached details follow the same whole-body sprint lean, preventing seams at shoulders and hips.
 s=replace(s,"if(key==='torso'||key==='cabeca')lean=(sprint?.13:.045)*pace*(1-crouch);","lean=(sprint?.13:.045)*pace*(1-crouch);");
 return s;
}
function patchOnline(s){return replace(s,'if(!prepActive()){stepFreeLook(dt);if(fireHeld)shoot()}','if(!prepActive()){stepFreeLook(dt);if(remoteTarget&&performance.now()-lastOK<350)assistAim(dt);if(fireHeld)shoot()}');}
function tests(){
 for(const ads of [true,false])for(const e of [-.14,-.05,.05,.14]){
  let v=e;for(let i=0;i<60;i++){const step=jtAimCorrection(v,1/60,ads);assert(Math.abs(step)<=Math.abs(v));v-=step;}assert(Math.abs(v)<.0001);
 }
 assert.equal(jtAimCorrection(NaN,.02,false),0);
 assert.equal(jtAimCorrection(.1,0,false),0);
 assert.equal(jtSkinRound(1,'cabeca',true),1);
 assert(jtSkinRound(1.6,'cabeca',true)>jtSkinRound(1.6,'cabeca',false));
 assert(jtSkinRound(1.6,'torso',true)===jtSkinRound(1.6,'torso',false));
 const original=[[0,0],[1,0],[1,1],[0,1]],uv=Array(32).fill([.5,.25]);uv[0]=[0,0];
 assert.deepEqual(jtInsetSkinUV(uv,original,0,100,100),[.005,.005]);
 assert.deepEqual(jtInsetSkinUV(uv,original,1,100,100),[.5,.25]);
 console.log('PASS: bounded aim tracking, skin fit and texture seam checks');
}
tests();
if(process.argv.includes('--apply')){
 const h='v35-online/index.html',o='v35-online/online.js';
 const html=patchHTML(fs.readFileSync(h,'utf8')),online=patchOnline(fs.readFileSync(o,'utf8'));
 for(const m of html.matchAll(/<script(?:\s[^>]*)?>([\s\S]*?)<\/script>/gi))if(m[1].trim())new vm.Script(m[1]);
 new vm.Script(online);
 fs.writeFileSync(h,html);fs.writeFileSync(o,online);
 console.log('PASS: offline and online integration, inline scripts parse');
}
