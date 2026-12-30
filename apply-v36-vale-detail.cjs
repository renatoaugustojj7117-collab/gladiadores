'use strict';
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
function jtValeDetail(deco,block){
 const stone=[.48,.49,.43],dark=[.29,.31,.28],soil=[.49,.36,.23],grass=[.35,.63,.27];
 // Visual surface relief, deliberately non-colliding for small details.
 for(const x of [-10,10])for(const z of [-10,10]){
  deco(x,.065,z,5.0,.13,5.24,[.67,.61,.50]);
  for(const side of [-1,1]){
   deco(x+side*2.74,.23,z,.15,.42,5.7,stone);
   deco(x+side*2.74,2.8,z,.16,.17,5.7,[.87,.82,.68]);
   for(let j=0;j<3;j++){deco(x+side*2.72,.52+j*.64,z-1.15,.035,.026,.88,dark);deco(x+side*2.73,.53+j*.64,z-.86,.035,.19,.025,dark);}
   deco(x+side*1.7,1.55,z+2.91,.95,.06,.035,[.88,.83,.69]);
   deco(x+side*1.7,1.55,z+2.92,.055,.85,.04,[.88,.83,.69]);
   deco(x+side*1.7,2.12,z+2.89,1.2,.09,.20,[.45,.25,.16]);
  }
  for(let j=0;j<5;j++)deco(x,3.20,z-2.35+j*1.17,5.75,.055,.07,[.37,.13,.10]);
  deco(x,3.28,z,5.75,.11,.20,[.40,.15,.11]);
  deco(x+1.7,3.40,z-1.75,.42,.36,.42,[.55,.33,.23]);
  deco(x+1.7,3.62,z-1.75,.58,.10,.58,[.35,.22,.16]);
  // Path, threshold and simulated soft contact shadow outside the entrance.
  deco(x,.045,z+3.6,1.60,.09,1.35,[.57,.54,.45]);
  deco(x,.014,z-2.93,5.55,.018,.44,[.21,.39,.18]);
 }
 for(let j=0;j<9;j++){const z=-20+j*5;for(const x of [-5.8,5.8]){
  deco(x,.035,z,.40,.045,.85,soil);
  deco(x+.18,.10,z-.2,.08,.20,.08,grass);
  deco(x-.12,.08,z+.25,.12,.16,.10,[.47,.69,.30]);
 }}
 for(const [x,z] of [[-14,-18],[14,18],[-14,17],[14,-17],[-14,0],[14,0]]){
  deco(x,.016,z,2.7,.025,2.35,[.22,.41,.20]);
  deco(x+.85,3.04,z-.42,1.45,.84,1.38,[.24,.54,.23],.4);
  deco(x-.75,3.15,z+.35,1.35,.75,1.48,[.26,.57,.23],-.5);
 }
 for(let j=0;j<7;j++){let z=-16+j*5;deco(0,.030,z,.11,.018,1.35,[.87,.81,.57]);}
 // Raised, walkable cover on each flank; no spawn obstruction.
 for(const k of [-1,1]){let x=k*6.9,z=k*18.0;for(let j=0;j<3;j++)block(x,z+k*j*.75,1.75,.75,.17*(j+1),stone);block(x,z+k*2.25,1.75,.75,.51,stone);}
}
function jtValeImpact(o,d,length,solid,marks){
 if(!Number.isFinite(length)||length<=.02)return;
 let nearest=null,t=Infinity;for(const b of solid){const h=rayBox(o,d,b);if(h<t){nearest=b;t=h;}}
 if(!nearest||!Number.isFinite(t)||Math.abs(t-length)>.025)return;
 const p=o.map((x,i)=>x+d[i]*t),b=nearest,center=[b.x,b.y+b.h/2,b.z],half=[b.w/2,b.h/2,b.d/2];
 const gaps=p.map((x,i)=>Math.abs(Math.abs(x-center[i])-half[i]));let axis=gaps.indexOf(Math.min(...gaps));
 if(axis===1)return; // ground/roof marks not yet supported
 const sign=Math.sign(p[axis]-center[axis])||1;p[axis]+=sign*.017;
 const size=[.12,.12,.12];size[axis]=.020;
 marks.push([...p,...size,[.16,.12,.10],0,0]);if(marks.length>24)marks.shift();
}
function patch(s){
 const sub=(a,b)=>{assert.equal(s.split(a).length,2,'Unexpected base '+a.slice(0,100));s=s.replace(a,b)};
 if(s.includes('function jtValeDetail('))return s;
 sub('function buildValeTropicalV36(deco,block,crate){',jtValeDetail.toString()+'\n'+jtValeImpact.toString()+'\nlet jtValeMarks=[];\nfunction buildValeTropicalV36(deco,block,crate){');
 sub('buildValeTropicalV36(deco,block,crate);}else if(valeOriginalV36)', 'buildValeTropicalV36(deco,block,crate);jtValeDetail(deco,block);}else if(valeOriginalV36)');
 sub('function resetRound(){player=actor','function resetRound(){jtValeMarks=[];player=actor');
 sub('traces.push({a:muzzle,b:end,t:.10,c:[1,.75,.25]});','traces.push({a:muzzle,b:end,t:.10,c:[1,.75,.25]});if(valeActiveV36&&wall<=length+.02)jtValeImpact(muzzle,d,length,solid,jtValeMarks);');
 sub('box(...b)}if(state===\'menu\'&&!hasGame){hero.angle=', 'box(...b)}if(valeActiveV36&&!lobbyScene)for(const b of jtValeMarks)box(...b);if(state===\'menu\'&&!hasGame){hero.angle=');
 sub("else if(valeActiveV36)gl.clearColor(.43,.72,.93,1);","else if(valeActiveV36)gl.clearColor(.49,.77,.96,1);");
 return s;
}
function test(){
 const deco=[],blocks=[];jtValeDetail((...a)=>deco.push(a),(...a)=>blocks.push(a));
 assert(deco.length>110&&deco.length<230);assert.equal(blocks.length,8);
 for(const b of blocks){assert(Math.abs(b[0])>4);assert(b.slice(0,5).every(Number.isFinite));}
 const sandbox={rayBox:()=>2};vm.createContext(sandbox);vm.runInContext(jtValeImpact.toString(),sandbox);
 const marks=[],b={x:0,z:3,y:0,w:2,h:3,d:2};
 for(let i=0;i<40;i++)sandbox.jtValeImpact([0,1,0],[0,0,1],2,[b],marks);
 assert.equal(marks.length,24);assert(marks.every(m=>m[2]<2&&m[5]===.020));
 sandbox.jtValeImpact([0,1,0],[0,0,1],1,[b],marks);assert.equal(marks.length,24);
 console.log('PASS: Vale relief geometry, unobstructed spawns, capped wall impact marks',deco.length,blocks.length);
}
test();
if(process.argv.includes('--apply')){const f='v35-online/index.html',s=patch(fs.readFileSync(f,'utf8'));assert.equal(patch(s),s);for(const m of s.matchAll(/<script(?:\s[^>]*)?>([\s\S]*?)<\/script>/gi))if(m[1].trim())new vm.Script(m[1]);fs.writeFileSync(f,s);console.log('PASS: Vale scene and wall impact integration');}
