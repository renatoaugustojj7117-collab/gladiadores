from pathlib import Path
import sys
p=Path(sys.argv[1])/'index.html'; s=p.read_text()
def rep(a,b):
 global s
 assert s.count(a)==1,(a[:100],s.count(a))
 s=s.replace(a,b,1)
# Body shape: jaw and skull, narrower adult shoulders, tapered wrist.
rep("rows=[[0,.055,.064],[.09,.105,.100],[.23,.143,.137],[.43,.158,.155],[.64,.163,.158],[.81,.156,.152],[.93,.12,.105],[1,.045,.043]]",
    "rows=[[0,.057,.067],[.09,.100,.101],[.23,.137,.129],[.43,.153,.151],[.64,.155,.160],[.81,.151,.152],[.93,.115,.113],[1,.048,.051]]")
rep("rows=[[0,.037,.048],[.06,.060,.048],[.15,.057,.042],[.22,.043,.042],[.39,.071,.066],[.50,.069,.070],[.70,.091,.086],[.87,.102,.095],[1,.083,.080]]",
    "rows=[[0,.040,.030],[.06,.051,.035],[.15,.050,.034],[.22,.041,.038],[.39,.064,.061],[.50,.060,.064],[.70,.080,.077],[.87,.087,.087],[1,.075,.073]]")
rep("rows=[[0,.191,.126],[.10,.205,.140],[.36,.181,.130],[.59,.226,.153],[.79,.267,.163],[.91,.253,.148],[1,.170,.104]]",
    "rows=[[0,.191,.126],[.10,.205,.140],[.36,.178,.125],[.59,.214,.145],[.79,.242,.155],[.91,.236,.143],[1,.201,.111]]")
rep("z+=rim*(.044*bell(u,0,.22)*bell(t,.43,.11)+.024*bell(u,0,.17)*bell(t,.56,.18)+.014*bell(u,0,.44)*bell(t,.20,.10)-.013*(bell(u,.43,.18)+bell(u,-.43,.18))*bell(t,.54,.075)+.014*(bell(u,.45,.24)+bell(u,-.45,.24))*bell(t,.36,.13));",
    "z+=rim*(.035*bell(u,0,.21)*bell(t,.43,.108)+.019*bell(u,0,.15)*bell(t,.55,.17)+.018*bell(u,0,.40)*bell(t,.18,.095)+.012*bell(u,0,.38)*bell(t,.28,.05)-.019*(bell(u,.41,.19)+bell(u,-.41,.19))*bell(t,.54,.083)+.018*(bell(u,.46,.24)+bell(u,-.46,.24))*bell(t,.37,.14)+.010*(bell(u,.41,.23)+bell(u,-.41,.23))*bell(t,.63,.065));")
rep("const y=head?1.57+(q[1]-lo)*.72:leg?q[1]*1.20:key==='torso'?.89+(q[1]-.75)*.83:q[1];",
    "const y=head?1.595+(q[1]-lo)*.65:leg?q[1]*1.20:key==='torso'?.89+(q[1]-.75)*.83:q[1];")
# Anatomical shoes: natural heel, broad rounded toe, bridge; slight toe-out.
rep("const rings=[{y:.006,x:.080,z:.146,off:.070},{y:.028,x:.090,z:.156,off:.070},{y:.076,x:.086,z:.149,off:.064},{y:.126,x:.073,z:.095,off:.021},{y:.176,x:.067,z:.073,off:.006}];",
    "const rings=[{y:.006,x:.079,z:.153,off:.069},{y:.026,x:.087,z:.159,off:.071},{y:.041,x:.086,z:.158,off:.070},{y:.077,x:.080,z:.149,off:.064},{y:.118,x:.070,z:.110,off:.030},{y:.172,x:.066,z:.074,off:.004}];")
rep("pts.push([cx+xx*p.x,p.y,p.off+zz*p.z]);normals.push(norm([xx,j===0?-.55:j===4?.65:.12,zz]));uvs.push(tex(j<2,i));",
    "const toe=p.off+zz*p.z,splay=side*.09,wide=xx*p.x*(zz<-.25?.89:1);pts.push([cx+wide*Math.cos(splay)+toe*Math.sin(splay),p.y,toe*Math.cos(splay)-wide*Math.sin(splay)]);normals.push(norm([xx,j===0?-.55:j===rings.length-1?.65:j===2?0:.12,zz]));uvs.push(tex(j<2,i));")
