"""V36 visual-only humanoid anatomy upgrade. Apply to extracted archive."""
from pathlib import Path
import sys
p=Path(sys.argv[1])/'index.html'
s=p.read_text()
def rep(a,b):
 global s
 assert s.count(a)==1, (a[:100],s.count(a))
 s=s.replace(a,b,1)
# More anatomical proportions, expressive silhouette, stance.
rep("if(name.endsWith('_detail')||name.endsWith('_foot'))return mesh;", "if(name.endsWith('_detail')||name.endsWith('_foot')||name.endsWith('_anatomy'))return mesh;")
rep("const xs=high?4:2,ys=high?6:4;", "const xs=high?(name==='cabeca'?10:4):2,ys=high?(name==='cabeca'?12:6):4;")
rep("if(key==='cabeca')rows=[[0,.067,.080],[.12,.124,.113],[.30,.156,.150],[.50,.181,.171],[.72,.177,.167],[.88,.141,.135],[1,.052,.055]];", "if(key==='cabeca')rows=[[0,.055,.064],[.09,.105,.100],[.23,.143,.137],[.43,.158,.155],[.64,.163,.158],[.81,.156,.152],[.93,.12,.105],[1,.045,.043]];")
rep("else if(key==='torso')rows=[[0,.216,.133],[.18,.210,.130],[.36,.191,.118],[.59,.229,.149],[.79,.283,.163],[.91,.270,.148],[1,.172,.113]];", "else if(key==='torso')rows=[[0,.191,.126],[.10,.205,.140],[.36,.181,.130],[.59,.226,.153],[.79,.267,.163],[.91,.253,.148],[1,.170,.104]];")
rep("else if(key.startsWith('braco'))rows=[[0,.049,.067],[.09,.071,.073],[.19,.058,.053],[.38,.085,.076],[.52,.078,.070],[.68,.105,.096],[.86,.112,.104],[1,.094,.086]];", "else if(key.startsWith('braco'))rows=[[0,.037,.048],[.06,.060,.048],[.15,.057,.042],[.22,.043,.042],[.39,.071,.066],[.50,.069,.070],[.70,.091,.086],[.87,.102,.095],[1,.083,.080]];")
rep("else rows=[[0,.077,.115],[.12,.097,.146],[.22,.060,.069],[.39,.100,.104],[.53,.083,.083],[.68,.109,.115],[.86,.129,.131],[1,.113,.120]];", "else rows=[[0,.064,.075],[.12,.073,.083],[.22,.070,.074],[.39,.088,.094],[.51,.085,.089],[.69,.115,.117],[.87,.133,.128],[1,.119,.119]];")
rep("const f=mag>1e-7?r/mag:0,foot=key.startsWith('perna')?Math.max(0,1-t/.22)*.068:0;", "const f=mag>1e-7?r/mag:0;")
rep("const x=cx+nx*f*p[0]*(head?.80:1)-(arm?Math.sign(cx)*.028*Math.max(0,(t-.62)/.38):0),z=nz*f*p[1]*(head?.86:1)+foot;\n const y=head?1.49+(q[1]-lo)*.90:leg?q[1]*1.075:key==='torso'?.80+(q[1]-.75)*.96:q[1];\n if(detail){const k=.62;return [q[0]*(1-k)+x*k,q[1]*(1-k)+y*k,q[2]*(1-k)+z*k]}",
"""const bell=(x,m,w)=>Math.exp(-((x-m)/w)**2);
 const sign=Math.sign(cx),stance=leg?sign*(.018+.045*(1-t)):0;
 let x=cx+nx*f*p[0]*(head?.83:1)-(arm?sign*.047*Math.max(0,(t-.62)/.38):0)+stance,z=nz*f*p[1]*(head?.85:1);
 // Three-dimensional chin, cheekbones, orbital recess, brow, nose bridge and tip.
 if(head&&nz>.6){const u=nx,rim=clamp((1-Math.abs(u))/.15,0,1);
  z+=rim*(.044*bell(u,0,.22)*bell(t,.43,.11)+.024*bell(u,0,.17)*bell(t,.56,.18)+.014*bell(u,0,.44)*bell(t,.20,.10)-.013*(bell(u,.43,.18)+bell(u,-.43,.18))*bell(t,.54,.075)+.014*(bell(u,.45,.24)+bell(u,-.45,.24))*bell(t,.36,.13));
 }
 if(head&&Math.abs(nx)>.8)x+=Math.sign(nx)*.022*bell(t,.47,.17)*bell(nz,-.10,.32);
 const y=head?1.57+(q[1]-lo)*.72:leg?q[1]*1.20:key==='torso'?.89+(q[1]-.75)*.83:q[1];
 if(detail){const k=.50;return [q[0]*(1-k)+x*k,q[1]*(1-k)+y*k,q[2]*(1-k)+z*k]}""".replace("Math.exp(-((x-m)/w)**2)","Math.exp(-Math.pow((x-m)/w,2))"))
