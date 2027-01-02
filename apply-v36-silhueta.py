from pathlib import Path
import sys
p=Path(sys.argv[1])/'index.html';s=p.read_text()
def rep(a,b):
 global s
 assert s.count(a)==1,(a[:100],s.count(a))
 s=s.replace(a,b,1)
# Original clothing silhouette. No extra triangles or gameplay geometry. The older
# shape stays intact for skins with the original accessory overlays and distant LOD.
profiles=r'''
const jtTailoredNormalCache=new WeakMap();
function jtTailoredProfile(key,t){
 const torso=key==='torso';if(!torso&&t<=.55)return jtBodyProfile(key,t);
 const rows=torso?[[0,.219,.138],[.12,.211,.140],[.32,.190,.132],[.51,.201,.143],[.70,.228,.158],[.84,.255,.149],[.94,.264,.130],[1,.238,.106]]:
 [[.55,.065,.06725],[.64,.077,.074],[.72,.084,.080],[.82,.087,.084],[.90,.077,.076],[.96,.047,.049],[1,.014,.018]];
 let i=1;while(i<rows.length-1&&t>rows[i][0])i++;
 const a=rows[i-1],b=rows[i],h=clamp((t-a[0])/(b[0]-a[0]),0,1),smooth=h*h*(3-2*h);
 return [a[1]+(b[1]-a[1])*smooth,a[2]+(b[2]-a[2])*smooth];
}
function jtTailoredSkin(id){return id==='classic'||jtNewCollection.some(s=>s.id===id);}
'''
rep('function jtHumanShape(q,key,detail=false,bare=false){',profiles+'\nfunction jtHumanShape(q,key,detail=false,bare=false,tailored=false){')
rep('p=jtBodyProfile(key,t),nx=(q[0]-cx)/rx,nz=q[2]/rz,mag=', 'p=tailored?jtTailoredProfile(key,t):jtBodyProfile(key,t),nx=(q[0]-cx)/rx,nz=q[2]/rz,mag=')
# Sloped trapezius, rounded top of arm, chest and back not a flat block.
rep("if(key==='torso')y-=.040*nx*nx*clamp((t-.80)/.20,0,1);\n if(arm)y-=.044*clamp((t-.82)/.18,0,1)*Math.min(1,nx*nx+.40*nz*nz);",
"""if(key==='torso'){
  if(tailored){
   const rim=clamp((t-.65)/.35,0,1);
   y-=(.052*nx*nx+.017*nz*nz)*rim*rim;
   z+=Math.sign(nz)*(.009*bell(t,.70,.21)*bell(Math.abs(nx),.42,.33)-.005*bell(t,.92,.10)*bell(nx,0,.40));
  }else y-=.040*nx*nx*clamp((t-.80)/.20,0,1);
 }
 if(arm){
  if(tailored){const k=clamp((t-.88)/.12,0,1);y-=.024*clamp((t-.84)/.16,0,1)*Math.min(1,nx*nx+.65*nz*nz)+.033*k*k;x-=sign*.012*k;}
  else y-=.044*clamp((t-.82)/.18,0,1)*Math.min(1,nx*nx+.40*nz*nz);
 }""")
# Match the surface normals to new curved topology, including top surfaces. All
# normals are baked in the existing per-vertex cache; no extra per-frame sampling.
rep('function jtRoundedNormal(n,q,key,detail,bare=false){','function jtRoundedNormal(n,q,key,detail,bare=false,tailored=false){')
rep("if(n[1]>.9&&(key==='torso'||key.startsWith('braco')))return norm([nx*.29,1,nz*.14]);",
"""if(tailored){
  const e=.001,axisA=Math.abs(n[0])>.9?2:0,axisB=Math.abs(n[1])>.9?2:1;
  const qa=q.slice(),qb=q.slice(),qc=q.slice(),qd=q.slice();qa[axisA]-=e;qb[axisA]+=e;qc[axisB]-=e;qd[axisB]+=e;
  let g=cross(sub(jtHumanShape(qb,key,false,false,true),jtHumanShape(qa,key,false,false,true)),sub(jtHumanShape(qd,key,false,false,true),jtHumanShape(qc,key,false,false,true)));
  if(dot(g,n)<0)g=mul(g,-1);if(Math.hypot(...g)>1e-8)return norm(g);
 }
 if(n[1]>.9&&(key==='torso'||key.startsWith('braco')))return norm([nx*.29,1,nz*.14]);""")
