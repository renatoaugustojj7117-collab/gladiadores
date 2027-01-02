from pathlib import Path
import sys
p=Path(sys.argv[1])/'index.html';s=p.read_text()
def rep(a,b):
 global s
 assert s.count(a)==1,(a[:120],s.count(a));s=s.replace(a,b,1)
# Only the seven original unmasked looks get new procedural face paint and anatomical accessories.
fn=r'''
function jtPaintEarPalette(c,W,skin){const r=[1,3,5].map(i=>parseInt(skin.slice(i,i+2),16));for(let i=0;i<4;i++){const k=[.84,.98,1.04,.64][i];c.fillStyle='rgb('+r.map(v=>Math.round(Math.min(255,v*k))).join(',')+')';c.fillRect(W*(.90+i*.02),W*.08,W*.02,W*.035)}}
function jtPaintBareHead(c,f,skin,hair){
 const rgb=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)),col=(h,k)=>'rgb('+rgb(h).map(v=>Math.round(Math.max(0,Math.min(255,v*k)))).join(',')+')';
 const F=(x,y,w,h,v)=>{c.fillStyle=v;c.fillRect(x,y,w,h)},O=(x,y,rx,ry,v)=>{c.beginPath();c.ellipse(x,y,rx,ry,0,0,Math.PI*2);c.fillStyle=v;c.fill()},P=(pts,v)=>{c.beginPath();pts.forEach(([x,y],i)=>i?c.lineTo(x,y):c.moveTo(x,y));c.closePath();c.fillStyle=v;c.fill()};
 const Q=(x,y,rx,ry,stops)=>{c.save();c.translate(x,y);c.scale(rx,ry);const g=c.createRadialGradient(0,0,0,0,0,1);stops.forEach(([p,v])=>g.addColorStop(p,v));c.fillStyle=g;c.fillRect(-1,-1,2,2);c.restore()};
 function curve(a,b,d,e,color,w){c.beginPath();c.moveTo(...a);c.bezierCurveTo(...b,...d,...e);c.strokeStyle=color;c.lineWidth=w;c.lineCap='round';c.stroke()}
 const g=c.createLinearGradient(0,0,1,.68);g.addColorStop(0,col(skin,.90));g.addColorStop(.48,col(skin,1.065));g.addColorStop(1,col(skin,.82));F(0,0,1,1,g);
 if(f===0){
  // Facial features on the existing UV face; jaw, orbital volume and nose are geometry, not an image pasted on a cube.
  Q(.5,.33,.38,.19,[[0,'#fff0da18'],[1,'#fff0da00']]);
  for(const side of [-1,1]){const x=.5+side*.183;
   Q(x,.49,.112,.077,[[0,'#4b2e262e'],[1,'#4b2e2600']]);Q(.5+side*.25,.62,.15,.13,[[0,'#984f3e28'],[1,'#984f3e00']]);
   curve([x-.077,.410],[x-.033,.385],[x+.025,.389],[x+.071,.409],col(hair,.80),.018);
   c.beginPath();c.moveTo(x-.072,.461);c.quadraticCurveTo(x,.414,x+.072,.461);c.quadraticCurveTo(x,.493,x-.072,.461);c.fillStyle='#4e392f';c.fill();
   c.beginPath();c.moveTo(x-.057,.461);c.quadraticCurveTo(x,.432,x+.057,.461);c.quadraticCurveTo(x,.483,x-.057,.461);c.fillStyle='#d9ccbc';c.fill();
   O(x+.004,.458,.020,.017,'#513d30');O(x+.004,.458,.012,.014,'#251e19');O(x+.010,.451,.005,.004,'#d9d4c9');
   curve([x-.066,.499],[x-.03,.510],[x+.03,.510],[x+.066,.499],col(skin,.81),.006);
  }
  Q(.5,.56,.075,.16,[[0,'#ffe8bf30'],[1,'#ffe8bf00']]);Q(.5,.648,.085,.049,[[0,'#57362a30'],[1,'#57362a00']]);
  O(.467,.635,.015,.008,col(skin,.51));O(.533,.635,.015,.008,col(skin,.51));Q(.5,.614,.045,.032,[[0,'#ffdfb320'],[1,'#ffdfb300']]);
  Q(.5,.747,.13,.045,[[0,'#7b413c38'],[1,'#7b413c00']]);
  P([[.404,.724],[.454,.713],[.485,.717],[.50,.712],[.522,.718],[.55,.714],[.596,.724],[.55,.735],[.45,.735]],col(skin,.77));
  curve([.412,.725],[.456,.729],[.546,.729],[.588,.725],col(skin,.52),.007);
  Q(.50,.793,.10,.037,[[0,'#ffe2c02c'],[1,'#ffe2c000']]);Q(.50,.93,.30,.16,[[0,'#452d2531'],[1,'#452d2500']]);
  P([[0,0],[1,0],[1,.27],[.84,.235],[.69,.20],[.43,.16],[.23,.205],[.08,.27],[0,.32]],hair);
 }else if(f===1){P([[0,0],[1,0],[1,.62],[.82,.68],[.25,.67],[0,.62]],hair);Q(.5,.86,.33,.14,[[0,'#432e2528'],[1,'#432e2500']]);}
 else if(f===2||f===3){const near=f===2?0:1;P([[0,0],[1,0],[1,.30],[.76,.39],[.50,.32],[.23,.40],[0,.32]],hair);Q(.5,.52,.15,.16,[[0,col(skin,.96)],[1,col(skin,1.00)]]);Q(near,.69,.40,.28,[[0,'#51352c19'],[1,'#51352c00']]);}
 else if(f===4){const h=c.createLinearGradient(0,0,1,1);h.addColorStop(0,col(hair,.72));h.addColorStop(.45,col(hair,1.22));h.addColorStop(1,col(hair,.89));F(0,0,1,1,h);
  for(let i=0;i<37;i++){const x=i/36;curve([x-.17,-.04],[x+.20,.24],[x-.15,.65],[x+.11,1.04],col(hair,i%5===0?1.45:i%2?1.13:.76),i%5===0?.012:.006);}
 }
 if(f!==4&&f!==5){for(let i=0;i<21;i++){const u=i/20;curve([u-.08,0],[u-.08,.07],[u+.03,.14],[u,.16],col(hair,i%4===0?1.25:1.04),.005)}}
}
'''
rep('function jtOriginalAtlas(s){',fn+'\nfunction jtOriginalAtlas(s){')
# Replace exactly the head drawing blocks; all costume pixels preserved.
start=s.index('function jtOriginalAtlas(s){');end=s.index('\nfunction ',start+1)
part=s[start:end];i=part.index(' if(head){if(f===0)');j=part.index(' }else{\n for(let i=1;i<48',i)
part=part[:i]+" if(head){jtPaintBareHead(c,f,s.face,s.hair);"+part[j:];part=part.replace("return cv.toDataURL('image/png');","jtPaintEarPalette(c,W,s.face);return cv.toDataURL('image/png');");s=s[:start]+part+s[end:]
start=s.index('function jtClassicHumanAtlas(){');end=s.index('\nfunction characterTexture',start)
part=s[start:end];i=part.index('  if(head){');j=part.index('  }else if(torso){',i)
part=part[:i]+"  if(head){jtPaintBareHead(c,f,'#bb906f','#342922');\n"+part[j:];part=part.replace("c.beginPath();c.ellipse(.5,.001,.15,.062,0,0,Math.PI);c.fillStyle='#ab7c5d';c.fill();","");part=part.replace("return canvas.toDataURL('image/png');","jtPaintEarPalette(c,W,'#bb906f');return canvas.toDataURL('image/png');");s=s[:start]+part+s[end:]
# Model additional ears and sculpted short hair in actual mesh coordinates, cached by skin and LOD.
mesh=r'''
const jtBareHeadCache=new Map();
function jtBareHeadMeshes(id,high){
 if(!high||(id!=='classic'&&!jtNewCollection.some(s=>s.id===id)))return [];
 const scale=(skinShapes[id]||[1])[0],tag=id+':'+high;if(jtBareHeadCache.has(tag))return jtBareHeadCache.get(tag);
 const result=[],src=modelParts[0][1][2],tex=(f,u,v)=>{const a=src.slice(f*4,f*4+4),loX=Math.min(...a.map(q=>q[0])),hiX=Math.max(...a.map(q=>q[0])),loY=Math.min(...a.map(q=>q[1])),hiY=Math.max(...a.map(q=>q[1]));return [loX+(hiX-loX)*clamp(u,.012,.988),loY+(hiY-loY)*clamp(v,.012,.988)]};
 const N=high?24:8,M=high?5:3,ps=[],ns=[],uv=[],idx=[];
 // Tapered cap has a high front hairline, lower nape and asymmetric swept crown.
 for(let j=0;j<M;j++){const f=j/(M-1);for(let i=0;i<N;i++){
  const a=i*Math.PI*2/N,co=Math.cos(a),si=Math.sin(a),line=.55+.24*co+.025*Math.sin(a*2),t=line+(1-line)*f,p=jtBodyProfile('cabeca',t);
  const ridge=(.004+.005*Math.sin(Math.PI*f))*(.9+.2*Math.sin(a*3+.7))+.007*Math.max(0,-co);
  const sweep=.011*Math.sin(Math.PI*f)*Math.max(0,co)*(.55+.45*si),x=si*(p[0]*.83*scale+ridge)+.004*f,z=co*(p[1]*.85*scale+ridge),y=1.567+.325*t+.003+.012*f+sweep;
  ps.push([x,y,z]);ns.push(norm([si*(1-f),.18+1.1*f,co*(1-f)]));uv.push(tex(4,.5+x/.29,.5-z/.29));
 }}
 for(let j=0;j<M-1;j++)for(let i=0;i<N;i++){const a=j*N+i,b=j*N+(i+1)%N,c=b+N,d=a+N;idx.push(a,b,c,a,c,d);}
 const cap=ps.length;ps.push([.004,1.908,.001]);ns.push([0,1,0]);uv.push(tex(4,.5,.5));for(let i=0;i<N;i++)idx.push(cap,(M-1)*N+i,(M-1)*N+(i+1)%N);
 result.push(['cabeca_anatomy',[ps,ns,uv],idx]);
 // Ear pinnae: recessed center and rounded rim. No additions on hoods, masks, helmets.
 const E=high?10:6;
 for(const side of [-1,1]){
  const p=[],n=[],u=[],ix=[],baseX=jtBodyProfile('cabeca',.51)[0]*.83*scale,cy=1.732,cz=-.018;
  const rings=high?[[.94,-.009],[1,.006],[.69,.014],[.38,.007]]:[[.95,-.009],[1,.008],[.45,.007]];
  for(let j=0;j<rings.length;j++)for(let i=0;i<E;i++){const a=i*2*Math.PI/E,[r,depth]=rings[j],co=Math.cos(a),si=Math.sin(a);p.push([side*(baseX+depth),cy+.037*r*co,cz+.023*r*si+.006*r*co]);n.push(norm([side*(j===1?.65:1),co*.46,si*.46]));u.push([.91+.02*Math.min(2,j),.0975]);}
  function tri(a,b,c){if(side===1)ix.push(a,c,b);else ix.push(a,b,c)}
  for(let j=0;j<rings.length-1;j++)for(let i=0;i<E;i++){const a=j*E+i,b=j*E+(i+1)%E,c=b+E,d=a+E;tri(a,b,c);tri(a,c,d);}
  const end=p.length;p.push([side*(baseX+.006),cy,cz]);n.push([side,0,0]);u.push([.97,.0975]);for(let i=0;i<E;i++)tri(end,(rings.length-1)*E+i,(rings.length-1)*E+(i+1)%E);
  result.push(['cabeca_anatomy',[p,n,u],ix]);
 }
 jtBareHeadCache.set(tag,result);return result;
}
'''
rep('function jtLobbyGunPose(a){',mesh+'\nfunction jtLobbyGunPose(a){')
rep("fingers=high?jtFingerMeshes()[closed?'closed':'open']:[];\n for(const sourceMesh of (derived?modelParts.slice(0,6).concat(detailMeshes(skinId),jtFootMeshes(),jtAnatomyMeshes(),fingers):modelParts.concat(jtFootMeshes(),jtAnatomyMeshes(),fingers)))","fingers=high?jtFingerMeshes()[closed?'closed':'open']:[],bareHead=derived?jtBareHeadMeshes(skinId,high):[];\n for(const sourceMesh of (derived?modelParts.slice(0,6).concat(detailMeshes(skinId),jtFootMeshes(),jtAnatomyMeshes(),fingers,bareHead):modelParts.concat(jtFootMeshes(),jtAnatomyMeshes(),fingers)))")

