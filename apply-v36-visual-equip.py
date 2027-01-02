from pathlib import Path
import sys
p=Path(sys.argv[1]); s=p.read_text()
def replace(old,new):
 global s
 assert s.count(old)==1, (s.count(old),old[:90])
 s=s.replace(old,new,1)
# The held object is only a cosmetic videogame prop. Keep the original local part
# positions and sizes, cache the display geometry, round all visible corners.
start=s.index('function drawHeldGun(g){')
end=s.index('\nfunction drawAvatarLimbs(',start)
legacy=s[start:end]
parts=legacy.replace('function drawHeldGun(g){const {id,at,f,length}=g,ry=Math.atan2(f[0],f[2]),tilt=-Math.asin(clamp(f[1],-1,1)),metal=[.16,.18,.20],dark=[.055,.063,.077],accent=[.37,.40,.43],wood=[.38,.22,.12];const p=(x,y,z,w,h,d,c)=>box(...at(x,y,z),w,h,d,c,ry,0,tilt);','function jtHeldParts(id,emit){const length=weapons[id].length,metal=[.19,.23,.27],dark=[.07,.09,.12],accent=[[.21,.59,.63],[.72,.47,.20],[.62,.71,.77],[.34,.55,.45],[.28,.58,.76],[.72,.49,.29],[.72,.62,.43],[.44,.51,.64]][id],wood=[.43,.27,.16];const p=emit;')
assert parts!=legacy
code=r'''
// Cached cosmetic prop meshes, rendered in the same avatar-local frame as before.
// The game rules, virtual hit detection, equipment transforms and network are unchanged.
const jtHeldMeshes=new Map();
function jtPropFaces(part,bevel){
 const [x,y,z,w,h,d]=part,center=[x,y,z],half=[w/2,h/2,d/2],e=bevel?Math.min(...half)*.31:0,inner=half.map(v=>v-e),out=[];
 const point=(axis,sign,full)=>axis.map((i,k)=>sign[k]*(full===i?half[i]:inner[i]));
 const emit=(vertices,n)=>{
  if(dot(cross(sub(vertices[1],vertices[0]),sub(vertices[2],vertices[0])),n)<0)vertices.reverse();
  for(let i=1;i<vertices.length-1;i++)for(const v of [vertices[0],vertices[i],vertices[i+1]])out.push(v[0]+x,v[1]+y,v[2]+z,...n);
 };
 const A=[0,1,2];
 for(const a of A)for(const k of [-1,1]){
  const [b,c]=A.filter(i=>i!==a),n=[0,0,0];n[a]=k;
  const vs=[[-1,-1],[1,-1],[1,1],[-1,1]].map(([i,j])=>{const v=[0,0,0];v[a]=half[a]*k;v[b]=inner[b]*i;v[c]=inner[c]*j;return v});
  emit(vs,n);
 }
 if(e){
  for(const a of A)for(const b of A.filter(i=>i>a))for(const k of [-1,1])for(const l of [-1,1]){
   const c=A.find(i=>i!==a&&i!==b),n=[0,0,0];n[a]=k;n[b]=l;
   const vs=[[a,-1],[b,-1],[b,1],[a,1]].map(([f,j])=>{const v=[0,0,0];v[a]=k*(f===a?half[a]:inner[a]);v[b]=l*(f===b?half[b]:inner[b]);v[c]=j*inner[c];return v});
   emit(vs,norm(n));
  }
  for(const i of [-1,1])for(const j of [-1,1])for(const k of [-1,1]){const s=[i,j,k];emit(A.map(a=>point(A,s,a)),norm(s));}
 }
 return out;
}
function jtHeldMesh(id,bevel){
 const key=id+':'+Number(bevel);if(jtHeldMeshes.has(key))return jtHeldMeshes.get(key);
 const groups=new Map();jtHeldParts(id,(x,y,z,w,h,d,c)=>{const tag=c.join(',');let a=groups.get(tag);if(!a){a={col:c,data:[]};groups.set(tag,a);}a.data.push(...jtPropFaces([x,y,z,w,h,d],bevel));});
 let offset=0;const ranges=[],verts=[];for(const a of groups.values()){ranges.push({col:a.col,offset,count:a.data.length/6});offset+=a.data.length/6;verts.push(...a.data);}
 const buffer=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,buffer);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(verts),gl.STATIC_DRAW);
 const m={buffer,ranges,verts:offset};jtHeldMeshes.set(key,m);return m;
}
function drawHeldGun(g){
 const {id,at,f,grip}=g,ry=Math.atan2(f[0],f[2]),tilt=-Math.asin(clamp(f[1],-1,1));
 if(fallback){jtHeldParts(id,(x,y,z,w,h,d,c)=>box(...at(x,y,z),w,h,d,c,ry,0,tilt));return;}
 // Close-up detailed rounded silhouette; distant props use the original inexpensive shapes.
 const bevel=jtMaterialQuality==='detail'&&Math.hypot(grip[0]-cam[0],grip[1]-cam[1],grip[2]-cam[2])<9;
 const m=jtHeldMesh(id,bevel);
 jtMaterialSet(0);gl.bindBuffer(gl.ARRAY_BUFFER,m.buffer);
 gl.vertexAttribPointer(P,3,gl.FLOAT,false,24,0);gl.vertexAttribPointer(N,3,gl.FLOAT,false,24,12);
 gl.uniform3fv(U.pos,grip);gl.uniform3f(U.scale,1,1,1);gl.uniform1f(U.rot,ry);gl.uniform1f(U.tilt,tilt);gl.uniform1f(U.emissive,0);
 for(const r of m.ranges){gl.uniform3fv(U.color,r.col);gl.drawArrays(gl.TRIANGLES,r.offset,r.count);}
 gl.bindBuffer(gl.ARRAY_BUFFER,buf);gl.vertexAttribPointer(P,3,gl.FLOAT,false,24,0);gl.vertexAttribPointer(N,3,gl.FLOAT,false,24,12);
}
'''
s=s[:start]+parts+code+s[end:]
# Seven original outfits get distinct shoe materials in a previously unused atlas area.
replace("jtPaintEarPalette(c,W,s.face);return cv.toDataURL('image/png');","jtPaintEarPalette(c,W,s.face);jtPaintShoePalette(c,W,s.pants,s.accent,s.trim);return cv.toDataURL('image/png');")
replace("jtPaintEarPalette(c,W,'#bb906f');return canvas.toDataURL('image/png');","jtPaintEarPalette(c,W,'#bb906f');jtPaintShoePalette(c,W,'#26343d','#52c9c0','#bbc9cb');return canvas.toDataURL('image/png');")
replace("function jtPaintBareHead(c,f,skin,hair){",'''function jtPaintShoePalette(c,W,base,accent,trim){
 c.save();c.translate(.88*W,.14*W);c.scale(.118*W,.096*W);
 const fill=(x,y,w,h,color)=>{c.fillStyle=color;c.fillRect(x,y,w,h)};
 const gradient=c.createLinearGradient(0,0,1,0);gradient.addColorStop(0,'#182129');gradient.addColorStop(.47,base);gradient.addColorStop(1,'#34434a');
 fill(0,0,1,1,gradient);fill(0,0,1,.20,'#10181f');fill(0,.20,1,.12,trim);fill(0,.32,1,.10,accent);
 fill(.77,.43,.23,.23,'#25323a');for(const y of [.49,.59,.69,.79])fill(.52,y,.23,.035,trim);
 fill(0,.86,1,.14,base);c.restore();
}
function jtPaintBareHead(c,f,skin,hair){''')
replace("let jtFootMeshList=null;\nfunction jtFootMeshes(){if(jtFootMeshList)return jtFootMeshList;const out=[];","const jtFootMeshCache=new Map();\nfunction jtFootMeshes(original=false){if(jtFootMeshCache.has(original))return jtFootMeshCache.get(original);const out=[];")
replace("uvs.push(tex(j<2,i));","uvs.push(original?[.88+.118*(.5+.46*zz),.14+.096*[.06,.23,.37,.56,.77,.94][j]]:tex(j<2,i));")
replace("uvs.push(tex(j===0,1));","uvs.push(original?[.94,.14+.096*(j===0?.06:.94)]:tex(j===0,1));")
replace("}jtFootMeshList=out;return out;}","}jtFootMeshCache.set(original,out);return out;}")
replace("jtFootMeshes(),jtAnatomyMeshes(),fingers,bareHead","jtFootMeshes(jtTailoredSkin(skinId)),jtAnatomyMeshes(),fingers,bareHead")
# Relax the free hand during running instead of keeping it clenched during the whole cycle.
replace("fingers=high?jtFingerMeshes()[closed?'closed':'open']:[]","fingers=high?(closed&&gait.mix>.65?[jtFingerMeshes().open[0],jtFingerMeshes().closed[1]]:jtFingerMeshes()[closed?'closed':'open']):[]")
p.write_text(s)
s=p.read_text()
replace("const p=emit;\n if(id===3)","const p=(x,y,z,w,h,d,c)=>emit(x*.79,y*.86,z,w*.79,h*.86,d,c);\n if(id===3)")
replace("const t=clamp((q[1]-.836)/.110,0,1),sx=1.10+.16*(1-t);return [q[0]*sx,.826+(q[1]-.836)*.71,q[2]*1.045]","const t=clamp((q[1]-.836)/.110,0,1),sx=.96+.025*Math.sin(t*Math.PI);return [q[0]*sx,.836+(q[1]-.836)*.82,q[2]*.98]")
replace("const torso=key==='torso';if(!torso&&t<=.55)return jtBodyProfile(key,t);","""const torso=key==='torso';if(key.startsWith('perna')){
  const base=jtBodyProfile(key,t),thigh=Math.exp(-Math.pow((t-.94)/.19,2)),calf=Math.exp(-Math.pow((t-.30)/.14,2));
  return [base[0]-.014*thigh+.009*calf,base[1]-.008*thigh+.006*calf];
 }if(!torso&&t<=.55)return jtBodyProfile(key,t);""")
replace("(key==='torso'||arm), drop=crouchDrop(a)","(key==='torso'||arm||leg), drop=crouchDrop(a)")
p.write_text(s)