# Distinct individual fingers in high-detail camera views; unchanged low meshes for distant actors.
finger="""// Original low-poly hands: separate four fingers and existing opposing thumb.
let jtFingerList=null;
function jtFingerMeshes(){
 if(jtFingerList)return jtFingerList;const out=[];
 for(const closed of [false,true])for(const [key,side] of [['braco_direito',-1],['braco_esquerdo',1]]){
  const src=modelParts.find(m=>m[0]===key),a=src[1][2].slice(0,4),u0=Math.min(...a.map(v=>v[0])),u1=Math.max(...a.map(v=>v[0])),v0=Math.min(...a.map(v=>v[1])),v1=Math.max(...a.map(v=>v[1])),pts=[],ns=[],uv=[],idx=[],N=6;
  for(let finger=0;finger<4;finger++){
   const cx=side*.375+(finger-1.5)*.0225,len=[.078,.087,.082,.064][finger],rad=[.0103,.0108,.0103,.0092][finger];
   const rows=closed?[[.810,.004,1],[.782,.010,1],[.758,.032,.86],[.766,.052,.63]]:[[.811,.002,1],[.785,.003,1],[.811-len*.69,.013,.85],[.811-len,.018,.61]];
   const base=pts.length;
   for(let j=0;j<rows.length;j++){let [y,z,k]=rows[j];for(let i=0;i<N;i++){const t=i*2*Math.PI/N,x=Math.cos(t),q=Math.sin(t);pts.push([cx+x*rad*k,y,z+q*rad*k]);ns.push(norm([x,j===0?.30:j===3?-.45:0,q]));uv.push([u0+(u1-u0)*(.20+.13*finger),v0+(v1-v0)*(.91+j*.019)]);}}
   for(let j=0;j<rows.length-1;j++)for(let i=0;i<N;i++){const a=base+j*N+i,b=base+j*N+(i+1)%N,c=b+N,d=a+N;idx.push(a,b,c,a,c,d);}
   const end=pts.length;pts.push([cx,rows[3][0],rows[3][1]]);ns.push([0,-1,0]);uv.push([u0+(u1-u0)*(.20+.13*finger),v0+(v1-v0)*.98]);for(let i=0;i<N;i++)idx.push(end,base+3*N+(i+1)%N,base+3*N+i);
  }
  out.push([key+'_anatomy',[pts,ns,uv],idx]);
 }
 jtFingerList={open:out.slice(0,2),closed:out.slice(2,4)};return jtFingerList;
}
"""
rep("function jtLobbyGunPose(a){",finger+"function jtLobbyGunPose(a){")
# Lift detailed palm bottom to expose fingers; preserve original lower detail silhouette.
rep("let offset=0;\n for(const sourceMesh of (derived?modelParts.slice(0,6).concat(detailMeshes(skinId),jtFootMeshes(),jtAnatomyMeshes()):modelParts.concat(jtFootMeshes(),jtAnatomyMeshes()))){const high=a===hero||a===player||(!jtSquadActive&&Math.hypot(a.x-player.x,a.z-player.z)<10);",
    "let offset=0;\n const high=a===hero||a===player||(!jtSquadActive&&Math.hypot(a.x-player.x,a.z-player.z)<10),closed=!dead&&!(a.emoteT>0)&&!(a===hero&&jtPreviewId),fingers=high?jtFingerMeshes()[closed?'closed':'open']:[];\n for(const sourceMesh of (derived?modelParts.slice(0,6).concat(detailMeshes(skinId),jtFootMeshes(),jtAnatomyMeshes(),fingers):modelParts.concat(jtFootMeshes(),jtAnatomyMeshes(),fingers))){")
rep('if(!v.has(tag))v.set(tag,jtHumanShape(shape(q),key,name.endsWith("_detail")));',
    'if(!v.has(tag)){const h=jtHumanShape(shape(q),key,name.endsWith("_detail"));if(high&&arm&&!name.endsWith("_detail"))h[1]=Math.max(.793,h[1]);v.set(tag,h);}')