rep("function jtHumanShape(q,key,detail=false){","function jtHumanShape(q,key,detail=false,bare=false){")
rep("z+=rim*(.035*bell(u,0,.21)*bell(t,.43,.108)+.019*bell(u,0,.15)*bell(t,.55,.17)+.018*bell(u,0,.40)*bell(t,.18,.095)+.012*bell(u,0,.38)*bell(t,.28,.05)-.019*(bell(u,.41,.19)+bell(u,-.41,.19))*bell(t,.54,.083)+.018*(bell(u,.46,.24)+bell(u,-.46,.24))*bell(t,.37,.14)+.010*(bell(u,.41,.23)+bell(u,-.41,.23))*bell(t,.63,.065));",
"z+=rim*((bare?.023:.035)*bell(u,0,.21)*bell(t,.43,.108)+(bare?.015:.019)*bell(u,0,.15)*bell(t,.55,.17)+(bare?.014:.018)*bell(u,0,.40)*bell(t,.18,.095)+.012*bell(u,0,.38)*bell(t,.28,.05)-(bare?.014:.019)*(bell(u,.41,.19)+bell(u,-.41,.19))*bell(t,.54,.083)+(bare?.014:.018)*(bell(u,.46,.24)+bell(u,-.46,.24))*bell(t,.37,.14)+.010*(bell(u,.41,.23)+bell(u,-.41,.23))*bell(t,.63,.065));")
rep("function jtRoundedNormal(n,q,key,detail){","function jtRoundedNormal(n,q,key,detail,bare=false){")
rep("sub(jtHumanShape(qb,key),jtHumanShape(qa,key)),sub(jtHumanShape(qd,key),jtHumanShape(qc,key))","sub(jtHumanShape(qb,key,false,bare),jtHumanShape(qa,key,false,bare)),sub(jtHumanShape(qd,key,false,bare),jtHumanShape(qc,key,false,bare))")
rep("const jtBareHeadCache=new Map();","const jtBareHeadCache=new Map(),jtBareNormalByVertex=new WeakMap();")
rep("jtHumanShape(shape(q),key,name.endsWith(\"_detail\"))","jtHumanShape(shape(q),key,name.endsWith(\"_detail\"),bareHead.length>0&&key==='cabeca')")
rep("const normal=(n,q)=>{let base=jtNormByVertex.get(q);if(!base){base=isFoot||anatomy?n:jtRoundedNormal(n,q,key,name.endsWith(\"_detail\"));jtNormByVertex.set(q,base);}","const normal=(n,q)=>{const bare=bareHead.length>0&&key==='cabeca'&&!anatomy&&!name.endsWith('_detail'),normalCache=bare?jtBareNormalByVertex:jtNormByVertex;let base=normalCache.get(q);if(!base){base=isFoot||anatomy?n:jtRoundedNormal(n,q,key,name.endsWith(\"_detail\"),bare);normalCache.set(q,base);}")