# Scope by original non-armored clothes and existing close pose. Keep hand geometry/foot and head unchanged.
rep("const leg=key.startsWith('perna'),arm=key.startsWith('braco'), drop=crouchDrop(a)","const leg=key.startsWith('perna'),arm=key.startsWith('braco'),tailored=high&&derived&&jtTailoredSkin(skinId)&&!anatomy&&!name.endsWith('_detail')&&(key==='torso'||arm), drop=crouchDrop(a)")
rep("jtHumanShape(shape(q),key,name.endsWith(\"_detail\"),bareHead.length>0&&key==='cabeca')","jtHumanShape(shape(q),key,name.endsWith(\"_detail\"),bareHead.length>0&&key==='cabeca',tailored)")
rep("normalCache=bare?jtBareNormalByVertex:jtNormByVertex","normalCache=bare?jtBareNormalByVertex:tailored?jtTailoredNormalCache:jtNormByVertex")
rep("jtRoundedNormal(n,q,key,name.endsWith(\"_detail\"),bare);","jtRoundedNormal(n,q,key,name.endsWith(\"_detail\"),bare,tailored);")
# Classic garment: coherent top/side fabric color, sleeve hem and shoulder seam,
# avoid distinct hard dark pads. Other six clothing maps preserved exactly.
rep("fill(0,0,1,1,grad(0,0,1,1,[[0,'#303940'],[.48,'#172329'],[1,'#0f161d']]));",
"""fill(0,0,1,1,grad(0,0,1,1,[[0,'#333d45'],[.48,'#223038'],[1,'#18242b']]));
   if(f===4)fill(0,0,1,1,grad(0,0,1,1,[[0,'#344049'],[.5,'#293740'],[1,'#27343c']]));
   if(f===0||f===1){path([[0,.04],[.29,.11],[.46,.07],[.30,.125],[0,.07]],'#73868b22');path([[1,.04],[.71,.11],[.54,.07],[.70,.125],[1,.07]],'#73868b22');}""")
rep("fill(0,0,1,.35,grad(0,0,1,.35,[[0,'#333e45'],[.48,'#202d33'],[1,'#152027']]));fill(0,.31,1,.045,'#18242b');",
"""fill(0,0,1,.35,grad(0,0,1,.35,[[0,'#344049'],[.48,'#2b3941'],[1,'#25343c']]));fill(0,.310,1,.038,'#243038');fill(0,.314,1,.006,'#76878a65');
   if(f===0||f===1)path([[.08,.05],[.26,.10],[.39,.10],[.27,.12],[.08,.07]],'#6d7f862a');""")
rep("if(f===4)fill(0,0,1,1,grad(0,0,1,1,[[0,'#303b42'],[1,'#1a272e']]));","if(f===4)fill(0,0,1,1,grad(0,0,1,1,[[0,'#344049'],[1,'#293740']]));")

