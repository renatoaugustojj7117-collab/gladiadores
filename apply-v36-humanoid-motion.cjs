'use strict';
// Original lightweight humanoid mesh and procedural animation; no imported game assets.
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
function jtHumanMesh(mesh){
 const [name,[ps,ns,uv],idx]=mesh;
 if(name.endsWith('_detail'))return mesh;
 const pp=[],nn=[],tt=[],ii=[],mix=(a,b,t)=>a.map((x,k)=>x+(b[k]-x)*t);
 const sample=(a,b,c,d,u,v)=>mix(mix(a,b,u),mix(d,c,u),v);
 // Keep original atlas and face winding. Subdivide before deformation for rounded joints.
 for(let f=0;f<ps.length;f+=4){
  for(let y=0;y<4;y++)for(let x=0;x<2;x++){
   const start=pp.length;
   for(const [u,v] of [[x/2,y/4],[(x+1)/2,y/4],[(x+1)/2,(y+1)/4],[x/2,(y+1)/4]]){
    pp.push(sample(...ps.slice(f,f+4),u,v));nn.push(ns[f]);tt.push(sample(...uv.slice(f,f+4),u,v));
   }
   ii.push(start,start+1,start+2,start,start+2,start+3);
  }
 }
 return [name,[pp,nn,tt],ii];
}
function jtHumanShape(q,key,detail=false){
 let [x,y,z]=q;const side=key.endsWith('direito')||key.endsWith('direita')?-1:1;
 let cx=0,cy=1.125,rx=.25,ry=.375,rz=.125;
 if(key==='cabeca'){cy=1.75;ry=.25;rz=.25;}
 else if(key.startsWith('braco')){cx=side*.375;rx=.125;}
 else if(key.startsWith('perna')){cx=side*.125;cy=.375;rx=.125;}
 else if(key!=='torso')return q.slice();
 const nx=(x-cx)/rx,ny=(y-cy)/ry,nz=z/rz;
 const len=Math.max(1,Math.hypot(nx,ny,nz));
 const round=detail?1:key==='cabeca'?1/len:.80+.20/len;
 x=cx+(x-cx)*round;y=cy+(y-cy)*round;z*=round;
 if(key==='cabeca'){x*=.70;z*=.78;y=1.5+(y-1.5)*.90;}
 else if(key==='torso'){x*=.76+.24*Math.max(0,Math.min(1,(y-.75)/.75));z*=1.18;}
 else if(key.startsWith('braco')){x=cx+(x-cx)*.79;z*=.78;}
 else if(key.startsWith('perna')){const taper=.78+.16*Math.max(0,Math.min(1,y/.75));x=cx+(x-cx)*taper;z*=taper;}
 return [x,y,z];
}
function jtMotionPose(a,key,air,crouch,sprint){
 const side=key.endsWith('direito')||key.endsWith('direita')?-1:1;
 const phase=(Number.isFinite(a.walk)?a.walk:0)+(side===1?Math.PI:0);
 const pace=Math.max(0,Math.min(1,Number.isFinite(a.pace)?a.pace:0));
 const leg=key.startsWith('perna'),arm=key.startsWith('braco');
 let bend=0,hinge=0,lean=0;
 if(!a.emoteT&&!a.dead){
  if(leg){hinge=.375;bend=(air?(side===1?.72:.40):Math.max(0,Math.sin(phase))*pace*(sprint?.94:.52))*(1-crouch);}
  if(arm&&side===-1&&sprint){hinge=1.08;bend=-.58*pace;}
  if(key==='torso'||key==='cabeca')lean=(sprint?.13:.045)*pace*(1-crouch);
 }
 return {bend,hinge,lean};
}
function jtFlex(q,pose){
 if(!pose.bend||q[1]>=pose.hinge)return q.slice();
 const t=Math.min(1,(pose.hinge-q[1])/.09),a=pose.bend*t,y=q[1]-pose.hinge,z=q[2];
 return [q[0],pose.hinge+y*Math.cos(a)-z*Math.sin(a),y*Math.sin(a)+z*Math.cos(a)];
}
function patch(s){
 function replace(a,b){assert.equal(s.split(a).length,2,'Unexpected source: '+a.slice(0,100));s=s.replace(a,b);}
 if(s.includes('function jtHumanMesh('))return s;
 replace('function newCharacter(a,isBot){',[jtHumanMesh,jtHumanShape,jtMotionPose,jtFlex].map(f=>f.toString()).join('\n')+'\nconst jtHumanMeshCache=new WeakMap();\nfunction newCharacter(a,isBot){');
 replace('for(const mesh of (derived?modelParts.slice(0,6).concat(detailMeshes(skinId)):modelParts)){','for(const sourceMesh of (derived?modelParts.slice(0,6).concat(detailMeshes(skinId)):modelParts)){let mesh=jtHumanMeshCache.get(sourceMesh);if(!mesh){mesh=jtHumanMesh(sourceMesh);jtHumanMeshCache.set(sourceMesh,mesh);}');
 replace('const transform=q=>{let v=add(rz(rotate(sub(shape(q),p),angle*(leg?1-crouch:1))),p);','const sprint=a.run&&(a!==player||(!aiming&&!fireHeld))&&!(a.flashUntil>elapsed),motion=jtMotionPose({...a,dead},key,air,crouch,sprint);if(a===hero){motion.bend=0;motion.lean=0;}const human=q=>jtHumanShape(shape(q),key,name.endsWith("_detail"));const transform=q=>{let v=add(rz(rotate(sub(jtFlex(human(q),motion),p),angle*(leg?1-crouch:1))),p);');
 replace('v[1]+=bob;if(dead)v=rotate(v,Math.PI/2);','if(motion.lean){v=add(rotate(sub(v,[0,.75,0]),motion.lean),[0,.75,0]);}v[1]+=bob;if(dead)v=rotate(v,Math.PI/2);');
 replace('const normal=(n,q)=>{let v=rz(rotate(n,angle*(leg?1-crouch:1)));','const normal=(n,q)=>{let base=n;if(!name.endsWith("_detail")&&key==="cabeca"){const h=human(q);base=norm([h[0]/.175,(h[1]-1.725)/.225,h[2]/.195]);}let bend=q[1]<motion.hinge?motion.bend*Math.min(1,(motion.hinge-q[1])/.09):0;let v=rz(rotate(base,angle*(leg?1-crouch:1)+bend+motion.lean));');
 // Existing crouch mesh remains in use, plus subdivisions at knees and elbows for running.
 return s;
}
function test(){
 const head=jtHumanShape([.25,1.75,.25],'cabeca'),corner=jtHumanShape([.25,2,.25],'cabeca');
 assert(head[0]<.18&&head[2]<.20);assert(corner.every(Number.isFinite));
 const a={walk:Math.PI/2,pace:1,run:true,emoteT:0};
 const k=jtMotionPose(a,'perna_direita',false,0,true);assert(k.bend>.9);
 assert.deepEqual(jtFlex([0,.375,0],k),[0,.375,0]);assert(jtFlex([0,0,0],k)[2]<-.2);
 assert.equal(jtMotionPose(a,'perna_direita',false,1,true).bend,0);
 const q=jtHumanMesh(['cabeca',[[[0,0,0],[1,0,0],[1,1,0],[0,1,0]],Array(4).fill([0,0,1]),[[0,0],[1,0],[1,1],[0,1]]],[0,1,2,0,2,3]]);
 assert.equal(q[2].length,48);assert(q[1][2].every(v=>v.every(x=>x>=0&&x<=1)));
 console.log('PASS: rounded mesh, UV bounds, knee articulation, crouch compatibility');
}
test();
if(process.argv.includes('--apply')){
 const file='v35-online/index.html',s=fs.readFileSync(file,'utf8'),out=patch(s);
 assert.equal(patch(out),out);
 for(const m of out.matchAll(/<script(?:\s[^>]*)?>([\s\S]*?)<\/script>/gi))if(m[1].trim())new vm.Script(m[1]);
 fs.writeFileSync(file,out);console.log('PASS: humanoid integrated; inline scripts parse');
}