# The hair shell hides crown/underside tessellation; retain exact UV indexing but skip
# invisible fine triangles on those two faces, keeping total indexed budget near base.
rep("function jtHumanMesh(mesh,high=true){","function jtHumanMesh(mesh,high=true,bare=false){")
rep("for(let y=0;y<ys;y++)for(let x=0;x<xs;x++){const a=base+y*(xs+1)+x,b=a+1,d=a+xs+1,c=d+1;ii.push(a,b,c,a,c,d);}",
"const coarse=bare&&name==='cabeca'&&f>=16,sx=coarse?(high?2:xs):1,sy=coarse?(high?3:ys):1;for(let y=0;y<ys;y+=sy)for(let x=0;x<xs;x+=sx){const a=base+y*(xs+1)+x,b=a+sx,d=a+sy*(xs+1),c=d+sx;ii.push(a,b,c,a,c,d);}")
rep("jtBareNormalByVertex=new WeakMap();","jtBareNormalByVertex=new WeakMap(),jtBareHighMeshCache=new WeakMap(),jtBareLowMeshCache=new WeakMap();")
rep("const cache=high?jtHumanMeshCache:jtHumanLowMeshCache;let mesh=cache.get(sourceMesh);if(!mesh){mesh=jtHumanMesh(sourceMesh,high);cache.set(sourceMesh,mesh);}",
"const bareBase=bareHead.length>0&&sourceMesh[0]==='cabeca',cache=bareBase?(high?jtBareHighMeshCache:jtBareLowMeshCache):(high?jtHumanMeshCache:jtHumanLowMeshCache);let mesh=cache.get(sourceMesh);if(!mesh){mesh=jtHumanMesh(sourceMesh,high,bareBase);cache.set(sourceMesh,mesh);}")

p.write_text(s)