rep("const jtTailoredNormalCache=new WeakMap();","const jtTailoredNormalCache=new WeakMap();\nfunction jtTailoredShoulderWeight(y){const t=clamp((y-1.36)/.127,0,1);return t*t*(3-2*t)*.96;}")
# Use narrower attachment blend only on redesigned near mesh. Other skins retain old rig.
rep("const k=jtShoulderWeight(h[1]);if(k<=0)return world;let v=","const k=tailored?jtTailoredShoulderWeight(h[1])*(gripAttached?1:.78):jtShoulderWeight(h[1]);if(k<=0)return world;let v=")
rep("const k=jtShoulderWeight(h[1]);if(k<=0)return world;const anchor=","const k=tailored?jtTailoredShoulderWeight(h[1])*(gripAttached?1:.78):jtShoulderWeight(h[1]);if(k<=0)return world;const anchor=")
# Refresh original hip shell to fill the transition under the shirt without adding mesh.
rep("const jtTailoredNormalCache=new WeakMap();","const jtTailoredNormalCache=new WeakMap(),jtTailoredHipCache=new WeakMap();\nfunction jtTailoredHip(mesh){let m=jtTailoredHipCache.get(mesh);if(m)return m;const [name,[p,n,u],idx]=mesh;const ps=p.map(q=>{const t=clamp((q[1]-.836)/.110,0,1),sx=1.10+.16*(1-t);return [q[0]*sx,.826+(q[1]-.836)*.71,q[2]*1.045]});m=[name,[ps,n,u],idx];jtTailoredHipCache.set(mesh,m);return m;}")
rep("fingers,bareHead):modelParts.concat(jtFootMeshes(),jtAnatomyMeshes(),fingers))){const bareBase=","fingers,bareHead):modelParts.concat(jtFootMeshes(),jtAnatomyMeshes(),fingers))){const source=high&&derived&&jtTailoredSkin(skinId)&&sourceMesh[0]==='torso_anatomy'?jtTailoredHip(sourceMesh):sourceMesh;const bareBase=")
rep("let mesh=cache.get(sourceMesh);if(!mesh){mesh=jtHumanMesh(sourceMesh,high,bareBase);cache.set(sourceMesh,mesh);}","let mesh=cache.get(source);if(!mesh){mesh=jtHumanMesh(source,high,bareBase);cache.set(source,mesh);}")


rep("let v=add(rz(rotate(sub(jtFlex(h,motion),p),angle*(leg?1-crouch:1))),p);","const joint=tailored&&arm?[sg*.279,1.438,0]:p;let v=add(rz(rotate(sub(jtFlex(h,motion),joint),angle*(leg?1-crouch:1))),joint);")

rep("for(const x of [.09,.91]){fill(x,0,.010,1,'#101a20');fill(x+.010,0,.005,1,'#52656b44');}","for(const x of [.09,.91]){fill(x,0,.008,1,'#17252b40');fill(x+.008,0,.004,1,'#566b7025');}")

