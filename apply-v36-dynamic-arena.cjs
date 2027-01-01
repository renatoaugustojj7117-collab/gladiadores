'use strict';
const fs=require('node:fs'),assert=require('node:assert/strict'),vm=require('node:vm');
const f='v35-online/index.html';
let s=fs.readFileSync(f,'utf8');
const start=s.indexOf('function jtGasoduto(deco,block)');
assert(start>=0,'Gasoduto builder not found');
const end=s.indexOf('let valeSelectedV36=',start);
assert(end>start,'Unexpected map boundary');
function jtGasoduto(deco,block){
 const white=[.76,.78,.81],red=[.68,.045,.095],yellow=[.96,.65,.055],blue=[.26,.39,.60],metal=[.43,.47,.54],dark=[.16,.20,.27];
 deco(0,-.15,0,36,.3,48,blue);
 function wall(x,z,w,d,h=3.6,y=0){block(x,z,w,d,h,white,y);if(y===0){deco(x,.41,z,w+.012,.82,d+.012,yellow);if(h>1.85)deco(x,1.58,z,w+.016,.65,d+.016,red);}deco(x,y+h-.06,z,w+.04,.12,d+.04,metal);}
 wall(-17.5,0,.5,48,4.3);wall(17.5,0,.5,48,4.3);wall(0,-23.5,35,.5,4.3);wall(0,23.5,35,.5,4.3);
 for(const side of [-1,1]){
   // Offset spawn screens, two exit routes on each side.
   wall(side*1.5,side*12,7,.52,2.8);
   wall(side*11,side*8,.65,5,2.6);
   wall(-side*11,side*8,.65,5,2.6);
   // Staggered containers create flank routes and midrange cover.
   wall(side*8,side*2,3.2,4.5,2.7);
   block(-side*6,side*5,3.6,1.3,1.10,yellow);
   block(side*5,side*9,2.8,1.25,1.15,red);
   block(-side*13,side*14,2.8,2.2,1.65,metal);
   block(side*13,-side*3,1.1,3.2,1.12,yellow);
   for(const x of [-4,4])deco(x,.016,side*17,2.6,.02,.10,yellow);
   deco(side*15,4.2,0,.38,.38,38,red);
   for(let z=-18;z<=18;z+=6)deco(side*15,4.2,z,.52,.52,.16,metal);
   deco(side*8,2.72,side*2,3.2,.04,4.5,dark);
 }
 // Split central cover, leaving a central crossfire lane.
 block(-2.8,0,1.6,2.8,1.35,white);block(2.8,0,1.6,2.8,1.35,white);
 for(let x=-16;x<=16;x+=4)deco(x,.006,0,.025,.012,46,[.30,.43,.64]);
 for(let z=-22;z<=22;z+=4)deco(0,.008,z,34,.012,.025,[.30,.43,.64]);
}
const blocks=[],decor=[];jtGasoduto((...v)=>decor.push(v),(...v)=>blocks.push(v));
assert(blocks.length>20&&decor.length<140);
for(const [x,z,w,d,h,c,y=0] of blocks){assert([x,z,w,d,h,y].every(Number.isFinite));assert(w>0&&d>0&&h>0);assert(blocks.some(([xx,zz,ww,dd,hh,cc,yy=0])=>xx===-x&&zz===-z&&ww===w&&dd===d&&hh===h&&yy===y));}
const free=(x,z)=>Math.abs(x)<17&&Math.abs(z)<23&&!blocks.some(([bx,bz,w,d,h,c,y=0])=>y<1.8&&Math.abs(x-bx)<w/2+.45&&Math.abs(z-bz)<d/2+.45);
assert(free(0,-18)&&free(0,18));
for(const flank of [-1,1]){
 const q=[[0,-18]],seen=new Set(['0,-18']);
 for(let i=0;i<q.length;i++){const [x,z]=q[i];for(const [dx,dz] of [[1,0],[-1,0],[0,1],[0,-1]]){const xx=x+dx,zz=z+dz,k=xx+','+zz;if(flank*xx>=0&&free(xx,zz)&&!seen.has(k)){seen.add(k);q.push([xx,zz]);}}}
 assert(seen.has('0,18')&&seen.has(flank*15+',0'),'Blocked flank');
}
s=s.slice(0,start)+jtGasoduto.toString()+'\n'+s.slice(end);
for(const m of s.matchAll(/<script(?:\s[^>]*)?>([\s\S]*?)<\/script>/gi))if(m[1].trim())new vm.Script(m[1]);
fs.writeFileSync(f,s);console.log('PASS: dynamic arena geometry and routes; scripts parse');