# Classic outfit: fabric rather than armor, bare hands with cuff, improved shading around mouth and eyes.
rep("fill(0,.81,1,.19,grad(0,.81,1,1,[[0,'#32464c'],[1,'#162329']]));",
    "fill(0,.81,1,.095,grad(0,.81,1,.905,[[0,'#aa7d5b'],[.42,'#ce9c77'],[1,'#956449']]));fill(0,.90,1,.10,grad(0,.90,1,1,[[0,'#c99571'],[.5,'#b88565'],[1,'#9b694d']]));")
rep("oval(.5,.719,.092,.017,'#9b6754');path([[.408,.710],[.50,.716],[.592,.710],[.54,.724],[.46,.724]],'#663f34');",
    "oval(.5,.719,.094,.019,'#98604c');oval(.5,.731,.070,.012,'#c18a6d');path([[.408,.710],[.47,.715],[.50,.710],[.53,.715],[.592,.710],[.54,.724],[.46,.724]],'#663f34');oval(.5,.76,.046,.012,'#bb8967');")
rep("fill(0,.965,1,.035,'#62818b');","fill(0,.965,1,.035,'#a4b3b5');")
# Avoid visual clipping of detailed fingers in unarmed preview by increasing separation slightly.
rep("if(a===hero&&jtPreviewId&&arm)v[0]-=sg*.046","if(a===hero&&jtPreviewId&&arm)v[0]-=sg*.025")
rep("V36 · FLUIDEZ + ESTATÍSTICAS","V36 · ANATOMIA + FLUIDEZ")
rep("(arm?sign*.047*Math.max(0,(t-.62)/.38):0)", "(arm?sign*.105*Math.max(0,(t-.60)/.40):0)")
rep("Math.sign(nx)*.022*bell(t,.47,.17)*bell(nz,-.10,.32)", "Math.sign(nx)*.013*bell(t,.47,.15)*bell(nz,-.10,.26)")
# Restore shoulder centering in the existing armed pose; no changes to gameplay or hit geometry.
rep("const x=q[0]-side*.375,z=q[2];return [center[0]", "const x=q[0]-side*.375+side*.058*clamp((q[1]-1.20)/.30,0,1),z=q[2];return [center[0]")
p.write_text(s)
# Refine the classic clothing atlas: believable soft fabric, seams, collar and pockets.
s=p.read_text()
start=s.index("function jtClassicHumanAtlas(){");end=s.index("\nfunction characterTexture",start)
a=s[start:end]
begin=a.index("  }else if(torso){");finish=a.index("  if(!head){",begin)
a=a[:begin]+"""  }else if(torso){
   fill(0,0,1,1,grad(0,0,1,1,[[0,'#303940'],[.48,'#172329'],[1,'#0f161d']]));
   if(f===0){c.beginPath();c.ellipse(.5,.005,.20,.095,0,0,Math.PI);c.fillStyle='#0e171d';c.fill();c.beginPath();c.ellipse(.5,.001,.15,.062,0,0,Math.PI);c.fillStyle='#ab7c5d';c.fill();path([[.70,.19],[.76,.15],[.81,.19],[.78,.25],[.73,.25]],'#52c9c0');path([[.745,.19],[.77,.18],[.785,.19],[.77,.22],[.75,.22]],'#12373f');}
   else if(f===1){path([[0,.13],[.50,.19],[1,.13],[1,.16],[.50,.21],[0,.16]],'#1f2b32');}
   for(const x of [.09,.91]){fill(x,0,.010,1,'#101a20');fill(x+.010,0,.005,1,'#52656b44');}
   for(let i=0;i<5;i++){const y=.35+i*.105;path([[.03,y],[.23,y+.047],[.38,y+.02],[.18,y+.018]],'#080f142c');path([[.97,y],[.77,y+.047],[.62,y+.02],[.82,y+.018]],'#080f142c');}
   fill(0,.96,1,.04,'#142128');
  }else if(arm){
   fill(0,0,1,.35,grad(0,0,1,.35,[[0,'#333e45'],[.48,'#202d33'],[1,'#152027']]));fill(0,.31,1,.045,'#18242b');
   fill(0,.35,1,.65,grad(0,.37,1,1,[[0,'#9a6b4e'],[.40,'#c99772'],[.75,'#b78560'],[1,'#966649']]));
   path([[.05,.54],[.22,.57],[.56,.54],[.74,.56],[.31,.59]],'#8f634b50');path([[.13,.72],[.37,.78],[.59,.82],[.38,.79]],'#deb18a38');
   fill(0,.90,1,.10,grad(0,.90,1,1,[[0,'#c99571'],[.5,'#b88565'],[1,'#9b694d']]));
  }
  else if(leg){fill(0,0,1,1,grad(0,0,1,1,[[0,'#404a52'],[.36,'#28343c'],[1,'#18242a']]));fill(.10,.02,.010,.83,'#202830');fill(.115,.02,.005,.83,'#78868b66');if(f===0||f===1){path([[.12,.04],[.38,.02],[.39,.19],[.22,.23],[.12,.17]],'#293b45');path([[.64,.02],[.88,.04],[.88,.18],[.77,.23],[.63,.18]],'#293b45');}for(let k=0;k<5;k++){const y=.40+k*.074;path([[.06,y],[.30,y+.037],[.60,y+.023],[.29,y+.02]],'#151d2538');}fill(0,.84,1,.16,'#1c2c37');fill(0,.925,1,.011,'#657983');fill(0,.965,1,.035,'#a4b3b5');}
""" +a[finish:]
# remove old armor/badges after the generic weave so original jacket looks natural.
x=a.index("if(arm&&f===0){fill(.18,.16");y=a.index("}\n  c.restore();",x)
a=a[:x]+a[y:]
s=s[:start]+a+s[end:];p.write_text(s)
# HUD text updates must not destroy/recreate the DOM and SVG every substep.
s=p.read_text()
rep("function setHudIcon(id,label){const b=$(id);if(b)b.innerHTML='<b>'+hudIcon(id)+'</b>'+label;}",
    "function setHudIcon(id,label){const b=$(id);if(!b)return;label=String(label);const t=b.lastChild;if(b.firstElementChild?.tagName==='B'&&t?.nodeType===3){if(t.nodeValue!==label)t.nodeValue=label;return;}b.innerHTML='<b>'+hudIcon(id)+'</b>'+label;}")
