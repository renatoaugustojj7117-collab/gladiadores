'use strict';const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');const file=process.argv[2]||'v35-online/index.html';let s=fs.readFileSync(file,'utf8');
function one(a,b){assert.equal(s.split(a).length,2,'anchor '+a.slice(0,120));s=s.replace(a,b)}
const aside=s.match(/<aside id="lobbyMusicDock"[\s\S]*?<\/aside>/);assert(aside);one(aside[0],'');
const musicStart=s.indexOf('let lobbyMusicPrefs='),musicEnd=s.indexOf('\n\n',s.indexOf('function initMusicSettings()',musicStart));assert(musicStart>=0&&musicEnd>musicStart);s=s.slice(0,musicStart)+'function musicSync(){}\nfunction initMusicSettings(){}'+s.slice(musicEnd);
one("+line('MÚSICA DO LOBBY','<input id=\"musicEnabledUi\" type=\"checkbox\">')+line('VOLUME DA MÚSICA','<input id=\"musicVolumeUi\" type=\"range\" min=\"0\" max=\"100\"><span id=\"musicVolumeLabel\">35%</span>')",'');
assert(!s.includes('https://www.youtube.com/iframe_api')&&!s.includes('Uemq5pUkC_g'));
const feet=`
let jtFootMeshList=null;
function jtFootMeshes(){if(jtFootMeshList)return jtFootMeshList;const out=[];
 for(const [key,side] of [['perna_direita',-1],['perna_esquerda',1]]){
  const src=modelParts.find(m=>m[0]===key),uv=src[1][2].slice(0,4),u0=Math.min(...uv.map(v=>v[0])),u1=Math.max(...uv.map(v=>v[0])),v0=Math.min(...uv.map(v=>v[1])),v1=Math.max(...uv.map(v=>v[1])),tex=(sole,i)=>[u0+(u1-u0)*(.28+((i%3)*.18)),v1-(v1-v0)*(sole?.022:.095)];
  const cx=side*.125,pts=[],normals=[],uvs=[],idx=[],N=12;
  // True rounded shoe: separate heel, broad forefoot, instep and ankle. Toe protrudes ahead of the shin.
  const rings=[{y:.006,x:.095,z:.176,off:.093},{y:.035,x:.106,z:.187,off:.095},{y:.091,x:.103,z:.177,off:.088},{y:.132,x:.076,z:.116,off:.026},{y:.172,x:.061,z:.073,off:.008}];
  for(let j=0;j<rings.length;j++){const p=rings[j];for(let i=0;i<N;i++){const t=i*2*Math.PI/N,xx=Math.cos(t),zz=Math.sin(t);pts.push([cx+xx*p.x,p.y,p.off+zz*p.z]);normals.push(norm([xx,j===0?-.55:j===4?.65:.12,zz]));uvs.push(tex(j<2,i));}}
  for(let j=0;j<rings.length-1;j++)for(let i=0;i<N;i++){const a=j*N+i,b=j*N+(i+1)%N,c=(j+1)*N+(i+1)%N,d=(j+1)*N+i;idx.push(a,b,c,a,c,d);}
  for(const j of [0,rings.length-1]){const p=rings[j],center=pts.length;pts.push([cx,p.y,p.off]);normals.push([0,j===0?-1:1,0]);uvs.push(tex(j===0,1));for(let i=0;i<N;i++){const a=j*N+i,b=j*N+(i+1)%N;if(j===0)idx.push(center,a,b);else idx.push(center,b,a);}}
  out.push([key+'_foot',[pts,normals,uvs],idx]);
 }jtFootMeshList=out;return out;}
function jtLobbyGunPose(a){
 const id=0,r=a.angle,grip=avatarLocal(a,.20,1.12,.31),yaw=r-.72,pitch=-.32,f=[Math.sin(yaw)*Math.cos(pitch),Math.sin(pitch),Math.cos(yaw)*Math.cos(pitch)],right=norm(cross([0,1,0],f)),up=cross(f,right),length=weapons[id].length,at=(x,y,z)=>add(grip,add(mul(right,x),add(mul(up,y),mul(f,z))));return {id,grip,f,right,up,at,length,muzzle:at(0,.085,length)};
}
`;
one('function jtHumanMesh(mesh,high=true){',feet+'\nfunction jtHumanMesh(mesh,high=true){');
one("if(name.endsWith('_detail'))return mesh;","if(name.endsWith('_detail')||name.endsWith('_foot'))return mesh;");
one("const out=(skinDetails[id]||[]).map(([part,c,size,uv])=>","const out=(skinDetails[id]||[]).filter(([part,c])=>!part.startsWith('perna')||c[1]>.19).map(([part,c,size,uv])=>");
one("for(const sourceMesh of (derived?modelParts.slice(0,6).concat(detailMeshes(skinId)):modelParts))","for(const sourceMesh of (derived?modelParts.slice(0,6).concat(detailMeshes(skinId),jtFootMeshes()):modelParts.concat(jtFootMeshes())))");
one("let key=name.replace('_camada2','').replace('_detail',''),p=piv[key]||[0,0,0],angle=0;","const isFoot=name.endsWith('_foot');let key=name.replace('_camada2','').replace('_detail','').replace('_foot',''),p=piv[key]||[0,0,0],angle=0;");
one("const human=q=>{let v=jtShapeByVertex.get(q);","const human=q=>{if(isFoot)return q;let v=jtShapeByVertex.get(q);");
one("base=jtRoundedNormal(n,q,key,name.endsWith(\"_detail\"));","base=isFoot?n:jtRoundedNormal(n,q,key,name.endsWith(\"_detail\"));");
one("const coords=derived&&!name.endsWith('_detail')?","const coords=derived&&!name.endsWith('_detail')&&!isFoot?");
one("g=gunPose(a,isBot),air=a.y>(a.ground||0)+.04,dead=a.hp<=0;","g=a===hero?jtLobbyGunPose(a):gunPose(a,isBot),air=a.y>(a.ground||0)+.04,dead=a.hp<=0;");
one("const gripAttached=arm&&a!==hero&&!dead&&!(a.emoteT>0);","const gripAttached=arm&&!dead&&!(a.emoteT>0);");
one("if(a!==hero&&!(a.emoteT>0.05)&&(!brActive||(a===player?!brLanding&&roundOwned[weapon]:a.arm!=null&&!a.airPhase)))drawHeldGun(g);","if(!(a.emoteT>0.05)&&(a===hero||!brActive||(a===player?!brLanding&&roundOwned[weapon]:a.arm!=null&&!a.airPhase)))drawHeldGun(g);");
// Make the head/hips less toy-like: slightly improve stature and reduce square shoulder bulk.
one("[.79,.290,.163],[.91,.290,.148],[1,.172,.113]","[.79,.283,.163],[.91,.270,.148],[1,.172,.113]");
one("[.86,.124,.107],[1,.094,.086]","[.86,.112,.104],[1,.094,.086]");
one("const shoulder=avatarLocal(a,side*.357,1.45+bodyBob(a),0);","const shoulder=avatarLocal(a,side*.342,1.45+bodyBob(a),0);");
one("hero.angle=heroAngle+Math.sin(elapsed*.65)*.04;drawLobbyPlatform();","hero.angle=heroAngle+Math.sin(elapsed*.65)*.04;hero.y=.008*(1+Math.sin(elapsed*1.8));drawLobbyPlatform();");
for(const m of s.matchAll(/<script(?:\s[^>]*)?>([\s\S]*?)<\/script>/gi))if(m[1].trim())new vm.Script(m[1]);fs.writeFileSync(file,s);console.log('PASS: separate animated shoes, lobby pose, music widget and playback removed');
