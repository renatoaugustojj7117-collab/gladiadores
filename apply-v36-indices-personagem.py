from pathlib import Path
import sys
p=Path(sys.argv[1])/'index.html';s=p.read_text()
def replace(a,b):
 global s
 assert s.count(a)==1,(a[:150],s.count(a))
 s=s.replace(a,b)
replace("let jtModelScratch=new Float32Array(131072);", """let jtModelScratch=new Float32Array(131072);
// WebGL1 indexed avatar stream: cache topology, transform and upload each unique vertex only once.
let jtIndexedEnabled=true,jtModelIndexScratch=new Uint16Array(32768),jtIndexedLast={vertices:0,indices:0,bytes:0},jtIndexGPU=null;
const jtIndexedTopology=new WeakMap();
function jtIndexTopology(tris){
 let result=jtIndexedTopology.get(tris);if(result)return result;
 const vertices=[],index=new Uint16Array(tris.length*3),byPosition=new Map();let n=0;
 for(const tri of tris)for(const k of tri){let options=byPosition.get(k.p);if(!options){options=[];byPosition.set(k.p,options);}
  let i=options.find(i=>{const v=vertices[i];return v.uv===k.uv||(v.uv[0]===k.uv[0]&&v.uv[1]===k.uv[1]);});
  if(i===undefined){i=vertices.length;if(i>=65535)return null;vertices.push(k);options.push(i);}
  index[n++]=i;
 }
 result={vertices,index};jtIndexedTopology.set(tris,result);return result;
}
function jtModelReserve(floats,indices,usedFloats,usedIndices){
 if(floats>jtModelScratch.length){let size=jtModelScratch.length;while(size<floats)size*=2;const b=new Float32Array(size);b.set(jtModelScratch.subarray(0,usedFloats));jtModelScratch=b;}
 if(indices>jtModelIndexScratch.length){let size=jtModelIndexScratch.length;while(size<indices)size*=2;const b=new Uint16Array(size);b.set(jtModelIndexScratch.subarray(0,usedIndices));jtModelIndexScratch=b;}
}""")
replace("let offset=0;\n const high=", "let offset=0,indexOffset=0;const indexed=!fallback&&jtIndexedEnabled;\n const high=")
a=""" if(!fallback&&offset+tris.length*24>jtModelScratch.length){let size=jtModelScratch.length;while(size<offset+tris.length*24)size*=2;const buf=new Float32Array(size);buf.set(jtModelScratch.subarray(0,offset));jtModelScratch=buf}
 for(const tri of tris){if(fallback)"""
b=""" if(indexed){
  const topology=jtIndexTopology(tris),base=offset/8;
  if(!topology||base+topology.vertices.length>65535){const old=jtIndexedEnabled;jtIndexedEnabled=false;try{return newCharacter(a,isBot)}finally{jtIndexedEnabled=old;}}
  const vv=topology.vertices,ii=topology.index;jtModelReserve(offset+vv.length*8,indexOffset+ii.length,offset,indexOffset);
  const data=jtModelScratch,indices=jtModelIndexScratch;
  for(const k of vv){const v=transform(k.p),n=normal(k.n,k.p),u=k.uv;data[offset++]=v[0];data[offset++]=v[1];data[offset++]=v[2];data[offset++]=n[0];data[offset++]=n[1];data[offset++]=n[2];data[offset++]=u[0];data[offset++]=u[1];}
  for(let i=0;i<ii.length;i++)indices[indexOffset++]=base+ii[i];
  continue;
 }
 if(!fallback)jtModelReserve(offset+tris.length*24,0,offset,0);
 for(const tri of tris){if(fallback)"""
replace(a,b)
replace("gl.drawArrays(gl.TRIANGLES,0,offset/8);for(const k of m.a)", """if(indexed){if(!jtIndexGPU)jtIndexGPU=gl.createBuffer();gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,jtIndexGPU);gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,jtModelIndexScratch.subarray(0,indexOffset),gl.DYNAMIC_DRAW);gl.drawElements(gl.TRIANGLES,indexOffset,gl.UNSIGNED_SHORT,0);gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,null);jtIndexedLast={vertices:offset/8,indices:indexOffset,bytes:offset*4+indexOffset*2};}else{gl.drawArrays(gl.TRIANGLES,0,offset/8);jtIndexedLast={vertices:offset/8,indices:0,bytes:offset*4};}for(const k of m.a)""")
p.write_text(s)
