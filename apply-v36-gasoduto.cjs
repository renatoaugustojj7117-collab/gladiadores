'use strict';
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
function jtGasoduto(deco,block){
 const white=[.76,.78,.81],red=[.68,.045,.095],yellow=[.96,.65,.055],blue=[.26,.39,.60],seam=[.30,.43,.64],metal=[.43,.47,.54];
 deco(0,-.15,0,36,.3,48,blue);
 for(let x=-16;x<=16;x+=4)deco(x,.005,0,.035,.012,46,seam);
 for(let z=-22;z<=22;z+=4)deco(0,.008,z,34,.012,.035,seam);
 function wall(x,z,w,d,h=3.6,y=0){
  block(x,z,w,d,h,white,y);
  if(y===0){deco(x,.41,z,w+.012,.82,d+.012,yellow);if(h>1.85)deco(x,1.58,z,w+.016,.65,d+.016,red);}
  deco(x,y+h-.06,z,w+.04,.12,d+.04,metal);
 }
 // Perimeter must be first four collision boxes, for minimap.
 wall(-17.5,0,.5,48,4.3);wall(17.5,0,.5,48,4.3);wall(0,-23.5,35,.5,4.3);wall(0,23.5,35,.5,4.3);
 for(const s of [-1,1]){
  // Spawn screen with equal left and right exits.
  wall(0,s*12,7.6,.48,2.9);
  wall(s*11.4,s*9.0,.48,7.0,3.6);
  wall(-s*11.4,s*6.0,.48,6.0,3.6);
  // Open industrial gallery: load-bearing pillars and overhead lintel.
  for(const x of [-8.8,8.8])wall(x,s*3.8,.65,.72,3.8);
  wall(0,s*3.8,18.25,.72,.80,3.05);
  // Low barriers allow peek shots; keep center and flank routes open.
  block(s*5.7,s*5.9,4.8,.65,1.06,yellow);
  block(-s*5.9,s*1.4,.65,3.4,1.22,yellow);
  block(s*13.8,s*15,3.6,1.1,1.15,red);
  // Simple overhead pipe runs; visual, out of reach.
  deco(s*14.6,4.08,0,.36,.36,38,red);
  for(let j=-15;j<=15;j+=5)deco(s*14.6,4.08,j,.52,.52,.18,metal);
  deco(s*10.8,.014,s*19.0,5.0,.022,.14,yellow);
  deco(s*10.8,.014,s*17.8,5.0,.022,.14,yellow);
 }
 block(0,0,2.3,2.3,1.35,white);
 deco(0,1.32,0,2.34,.12,2.34,yellow);
}
function patch(s){
 const sub=(a,b)=>{assert.equal(s.split(a).length,2,'Unexpected base: '+a.slice(0,100));s=s.replace(a,b)};
 if(s.includes('function jtGasoduto('))return s;
 sub('let valeSelectedV36=false,valeActiveV36=false,valeOriginalV36=null;',jtGasoduto.toString()+'\nlet valeSelectedV36=true,valeActiveV36=false,valeOriginalV36=null;');
 sub('buildValeTropicalV36(deco,block,crate);jtValeDetail(deco,block);','jtGasoduto(deco,block);');
 sub('Vale Tropical — mapa aberto','Gasoduto — arena competitiva');
 sub("else if(valeActiveV36)gl.clearColor(.49,.77,.96,1);","else if(valeActiveV36)gl.clearColor(.24,.76,.90,1);");
 return s;
}
function tests(){
 const d=[],b=[];jtGasoduto((...v)=>d.push(v),(...v)=>b.push(v));
 assert(d.length<150);assert(b.length>15);
 for(const [x,z,w,depth,h,c,y=0] of b){
  assert([x,z,w,depth,h,y].every(Number.isFinite));assert(w>0&&depth>0&&h>0);
  assert(![18,-18].some(spawn=>Math.abs(x)<w/2+3&&Math.abs(z-spawn)<depth/2+3&&y<2));
  assert(b.some(([xx,zz,ww,dd,hh,cc,yy=0])=>Math.abs(x+xx)<.001&&Math.abs(z+zz)<.001&&w===ww&&depth===dd&&h===hh&&y===yy),'180 degree symmetry');
 }
 const free=(x,z)=>!b.some(([bx,bz,w,d,h,c,y=0])=>y<1.8&&Math.abs(x-bx)<w/2+.4&&Math.abs(z-bz)<d/2+.4);
 let q=[[0,-18]],seen=new Set(['0,-18']);
 for(let i=0;i<q.length;i++){const [x,z]=q[i];for(const [dx,dz] of [[1,0],[-1,0],[0,1],[0,-1]]){const xx=x+dx,zz=z+dz,k=xx+','+zz;if(Math.abs(xx)<17&&Math.abs(zz)<23&&free(xx,zz)&&!seen.has(k)){seen.add(k);q.push([xx,zz]);}}}
 assert(seen.has('0,18'));assert(seen.has('-15,0')&&seen.has('15,0'));
 console.log('PASS: symmetrical arena, free spawns, traversable flanks and opposite spawn; geometry',b.length,d.length);
}
tests();
if(process.argv.includes('--apply')){const f='v35-online/index.html',s=patch(fs.readFileSync(f,'utf8'));assert.equal(patch(s),s);for(const m of s.matchAll(/<script(?:\s[^>]*)?>([\s\S]*?)<\/script>/gi))if(m[1].trim())new vm.Script(m[1]);fs.writeFileSync(f,s);console.log('PASS: Gasoduto replaces Vale in classic selection; X1 geometry untouched');}