rep("function updateHUD(){paintStanceButtons();", "function jtHudText(id,value){const e=$(id);if(!e)return;value=String(value);if(e.textContent!==value)e.textContent=value;}\nfunction updateHUD(){paintStanceButtons();")
start=s.index('function updateHUD(){');end=s.index('\nfunction update(dt)',start)
a=s[start:end]
# replace simple text assignments with idempotent writes; preserve non-text gameplay.
import re
a,n=re.subn(r"\$\('([^']+)'\)\.textContent=([^;]+);",lambda m:"jtHudText('"+m[1]+"',"+m[2]+");",a)
assert n>=12,n
s=s[:start]+a+s[end:]
rep("e.textContent=outside?'FORA DA SAFE • PERDENDO HP':b.progress>=1?'SAFE NO LIMITE':'SAFE FECHANDO • '+Math.ceil((1-b.progress)*100)+'%';","jtHudText('safeStatus',outside?'FORA DA SAFE • PERDENDO HP':b.progress>=1?'SAFE NO LIMITE':'SAFE FECHANDO • '+Math.ceil((1-b.progress)*100)+'%');")
rep("$('shieldSeconds').textContent=Math.ceil(shieldLeft);","jtHudText('shieldSeconds',Math.ceil(shieldLeft));")
# Avoid rendering hidden map in the lobby. Limit in-match updates to 20 Hz, not simulation.
rep("if(fallback)softRender(w,h);drawMap()}","if(fallback)softRender(w,h);if(!lobbyScene&&performance.now()-jtLastMapDraw>=50){jtLastMapDraw=performance.now();drawMap()}}")
rep("const map=$('map'),mx=map.getContext('2d');","let jtLastMapDraw=-Infinity;const map=$('map'),mx=map.getContext('2d');")
p.write_text(s)