# Explicit local lobby pose lets Rioz see the complete humanoid and clothes.
rep("function newCharacter(a,isBot){","let jtLobbyRelaxed=false;try{jtLobbyRelaxed=gameStorage.getItem('jt_lobby_pose_v36')==='relaxed'}catch{}\nfunction jtLobbyFreePose(a){return a===hero&&(!!jtPreviewId||jtLobbyRelaxed)}\nfunction jtPaintLobbyPose(){const b=$('jtLobbyPose');if(!b)return;b.textContent=jtLobbyRelaxed?'COM ARMA':'POSE LIVRE';b.setAttribute('aria-pressed',String(jtLobbyRelaxed));}\nfunction newCharacter(a,isBot){")
rep("const crouch=crouchAmount(a),r=a.angle,cs=Math.cos(r),sn=Math.sin(r),gait=jtGaitFrame(a),","const freeHero=jtLobbyFreePose(a),crouch=crouchAmount(a),r=a.angle,cs=Math.cos(r),sn=Math.sin(r),gait=jtGaitFrame(a),")
rep("closed=!dead&&!(a.emoteT>0)&&!(a===hero&&jtPreviewId),","closed=!dead&&!(a.emoteT>0)&&!freeHero,")
rep("a===hero&&arm?sg*(jtPreviewId?.065:.15):0","a===hero&&arm?sg*(freeHero?.065:.15):0")
rep("motion.bend=arm&&jtPreviewId&&!a.emoteT?-.14:0;motion.hinge=arm&&jtPreviewId&&!a.emoteT?1.10:motion.hinge;","motion.bend=arm&&freeHero&&!a.emoteT?-.14:0;motion.hinge=arm&&freeHero&&!a.emoteT?1.10:motion.hinge;")
rep("gripAttached=arm&&!dead&&!(a.emoteT>0)&&!(a===hero&&jtPreviewId)","gripAttached=arm&&!dead&&!(a.emoteT>0)&&!freeHero")
rep("if(a===hero&&jtPreviewId&&arm)v[0]-=sg*.025;","if(freeHero&&arm)v[0]-=sg*.025;")
rep("if(!(a===hero&&jtPreviewId)&&!(a.emoteT>0.05)","if(!freeHero&&!(a.emoteT>0.05)")
rep('<button id="jtLobbyEmote" aria-label="Experimentar emotes">✦ EMOTES</button>','<button id="jtLobbyEmote" aria-label="Experimentar emotes">✦ EMOTES</button><button id="jtLobbyPose" aria-label="Alternar pose livre do lobby" aria-pressed="false">POSE LIVRE</button>')
rep("#menu.paused #jtLobbyEmote{display:none}","#jtLobbyEmote{left:calc(50% - 61px)}#jtLobbyPose{position:absolute;left:calc(50% + 61px);bottom:15%;transform:translateX(-50%);z-index:2;background:#132638ed;border:1px solid #7defff;color:#d9fffa;border-radius:8px;padding:7px 11px;font:bold 12px Arial;cursor:pointer;pointer-events:auto;white-space:nowrap}#jtLobbyPose[aria-pressed=true]{border-color:#ffce58;color:#ffe09a}#menu.paused #jtLobbyEmote,#menu.paused #jtLobbyPose,#menu.jtPreviewMode #jtLobbyPose{display:none}")
rep("@media(max-height:480px){#jtLobbyEmote{bottom:13%;font-size:10px;padding:5px 8px}}@media(max-width:560px) and (orientation:portrait){#jtLobbyEmote{bottom:30%}}","@media(max-height:480px){#jtLobbyEmote,#jtLobbyPose{bottom:13%;font-size:10px;padding:5px 8px}#jtLobbyEmote{left:calc(50% - 47px)}#jtLobbyPose{left:calc(50% + 47px)}}@media(max-width:560px) and (orientation:portrait){#jtLobbyEmote,#jtLobbyPose{bottom:30%}}")
rep("document.body.append($('jtEmoteWheel'));$('jtLobbyEmote').onclick=jtLobbyEmoteToggle;","document.body.append($('jtEmoteWheel'));$('jtLobbyEmote').onclick=jtLobbyEmoteToggle;$('jtLobbyPose').onclick=()=>{if(!jtLobbyEmoteReady())return;hero.emoteT=0;jtEmoteClose();jtLobbyRelaxed=!jtLobbyRelaxed;try{gameStorage.setItem('jt_lobby_pose_v36',jtLobbyRelaxed?'relaxed':'armed')}catch{}jtPaintLobbyPose()};jtPaintLobbyPose();")
# Compute skin eligibility once rather than repeat by mesh.
rep("bareHead=derived?jtBareHeadMeshes(skinId,high):[];","bareHead=derived?jtBareHeadMeshes(skinId,high):[],tailoredModel=high&&derived&&jtTailoredSkin(skinId);")
rep("const source=high&&derived&&jtTailoredSkin(skinId)&&sourceMesh[0]==='torso_anatomy'","const source=tailoredModel&&sourceMesh[0]==='torso_anatomy'")
rep("tailored=high&&derived&&jtTailoredSkin(skinId)&&!anatomy","tailored=tailoredModel&&!anatomy")


# Hoist pose and normal-cache decisions to mesh scope; avoid arrays and branch work per vertex.
rep("const transform=q=>{const h=human(q);","const joint=tailored&&arm?[sg*.279,1.438,0]:p;const transform=q=>{const h=human(q);")
rep("const joint=tailored&&arm?[sg*.279,1.438,0]:p;let v=add(rz(rotate(sub(jtFlex(h,motion),joint)","let v=add(rz(rotate(sub(jtFlex(h,motion),joint)")
rep("const normal=(n,q)=>{const bare=bareHead.length>0&&key==='cabeca'&&!anatomy&&!name.endsWith('_detail'),normalCache=bare?jtBareNormalByVertex:tailored?jtTailoredNormalCache:jtNormByVertex;let base=normalCache.get(q);","const bare=bareHead.length>0&&key==='cabeca'&&!anatomy&&!name.endsWith('_detail'),normalCache=bare?jtBareNormalByVertex:tailored?jtTailoredNormalCache:jtNormByVertex;const normal=(n,q)=>{let base=normalCache.get(q);")

p.write_text(s)