# Keep shoe aligned with the widened stance; lower and more anatomical footwear.
rep("const cx=side*.125,pts=[],normals=[],uvs=[],idx=[],N=12;", "const cx=side*.185,pts=[],normals=[],uvs=[],idx=[],N=12;")
rep("const rings=[{y:.006,x:.095,z:.176,off:.093},{y:.035,x:.106,z:.187,off:.095},{y:.091,x:.103,z:.177,off:.088},{y:.132,x:.076,z:.116,off:.026},{y:.172,x:.061,z:.073,off:.008}];", "const rings=[{y:.006,x:.080,z:.146,off:.070},{y:.028,x:.090,z:.156,off:.070},{y:.076,x:.086,z:.149,off:.064},{y:.126,x:.073,z:.095,off:.021},{y:.176,x:.067,z:.073,off:.006}];")
# Neck and thumb have real topology and share existing texture atlas; no new skin id
insert="""let jtAnatomyList=null;
function jtAnatomyMeshes(){
 if(jtAnatomyList)return jtAnatomyList;
 const out=[];
 const sample=(key,face,u,v)=>{const a=modelParts.find(m=>m[0]===key)[1][2].slice(face*4,face*4+4),loX=Math.min(...a.map(p=>p[0])),hiX=Math.max(...a.map(p=>p[0])),loY=Math.min(...a.map(p=>p[1])),hiY=Math.max(...a.map(p=>p[1]));return [loX+(hiX-loX)*u,loY+(hiY-loY)*v];};
 const ring=(key,rows,tex)=>{
  const pts=[],normals=[],uvs=[],idx=[],N=12;
  for(let j=0;j<rows.length;j++){const [y,x,z,cx,cz]=rows[j];for(let i=0;i<N;i++){const t=i*2*Math.PI/N,co=Math.cos(t),si=Math.sin(t);pts.push([cx+x*co,y,cz+z*si]);normals.push(norm([co,j===0?-.35:j===rows.length-1?.35:0,si]));uvs.push(tex(j,i));}}
  for(let j=0;j<rows.length-1;j++)for(let i=0;i<N;i++){const a=j*N+i,b=j*N+(i+1)%N,c=(j+1)*N+(i+1)%N,d=(j+1)*N+i;idx.push(a,b,c,a,c,d);}
  for(const j of [0,rows.length-1]){const [y,x,z,cx,cz]=rows[j],center=pts.length;pts.push([cx,y,cz]);normals.push([0,j===0?-1:1,0]);uvs.push(tex(j,0));for(let i=0;i<N;i++){const a=j*N+i,b=j*N+(i+1)%N;if(j===0)idx.push(center,a,b);else idx.push(center,b,a);}}
  out.push([key+'_anatomy',[pts,normals,uvs],idx]);};
 // Separate neck atop the jacket; sample the face at the jaw, including masked skins.
 ring('cabeca',[[1.49,.103,.086,0,0],[1.54,.073,.067,0,0],[1.59,.073,.071,0,-.004],[1.63,.076,.074,0,-.006]],(j,i)=>sample('cabeca',0,.42+.16*(i%3)/2,.86+j*.025));
 ring('torso',[[.836,.166,.094,0,0],[.865,.232,.135,0,0],[.901,.230,.139,0,0],[.946,.188,.124,0,0]],(j,i)=>sample('perna_direita',0,.33+.22*(i%3)/2,.08+j*.04));
 // A separate opposable thumb, attached at the wrist; the other fingers share the palm mesh.
 for(const [key,side] of [['braco_direito',-1],['braco_esquerdo',1]])ring(key,[[.785,.013,.015,side*.329,.027],[.807,.024,.023,side*.321,.034],[.847,.021,.023,side*.324,.023],[.879,.009,.012,side*.337,.010]],(j,i)=>sample(key,0,.36+.22*(i%3)/2,.87+j*.025));
 jtAnatomyList=out;return out;
}
"""
rep("function jtLobbyGunPose(a){",insert+"function jtLobbyGunPose(a){")
rep("detailMeshes(skinId),jtFootMeshes()):modelParts.concat(jtFootMeshes())", "detailMeshes(skinId),jtFootMeshes(),jtAnatomyMeshes()):modelParts.concat(jtFootMeshes(),jtAnatomyMeshes())")
rep("const isFoot=name.endsWith('_foot');let key=name.replace('_camada2','').replace('_detail','').replace('_foot','')", "const isFoot=name.endsWith('_foot'),anatomy=name.endsWith('_anatomy');let key=name.replace('_camada2','').replace('_detail','').replace('_foot','').replace('_anatomy','')")
rep("perna_direita:[-.125,.805,0],perna_esquerda:[.125,.805,0]", "perna_direita:[-.145,.90,0],perna_esquerda:[.145,.90,0]")
rep("u[0]=p[0]+(u[0]-p[0])*.94+sg*(a===hero?.022:.008);", "u[0]=sg*.125+(u[0]-sg*.125)*.98;")
rep("if(isFoot)return q;let v=jtShapeByVertex", "if(isFoot||anatomy)return q;let v=jtShapeByVertex")
rep("base=isFoot?n:jtRoundedNormal", "base=isFoot||anatomy?n:jtRoundedNormal")
rep("!name.endsWith('_detail')&&!isFoot?uv.map", "!name.endsWith('_detail')&&!isFoot&&!anatomy?uv.map")
# transform crouching elongated legs in the same normalized skeletal space
rep("const k=kneeGeometry(q,a);const delta=sub(v,q);v=add(k,delta);", "const scaled=[v[0],v[1]/1.20,v[2]],k=kneeGeometry(scaled,a);v=[k[0],k[1]*1.20,k[2]];")
# Improve continuous elbow blend for each segment so mesh doesn't twist at joint
rep("const shoulder=avatarLocal(a,side*.342,1.45+bodyBob(a),0);", "const shoulder=avatarLocal(a,side*.285,1.435+bodyBob(a),0);")
rep("const elbow=S(M(S(shoulder,hand),.5),S([0,-.14,0],M(g.right,side*.065)));", "const elbow=S(M(S(shoulder,hand),.5),S([0,-.115,0],M(g.right,side*.085)));")
rep("if(t<=.5){center=S(shoulder,M(D(elbow,shoulder),2*t));axis=N(D(shoulder,elbow));}else{center=S(elbow,M(D(hand,elbow),2*t-1));axis=N(D(elbow,hand));}", "if(t<=.5){center=S(shoulder,M(D(elbow,shoulder),2*t));}else{center=S(elbow,M(D(hand,elbow),2*t-1));}const blend=clamp((t-.35)/.30,0,1);axis=N(S(M(N(D(elbow,shoulder)),1-blend),M(N(D(hand,elbow)),blend)));")
# Classic material upgrade: adjust only original atlas; existing purchased skin materials unaffected.
a=s.index("function jtClassicHumanAtlas()")
b=s.index("function characterTexture",a)
seg=s[a:b]
# More realistic hairstyle, natural eyebrows, narrower eye highlights, facial structure.
seg=seg.replace("canvas.width=canvas.height=512;const c=canvas.getContext('2d'),W=512", "canvas.width=canvas.height=1024;const c=canvas.getContext('2d'),W=1024")
seg=seg.replace("path([[0,0],[1,0],[1,.31],[.83,.21],[.68,.29],[.49,.18],[.32,.3],[.16,.23],[0,.34]],'#241e1b');", "path([[0,0],[1,0],[1,.29],[.88,.23],[.67,.22],[.47,.18],[.26,.20],[.11,.27],[0,.36]],'#25201d');")
seg=seg.replace("for(let i=0;i<9;i++){c.beginPath();c.moveTo(i/8,0);c.quadraticCurveTo(i/8-.08,.11,i/8+.025,.24);c.strokeStyle=i%2?'#372b26':'#514037';c.lineWidth=.015;c.stroke();}", "for(let i=0;i<36;i++){const u=i/35;c.beginPath();c.moveTo(u-.12,0);c.quadraticCurveTo(u-.12,.09,u,.20+.025*Math.cos(i*.5));c.strokeStyle=i%3?'#352b25':'#514035';c.lineWidth=.005;c.stroke();}")
seg=seg.replace("for(const e of [.26,.61]){path([[e-.04,.40],[e+.16,.38],[e+.18,.415],[e-.02,.44]],'#52352b');oval(e+.065,.46,.082,.036,'#42302b');oval(e+.07,.459,.065,.025,'#e6ded0');oval(e+.075,.458,.029,.026,'#4c3729');oval(e+.082,.450,.009,.009,'#f9f9ed');}", "for(const e of [.25,.62]){path([[e-.04,.407],[e+.15,.392],[e+.16,.414],[e-.02,.437]],'#4d3329');oval(e+.065,.461,.083,.026,'#573b30');oval(e+.07,.461,.062,.019,'#dbcbb8');oval(e+.075,.459,.027,.020,'#372e24');oval(e+.081,.453,.006,.007,'#e6ded1');}")
seg=seg.replace("path([[.50,.42],[.42,.62],[.54,.65],[.59,.61]],'#ad7657');path([[.49,.51],[.48,.60],[.53,.61]],'#dca889');oval(.5,.71,.14,.026,'#875143');path([[.39,.70],[.50,.715],[.61,.70],[.53,.737],[.46,.737]],'#653c36');", "oval(.47,.60,.05,.036,'#b68161');oval(.54,.60,.05,.036,'#bd8867');oval(.465,.628,.019,.010,'#654235');oval(.535,.628,.019,.010,'#654235');oval(.5,.719,.092,.017,'#9b6754');path([[.408,.710],[.50,.716],[.592,.710],[.54,.724],[.46,.724]],'#663f34');")
# Material palette more civilian dark bomber, amber trim, charcoal denim, gloves.
for old,new in {'#45616e':'#43484d','#223c49':'#21272c','#17252e':'#12171d','#18282e':'#181e23','#101f28':'#0c1218','#78929c':'#83898d','#496b78':'#424a50','#68929e':'#ae7e36','#426574':'#535960','#263c48':'#343b41','#182b35':'#161b20','#536a75':'#353c42','#547b86':'#927746','#384f5a':'#43474b','#253943':'#2d3136','#18272d':'#161b21','#72949d':'#62686b'}.items():seg=seg.replace(old,new)
# Fine weave and amber piping away from eyes. Ensure deterministic.
seg=seg.replace("}else if(torso){", "}else if(torso){")
pos=seg.rfind("c.restore()")
assert pos>=0
seg=seg[:pos]+"""if(!head){for(let i=1;i<62;i++){c.fillStyle=i%2?'#ffffff0b':'#0000000b';c.fillRect(i/62,0,.004,1);}for(let j=1;j<39;j++){c.fillStyle='#ffffff08';c.fillRect(0,j/39,1,.003);}if(arm&&f===0){fill(.18,.16,.64,.025,'#d2a459');fill(.30,.23,.4,.10,'#23282c');fill(.36,.25,.28,.02,'#c9984d');}if(torso&&f===0){fill(.11,.18,.21,.03,'#d09b4d');fill(.13,.222,.17,.012,'#e0d4b9');}if(leg&&f===0){fill(.20,.45,.60,.014,'#555a60');fill(.20,.48,.60,.009,'#181a1d');}}
  """+seg[pos:]
