'use strict';
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
function jtGripArm(a,g,side,q,n){
 const S=(u,v)=>u.map((x,i)=>x+v[i]),D=(u,v)=>u.map((x,i)=>x-v[i]),M=(u,t)=>u.map(x=>x*t),N=u=>M(u,1/Math.max(1e-8,Math.hypot(...u))),X=(u,v)=>[u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]];
 const shoulder=avatarLocal(a,side*.375,1.45+bodyBob(a),0);
 const hand=side===1?g.grip:g.at(-.075,-.055,g.id===2?.025:.19);
 const elbow=S(M(S(shoulder,hand),.5),S([0,-.14,0],M(g.right,side*.065)));
 const t=(1.45-q[1])/.63;
 let center,axis;
 if(t<=.5){center=S(shoulder,M(D(elbow,shoulder),2*t));axis=N(D(shoulder,elbow));}else{center=S(elbow,M(D(hand,elbow),2*t-1));axis=N(D(elbow,hand));}
 const sideAxis=N(X(axis,g.f));const safeSide=Math.hypot(...sideAxis)>.5?sideAxis:g.right;
 const front=N(X(safeSide,axis));
 if(n)return N(S(M(safeSide,n[0]),S(M(axis,n[1]),M(front,n[2]))));
 return S(center,S(M(safeSide,q[0]-side*.375),M(front,q[2])));
}
function patch(s){
 function sub(a,b){assert.equal(s.split(a).length,2,'Unexpected base: '+a.slice(0,100));s=s.replace(a,b);}
 sub('grip=avatarLocal(a,.375,1.45-.62*Math.cos(1.16)+bob,.62*Math.sin(1.16))','grip=avatarLocal(a,.22,1.18+bob,.40)');
 sub('function newCharacter(a,isBot){',jtGripArm.toString()+'\nfunction newCharacter(a,isBot){');
 sub('const transform=q=>{let v=','const gripAttached=arm&&a!==hero&&!dead&&!(a.emoteT>0);const transform=q=>{if(gripAttached)return jtGripArm(a,g,sg,human(q),null);let v=');
 sub('const normal=(n,q)=>{let base=n;','const normal=(n,q)=>{if(gripAttached)return jtGripArm(a,g,sg,human(q),n);let base=n;');
 return s;
}
function test(){
 const sandbox={Math,avatarLocal:(a,x,y,z)=>[x,y,z],bodyBob:()=>0};vm.createContext(sandbox);vm.runInContext(jtGripArm.toString(),sandbox);
 const g={id:0,grip:[.22,1.18,.40],f:[0,0,1],right:[1,0,0],at:(x,y,z)=>[.22+x,1.18+y,.40+z]};
 for(const side of [-1,1]){
  let hand=sandbox.jtGripArm({},g,side,[side*.375,.82,0],null),want=side===1?g.grip:g.at(-.075,-.055,.19);
  assert(Math.hypot(...hand.map((x,i)=>x-want[i]))<1e-8);
  let shoulder=sandbox.jtGripArm({},g,side,[side*.375,1.45,0],null);assert(Math.hypot(...shoulder.map((x,i)=>x-[side*.375,1.45,0][i]))<1e-8);
  for(let y=.75;y<=1.5;y+=.025){assert(sandbox.jtGripArm({},g,side,[side*.375,y,.08],null).every(Number.isFinite));const n=sandbox.jtGripArm({},g,side,[side*.375,y,.08],[0,0,1]);assert(Math.abs(Math.hypot(...n)-1)<1e-6);}
 }
 console.log('PASS: both hands attached to grip/support, finite arm geometry and normals');
}
test();
if(process.argv.includes('--apply')){
 const f='v35-online/index.html',s=patch(fs.readFileSync(f,'utf8'));for(const m of s.matchAll(/<script(?:\s[^>]*)?>([\s\S]*?)<\/script>/gi))if(m[1].trim())new vm.Script(m[1]);fs.writeFileSync(f,s);console.log('PASS: weapon grip integrated');
}
