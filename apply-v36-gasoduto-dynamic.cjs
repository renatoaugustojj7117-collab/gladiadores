'use strict';
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
// Gasoduto: classic Gladiador vs bots only. Coliseu/X1 geometry unchanged.
function jtGasoduto(deco,block){
 const concrete=[.38,.43,.49],steel=[.22,.29,.36],amber=[1,.67,.075],red=[.78,.15,.17],teal=[.16,.48,.51],white=[.83,.85,.83],dark=[.12,.17,.21];
 deco(0,-.15,0,36,.3,48,concrete);
 for(let x=-16;x<=16;x+=4)deco(x,.006,0,.035,.012,46,steel);
 for(let z=-22;z<=22;z+=4)deco(0,.009,z,34,.012,.035,steel);
 function cover(x,z,w,d,h,col,y=0){
  block(x,z,w,d,h,col,y);
  if(y===0){
   deco(x,.14,z,w+.03,.28,d+.03,dark);
   if(h>1.8)deco(x,1.48,z,w+.028,.37,d+.028,amber);
   deco(x,h-.055,z,w+.07,.11,d+.07,steel);
  }
 }
 // Collision border first (minimap expects this ordering).
 cover(-17.5,0,.5,48,4.3,steel);cover(17.5,0,.5,48,4.3,steel);
 cover(0,-23.5,35,.5,4.3,steel);cover(0,23.5,35,.5,4.3,steel);
 for(const s of [-1,1]){
  // Spawn screen, with two clearly signposted exits.
  cover(0,s*12.3,6.6,.6,2.65,teal);
  for(const x of [-4.8,4.8]){
   deco(x,.014,s*14.45,1.55,.02,.18,amber);
   deco(x,.014,s*13.6,.22,.02,1.55,amber);
   deco(x,.014,s*11.4,.22,.02,1.4,amber);
  }
  // Tall refinery cargo breaks direct sightlines and creates a dogleg middle.
  cover(s*4.8,s*6.9,3.6,4.8,3.25,teal);
  for(const dx of [-1.35,0,1.35])deco(s*4.8+dx,1.67,s*6.9, .075,2.9,4.84,steel);
  deco(s*4.8,3.31,s*6.9,3.2,.12,4.2,red);
  // Wide left/right flanks, with different cover spacing but mirrored fairness.
  cover(-s*11.4,s*8.1,2.6,5.1,2.65,red);
  cover(s*12.0,s*1.9,3.0,2.5,1.08,amber);
  cover(-s*12.3,s*14.5,2.8,1.15,1.0,teal);
  // Two short stepping/peek crates near the middle, not a sealed center.
  cover(s*3.0,s*1.75,2.2,1.7,.93,amber);
  cover(-s*6.65,s*1.1,1.35,2.8,1.28,teal);
  // Overhead pipe landmark is visual only; no invisible collision box.
  deco(s*14.75,4.13,0,.44,.44,38,red);
  for(let j=-15;j<=15;j+=5)deco(s*14.75,4.13,j,.64,.64,.22,steel);
  // Marked outer routes, visible from spawn and on the ground.
  deco(s*15.25,.015,0,.14,.02,38,amber);
  deco(s*10.15,.015,s*18.6,5.8,.02,.16,white);
 }
 // Low center island gives a neutral peek without trapping the closing safe.
 cover(0,0,1.5,1.5,.73,steel);
 deco(0,.755,0,1.45,.05,1.45,amber);
}
function patch(s){
 if(s.includes('Gasoduto — Rota Dupla'))return s;
 const start=s.indexOf('function jtGasoduto(deco,block){'),end=s.indexOf('let valeSelectedV36=',start);
 assert(start>=0&&end>start,'Gasoduto builder not found');
 s=s.slice(0,start)+jtGasoduto.toString()+'\n'+s.slice(end);
 function replace(a,b){assert.equal(s.split(a).length,2,'anchor: '+a);s=s.replace(a,b)}
 replace('Gasoduto — arena competitiva','Gasoduto — Rota Dupla');
 replace("select.onchange=()=>{valeSelectedV36=select.value==='vale';};","select.onchange=()=>{valeSelectedV36=select.value==='vale';paintLobby();};");
 replace("'COLISEU DE AÇO · 1V1 · '+mode.rounds+' VITÓRIAS'","(valeSelectedV36?'GASODUTO · ROTA DUPLA':'COLISEU DE AÇO')+' · 1V1 · '+mode.rounds+' VITÓRIAS'");
 replace("'GLADIADORES · 1V1'],rank:","(valeSelectedV36?'GLADIADORES · ROTA DUPLA':'GLADIADORES · 1V1')],rank:");
 return s;
}
function tests(){
 const d=[],b=[];jtGasoduto((...v)=>d.push(v),(...v)=>b.push(v));
 assert(d.length<150&&b.length>=18);
 for(const [x,z,w,depth,h,c,y=0] of b){
   assert([x,z,w,depth,h,y].every(Number.isFinite));assert(w>0&&depth>0&&h>0);
   assert(![18,-18].some(spawn=>Math.abs(x)<w/2+3.2&&Math.abs(z-spawn)<depth/2+3.2&&y<2));
   assert(b.some(([xx,zz,ww,dd,hh,cc,yy=0])=>Math.abs(x+xx)<.001&&Math.abs(z+zz)<.001&&w===ww&&depth===dd&&h===hh&&y===yy),'symmetry');
 }
 assert(b.slice(0,4).map(v=>v[0]+','+v[1]).join('|')==='-17.5,0|17.5,0|0,-23.5|0,23.5');
 const free=(x,z)=>!b.some(([bx,bz,w,d,h,c,y=0])=>y<1.8&&Math.abs(x-bx)<w/2+.4&&Math.abs(z-bz)<d/2+.4);
 function flood(start,predicate){
  assert(free(...start));const q=[start],seen=new Set([start.join(',')]);
  for(let i=0;i<q.length;i++){const [x,z]=q[i];for(const [dx,dz] of [[1,0],[-1,0],[0,1],[0,-1]]){const xx=x+dx,zz=z+dz,k=xx+','+zz;if(predicate(xx,zz)&&free(xx,zz)&&!seen.has(k)){seen.add(k);q.push([xx,zz])}}}
  return seen;
 }
 const all=flood([0,-18],(x,z)=>Math.abs(x)<17&&Math.abs(z)<23);
 assert(all.has('0,18')&&all.has('-15,0')&&all.has('15,0')&&all.has('0,3'));
 // Both independent edge routes connect without needing the center.
 for(const sign of [-1,1]){const flank=flood([sign*15,-18],(x,z)=>Math.abs(x)<17&&Math.abs(z)<23&&x*sign>=8);assert(flank.has(sign*15+',18'))}
 // Closing safe remains traversable, including both sides of the island.
 const safe=flood([0,-3],(x,z)=>Math.abs(x)<=5&&Math.abs(z)<=7);
 assert(safe.has('0,3')&&safe.has('-4,0')&&safe.has('4,0'));
 console.log('PASS: fair spawns, 180-degree collision symmetry, independent flanks, safe center, geometry',b.length,d.length);
}
tests();
if(process.argv.includes('--apply')){
 const f=process.argv[process.argv.indexOf('--apply')+1]||'v35-online/index.html';
 const s=patch(fs.readFileSync(f,'utf8'));assert.equal(patch(s),s);
 for(const m of s.matchAll(/<script(?:\s[^>]*)?>([\s\S]*?)<\/script>/gi))if(m[1].trim())new vm.Script(m[1]);
 fs.writeFileSync(f,s);console.log('PASS: Rota Dupla map and lobby indicator patch; idempotent, syntax valid');
}