s=s[:a]+seg+s[b:]
# add version indicator to UI (avoid startup anchors)
rep("V36 · DUELO 2V2 + TERMINAL + CORREIO", "V36 · PERSONAGEM 3D + DUELO 2V2")
# Sculpted normals on the small facial features, using tangent gradients on the existing UV surface.
rep("if(m<.05||Math.abs(n[1])>.9)return n;const p=jtBodyProfile", "if(m<.05||Math.abs(n[1])>.9)return n;if(key==='cabeca'){const e=.001,axis=Math.abs(n[0])>.9?2:0,qa=q.slice(),qb=q.slice(),qc=q.slice(),qd=q.slice();qa[axis]-=e;qb[axis]+=e;qc[1]-=e;qd[1]+=e;let g=cross(sub(jtHumanShape(qb,key),jtHumanShape(qa,key)),sub(jtHumanShape(qd,key),jtHumanShape(qc,key)));if(dot(g,n)<0)g=mul(g,-1);if(Math.hypot(...g)>1e-8)return norm(g);}const p=jtBodyProfile")
rep("cam=[0,1.58,w/h<1?5.1:3.65];dir=norm(sub([0,1.04,0],cam))", "cam=[0,1.52,w/h<1?5.1:3.25];dir=norm(sub([0,1.03,0],cam))")
# Make the hairline and sideburns continuous across the head's UV islands.
rep("}else if(f===2||f===3){fill(0,0,1,1,grad(0,0,0,1,[[0,'#241c1a'],[.31,'#493329'],[.33,'#b78b70'],[1,'#a77556']]));oval(.5,.51,.17,.14,'#a97c5e');oval(.53,.52,.075,.095,'#825a43');}", "}else if(f===2||f===3){fill(0,0,1,1,grad(0,0,0,1,[[0,'#28221e'],[.29,'#504037'],[.32,'#b78b70'],[1,'#a77556']]));const u=f===2?.92:.08;path([[0,0],[1,0],[1,.30],[u,.42],[u,.61],[u-.05*(f===2?1:-1),.59],[u-.09*(f===2?1:-1),.38],[.5,.27],[0,.32]],'#322a25');oval(.5,.52,.135,.135,'#aa795b');oval(.52,.53,.070,.090,'#84583f');oval(.5,.50,.040,.062,'#c08c68');}else if(f===1){fill(0,0,1,1,grad(0,0,0,1,[[0,'#29221d'],[.66,'#342a23'],[.79,'#795940'],[.83,'#ac795d'],[1,'#9f6d53']]));for(let i=0;i<25;i++){c.beginPath();c.moveTo(i/25,0);c.quadraticCurveTo(i/25+.06,.3,i/25,.72);c.strokeStyle=i%3?'#3a3028':'#574438';c.lineWidth=.006;c.stroke();}}else if(f===4){fill(0,0,1,1,grad(0,0,1,1,[[0,'#2e2521'],[.40,'#4b3b2f'],[1,'#221d1a']]));for(let i=0;i<32;i++){c.beginPath();c.moveTo(i/32,0);c.quadraticCurveTo(i/32-.10,.5,i/32+.04,1);c.strokeStyle='#241f1a66';c.lineWidth=.008;c.stroke();}}")
p.write_text(s)
