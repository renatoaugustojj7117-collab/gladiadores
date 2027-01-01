'use strict';
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const file=process.argv[2]||'v35-online/index.html';let s=fs.readFileSync(file,'utf8');
function one(a,b){assert.equal(s.split(a).length,2,'Unexpected anchor: '+a.slice(0,100));s=s.replace(a,b)}
const start=s.indexOf('function jtHumanShape('),end=s.indexOf('function jtMotionPose(',start);assert(start>=0&&end>start);
const profile=`
function jtBodyProfile(key,t){
 t=clamp(t,0,1);let rows;
 if(key==='cabeca')rows=[[0,.067,.080],[.12,.124,.113],[.30,.156,.150],[.50,.181,.171],[.72,.177,.167],[.88,.141,.135],[1,.052,.055]];
 else if(key==='torso')rows=[[0,.216,.133],[.18,.210,.130],[.36,.191,.118],[.59,.229,.149],[.79,.290,.163],[.91,.290,.148],[1,.172,.113]];
 else if(key.startsWith('braco'))rows=[[0,.049,.067],[.09,.071,.073],[.19,.058,.053],[.38,.085,.076],[.52,.078,.070],[.68,.105,.096],[.86,.124,.107],[1,.094,.086]];
 else rows=[[0,.077,.115],[.12,.097,.146],[.22,.060,.069],[.39,.100,.104],[.53,.083,.083],[.68,.109,.115],[.86,.129,.131],[1,.113,.120]];
 let i=1;while(i<rows.length-1&&t>rows[i][0])i++;const a=rows[i-1],b=rows[i],f=clamp((t-a[0])/(b[0]-a[0]),0,1);return [a[1]+(b[1]-a[1])*f,a[2]+(b[2]-a[2])*f];
}
function jtBodyBase(key){const sign=key.endsWith('direito')||key.endsWith('direita')?-1:1;if(key==='cabeca')return [0,1.5,.50,.25,.25];if(key==='torso')return [0,.75,.75,.25,.125];if(key.startsWith('braco'))return [sign*.375,.75,.75,.125,.125];return [sign*.125,0,.75,.125,.125];}
function jtHumanShape(q,key,detail=false){
 if(!['cabeca','torso','braco_direito','braco_esquerdo','perna_direita','perna_esquerda'].includes(key))return q.slice();
 const [cx,lo,height,rx,rz]=jtBodyBase(key),t=clamp((q[1]-lo)/height,0,1),p=jtBodyProfile(key,t),nx=(q[0]-cx)/rx,nz=q[2]/rz,mag=Math.hypot(nx,nz),r=Math.max(Math.abs(nx),Math.abs(nz));
 // Rounded cross-sections; preserve surface UVs and excess volume for accessories.
 const f=mag>1e-7?r/mag:0,foot=key.startsWith('perna')?Math.max(0,1-t/.22)*.068:0;
 const arm=key.startsWith('braco'),leg=key.startsWith('perna'),head=key==='cabeca';
 const x=cx+nx*f*p[0]*(head?.80:1)-(arm?Math.sign(cx)*.028*Math.max(0,(t-.62)/.38):0),z=nz*f*p[1]*(head?.86:1)+foot;
 const y=head?1.49+(q[1]-lo)*.90:leg?q[1]*1.075:key==='torso'?.80+(q[1]-.75)*.96:q[1];
 if(detail){const k=.62;return [q[0]*(1-k)+x*k,q[1]*(1-k)+y*k,q[2]*(1-k)+z*k]}
 return [x,y,z];
}
function jtRoundedNormal(n,q,key,detail){
 if(detail||!['cabeca','torso','braco_direito','braco_esquerdo','perna_direita','perna_esquerda'].includes(key))return n;
 const [cx,lo,height,rx,rz]=jtBodyBase(key),t=clamp((q[1]-lo)/height,0,1),nx=(q[0]-cx)/rx,nz=q[2]/rz,m=Math.hypot(nx,nz);
 if(m<.05||Math.abs(n[1])>.9)return n;const p=jtBodyProfile(key,t),a=jtBodyProfile(key,Math.max(0,t-.035)),b=jtBodyProfile(key,Math.min(1,t+.035)),u=nx/m,v=nz/m,dy=-(u*u*(b[0]-a[0])+v*v*(b[1]-a[1]))/(Math.max(.035,Math.min(1,t+.035)-Math.max(0,t-.035))*height);
 return norm([u/p[0],dy/Math.max(p[0],p[1]),v/p[1]]);
}
`;
s=s.slice(0,start)+profile+s.slice(end);
one('const f=Math.floor(k/32)*4,face=original.slice(f,f+4),q=uv[k];','const f=Math.floor(k/(uv.length/6))*4,face=original.slice(f,f+4),q=uv[k];');
one('function jtHumanMesh(mesh){','function jtHumanMesh(mesh,high=true){');
one('for(let y=0;y<4;y++)for(let x=0;x<2;x++){','const xs=high?4:2,ys=high?6:4;for(let y=0;y<ys;y++)for(let x=0;x<xs;x++){');
one('[[x/2,y/4],[(x+1)/2,y/4],[(x+1)/2,(y+1)/4],[x/2,(y+1)/4]]','[[x/xs,y/ys],[(x+1)/xs,y/ys],[(x+1)/xs,(y+1)/ys],[x/xs,(y+1)/ys]]');
one('const jtHumanMeshCache=new WeakMap();','const jtHumanMeshCache=new WeakMap(),jtHumanLowMeshCache=new WeakMap(),jtShapeByVertex=new WeakMap(),jtNormByVertex=new WeakMap();');
one('let mesh=jtHumanMeshCache.get(sourceMesh);if(!mesh){mesh=jtHumanMesh(sourceMesh);jtHumanMeshCache.set(sourceMesh,mesh);}','const high=!jtSquadActive||a===player||a===hero;const cache=high?jtHumanMeshCache:jtHumanLowMeshCache;let mesh=cache.get(sourceMesh);if(!mesh){mesh=jtHumanMesh(sourceMesh,high);cache.set(sourceMesh,mesh);}');
one('if(gripAttached)return jtGripArm(a,g,sg,human(q),n);let base=n;if(!name.endsWith("_detail")&&key==="cabeca"){const h=human(q);base=norm([h[0]/.175,(h[1]-1.725)/.225,h[2]/.195]);}','let base=jtRoundedNormal(n,q,key,name.endsWith("_detail"));if(gripAttached)return jtGripArm(a,g,sg,human(q),base);');
one('const human=q=>jtHumanShape(shape(q),key,name.endsWith("_detail"));','const human=q=>{let v=jtShapeByVertex.get(q);if(!v){v=new Map();jtShapeByVertex.set(q,v);}const tag=skinId+":"+(a===hero?1:0);if(!v.has(tag))v.set(tag,jtHumanShape(shape(q),key,name.endsWith("_detail")));return v.get(tag)};');
one('let base=jtRoundedNormal(n,q,key,name.endsWith("_detail"));','let base=jtNormByVertex.get(q);if(!base){base=jtRoundedNormal(n,q,key,name.endsWith("_detail"));jtNormByVertex.set(q,base);}');
one('const tris=meshTriangles(mesh,coords,leg&&crouch>0,derived);','const tris=meshTriangles(mesh,coords,leg&&crouch>0,derived?("skin:"+skinImage.naturalWidth+":"+skinImage.naturalHeight):false);');
one('perna_direita:[-.125,.75,0],perna_esquerda:[.125,.75,0]','perna_direita:[-.125,.805,0],perna_esquerda:[.125,.805,0]');
one('const t=(1.45-q[1])/.63;','const t=clamp((1.49-q[1])/.70,-.03,1.07);');
one('const shoulder=avatarLocal(a,side*.375,1.45+bodyBob(a),0);','const shoulder=avatarLocal(a,side*.357,1.45+bodyBob(a),0);');
one("const hand=side===1?g.grip:g.at(-.075,-.055,weapons[g.id].pistol?.025:.19);","const hand=side===1?g.at(.012,-.045,.015):g.at(-.064,-.038,weapons[g.id].pistol?.035:Math.min(.28,g.length*.34));");
one('M(axis,n[1])','M(axis,-n[1])');
// Native, high-resolution classic atlas: keep original ID/ownership and other textures.
const atlas=`
function jtClassicHumanAtlas(){
 const canvas=document.createElement('canvas');canvas.width=canvas.height=512;const c=canvas.getContext('2d'),W=512;
 function fill(x,y,w,h,col){c.fillStyle=col;c.fillRect(x,y,w,h)}
 function path(pts,col){c.beginPath();pts.forEach(([x,y],i)=>i?c.lineTo(x,y):c.moveTo(x,y));c.closePath();c.fillStyle=col;c.fill()}
 function oval(x,y,rx,ry,col){c.beginPath();c.ellipse(x,y,rx,ry,0,0,Math.PI*2);c.fillStyle=col;c.fill();}
 function grad(x,y,xx,yy,stops){let g=c.createLinearGradient(x,y,xx,yy);stops.forEach(([p,v])=>g.addColorStop(p,v));return g;}
 for(const [part,[p,n,uv]] of modelParts.slice(0,6))for(let f=0;f<6;f++){
  const a=uv.slice(f*4,f*4+4),x=Math.round(Math.min(...a.map(v=>v[0]))*W),y=Math.round(Math.min(...a.map(v=>v[1]))*W),w=Math.round(Math.max(...a.map(v=>v[0]))*W)-x,h=Math.round(Math.max(...a.map(v=>v[1]))*W)-y;
  c.save();c.translate(x,y);c.scale(w,h);c.beginPath();c.rect(0,0,1,1);c.clip();
  const head=part==='cabeca',torso=part==='torso',arm=part.startsWith('braco'),leg=part.startsWith('perna');
  fill(0,0,1,1,head?(f===0||f===2||f===3?'#bb906f':'#241c1a'):torso?'#263b48':arm?'#2e4a5a':'#26343d');
  if(head){
   if(f===0){fill(0,0,1,1,grad(0,0,1,.9,[[0,'#966c52'],[.44,'#d4a17e'],[1,'#9b7157']]));path([[0,0],[1,0],[1,.31],[.83,.21],[.68,.29],[.49,.18],[.32,.3],[.16,.23],[0,.34]],'#241e1b');
    for(let i=0;i<9;i++){c.beginPath();c.moveTo(i/8,0);c.quadraticCurveTo(i/8-.08,.11,i/8+.025,.24);c.strokeStyle=i%2?'#372b26':'#514037';c.lineWidth=.015;c.stroke();}
    for(const e of [.26,.61]){path([[e-.04,.40],[e+.16,.38],[e+.18,.415],[e-.02,.44]],'#52352b');oval(e+.065,.46,.082,.036,'#42302b');oval(e+.07,.459,.065,.025,'#e6ded0');oval(e+.075,.458,.029,.026,'#4c3729');oval(e+.082,.450,.009,.009,'#f9f9ed');}
    path([[.50,.42],[.42,.62],[.54,.65],[.59,.61]],'#ad7657');path([[.49,.51],[.48,.60],[.53,.61]],'#dca889');oval(.5,.71,.14,.026,'#875143');path([[.39,.70],[.50,.715],[.61,.70],[.53,.737],[.46,.737]],'#653c36');
    fill(0,.78,1,.22,grad(0,.78,0,1,[[0,'#b18165'],[1,'#956951']]));
   }else if(f===2||f===3){fill(0,0,1,1,grad(0,0,0,1,[[0,'#241c1a'],[.31,'#493329'],[.33,'#b78b70'],[1,'#a77556']]));oval(.5,.51,.17,.14,'#a97c5e');oval(.53,.52,.075,.095,'#825a43');}
  }else if(torso){
   fill(0,0,1,1,grad(0,0,1,1,[[0,'#45616e'],[.45,'#223c49'],[1,'#17252e']]));
   if(f===0||f===1){path([[.15,0],[.23,.02],[.35,.37],[.27,.97],[.16,1],[.20,.41]],'#18282e');path([[.85,0],[.77,.02],[.65,.37],[.73,.97],[.84,1],[.80,.41]],'#18282e');fill(.47,.04,.06,.90,'#101f28');fill(.49,.04,.013,.9,'#78929c');for(const x of [.22,.58]){fill(x,.37,.2,.28,'#253e48');fill(x,.38,.2,.025,'#68929e');fill(x,.65,.2,.02,'#13262d');}path([[.07,.12],[.36,.04],[.37,.15],[.13,.25]],'#496b78');path([[.93,.12],[.64,.04],[.63,.15],[.87,.25]],'#496b78');if(f===1){fill(.32,.24,.36,.27,'#1c313c');fill(.35,.26,.3,.022,'#5e8592');}}
   fill(0,.92,1,.08,'#18232a');
  }else if(arm){fill(0,0,1,1,grad(0,0,1,1,[[0,'#426574'],[.55,'#263c48'],[1,'#182b35']]));fill(0,.07,1,.08,'#536a75');fill(.15,.45,.07,.33,'#547b86');fill(0,.77,1,.04,'#14292f');fill(0,.81,1,.19,grad(0,.81,1,1,[[0,'#32464c'],[1,'#162329']]));}
  else if(leg){fill(0,0,1,1,grad(0,0,1,1,[[0,'#384f5a'],[.5,'#253943'],[1,'#18272d']]));fill(.12,.05,.04,.62,'#72949d');fill(.70,.16,.17,.36,'#1a2c34');fill(.71,.2,.15,.022,'#4d6c75');fill(0,.58,1,.055,'#324952');fill(0,.84,1,.16,'#15222a');fill(0,.965,1,.035,'#62818b');}
  c.restore();
 }
 return canvas.toDataURL('image/png');
}
`;
one('function characterTexture(id)',atlas+'\nfunction characterTexture(id)');
one("im.src=jtSpec?jtReferenceAtlas(jtSpec):previewAssets['assets/skins_v25/'+id+'.png'];","im.src=id==='classic'?jtClassicHumanAtlas():jtSpec?jtReferenceAtlas(jtSpec):previewAssets['assets/skins_v25/'+id+'.png'];");
one('function detailMeshes(id){if(detailMeshCache.has(id))','function detailMeshes(id){if(id==="classic")return [];if(detailMeshCache.has(id))');
// Smooth original textures instead of pixelated point sampling. UV insets remain.
const n=(s.match(/gl\.texParameteri\(gl\.TEXTURE_2D,k,gl\.NEAREST\)/g)||[]).length;assert(n===2);s=s.replaceAll('gl.texParameteri(gl.TEXTURE_2D,k,gl.NEAREST)','gl.texParameteri(gl.TEXTURE_2D,k,gl.LINEAR)');
one('float shade=.83+.17*max(0.,dot(normalize(normal),normalize(vec3(-.3,.8,.65))));','float shade=.69+.31*max(0.,dot(normalize(normal),normalize(vec3(-.3,.8,.65))));');
one('V36 · 4V4 + ARSENAL + EMOTES','V36 · HUMANOIDE + 4V4 + EMOTES');
for(const m of s.matchAll(/<script(?:\s[^>]*)?>([\s\S]*?)<\/script>/gi))if(m[1].trim())new vm.Script(m[1]);
fs.writeFileSync(file,s);console.log('PASS humanoid proportions, rounded mesh, original high-res classic skin and grip syntax');
