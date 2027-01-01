from pathlib import Path
import sys
p=Path(sys.argv[1])/'index.html';s=p.read_text()
def rep(a,b):
 global s
 assert s.count(a)==1,(a[:130],s.count(a))
 s=s.replace(a,b,1)
# indexed grid per face: preserve exact UV vertices, winding, rounded geometry, subdivision levels.
rep("""for(let f=0;f<ps.length;f+=4){
  const xs=high?(name==='cabeca'?10:4):2,ys=high?(name==='cabeca'?12:6):4;for(let y=0;y<ys;y++)for(let x=0;x<xs;x++){
   const start=pp.length;
   for(const [u,v] of [[x/xs,y/ys],[(x+1)/xs,y/ys],[(x+1)/xs,(y+1)/ys],[x/xs,(y+1)/ys]]){
    pp.push(sample(...ps.slice(f,f+4),u,v));nn.push(ns[f]);tt.push(sample(...uv.slice(f,f+4),u,v));
   }
   ii.push(start,start+1,start+2,start,start+2,start+3);
  }
 }""","""for(let f=0;f<ps.length;f+=4){
  const xs=high?(name==='cabeca'?10:4):2,ys=high?(name==='cabeca'?12:6):4,base=pp.length,faceP=ps.slice(f,f+4),faceUV=uv.slice(f,f+4);
  for(let y=0;y<=ys;y++)for(let x=0;x<=xs;x++){pp.push(sample(...faceP,x/xs,y/ys));nn.push(ns[f]);tt.push(sample(...faceUV,x/xs,y/ys));}
  for(let y=0;y<ys;y++)for(let x=0;x<xs;x++){const a=base+y*(xs+1)+x,b=a+1,d=a+xs+1,c=d+1;ii.push(a,b,c,a,c,d);}
 }""")
# UVs only change with a texture resolution, not every animation frame.
rep("function jtGripArm(a,g,side,q,n){", """const jtSkinUVCache=new WeakMap();
function jtCachedUV(mesh,sourceMesh,skinImage,derived,isFoot,anatomy){
 const [name,[,,uv]]=mesh;if(!derived||name.endsWith('_detail')||isFoot||anatomy)return uv;
 const tag=skinImage.naturalWidth+':'+skinImage.naturalHeight;let c=jtSkinUVCache.get(mesh);if(!c){c=new Map();jtSkinUVCache.set(mesh,c)}if(!c.has(tag))c.set(tag,uv.map((q,k)=>jtInsetSkinUV(uv,sourceMesh[1][2],k,skinImage.naturalWidth,skinImage.naturalHeight)));return c.get(tag);
}
// Shared temporary GPU staging buffer, reused serially between avatar draws.
let jtModelScratch=new Float32Array(131072);
const jtFramePosCache=new Map(),jtFrameNormCache=new Map();
function jtGripArm(a,g,side,q,n,prepared=null){""")
# Grip math: shoulder/hand/elbow and each cross-section evaluated once per frame and side.
rep("""const shoulder=avatarLocal(a,side*.285,1.435+bodyBob(a),0);
 const hand=side===1?g.at(.012,-.045,.015):g.at(-.064,-.038,weapons[g.id].pistol?.035:Math.min(.28,g.length*.34));
 const elbow=S(M(S(shoulder,hand),.5),S([0,-.115,0],M(g.right,side*.085)));
 const t=clamp((1.49-q[1])/.70,-.03,1.07);
 let center,axis;
 if(t<=.5){center=S(shoulder,M(D(elbow,shoulder),2*t));}else{center=S(elbow,M(D(hand,elbow),2*t-1));}const blend=clamp((t-.35)/.30,0,1);axis=N(S(M(N(D(elbow,shoulder)),1-blend),M(N(D(hand,elbow)),blend)));
 const sideAxis=N(X(axis,g.f));const safeSide=Math.hypot(...sideAxis)>.5?sideAxis:g.right;
 const front=N(X(safeSide,axis));
 if(n)return N(S(M(safeSide,n[0]),S(M(axis,-n[1]),M(front,n[2]))));
 return S(center,S(M(safeSide,q[0]-side*.375),M(front,q[2])));""","""let frame=prepared?.get(q[1]);if(!frame){
 const shoulder=avatarLocal(a,side*.285,1.435+bodyBob(a),0);
 const hand=side===1?g.at(.012,-.045,.015):g.at(-.064,-.038,weapons[g.id].pistol?.035:Math.min(.28,g.length*.34));
 const elbow=S(M(S(shoulder,hand),.5),S([0,-.115,0],M(g.right,side*.085)));
 const t=clamp((1.49-q[1])/.70,-.03,1.07);
 let center,axis;
 if(t<=.5){center=S(shoulder,M(D(elbow,shoulder),2*t));}else{center=S(elbow,M(D(hand,elbow),2*t-1));}const blend=clamp((t-.35)/.30,0,1);axis=N(S(M(N(D(elbow,shoulder)),1-blend),M(N(D(hand,elbow)),blend)));
 const sideAxis=N(X(axis,g.f));const safeSide=Math.hypot(...sideAxis)>.5?sideAxis:g.right;
 const front=N(X(safeSide,axis));frame={center,axis,safeSide,front};if(prepared)prepared.set(q[1],frame);
 }
 const {center,axis,safeSide,front}=frame;
 if(n){const x=safeSide[0]*n[0]-axis[0]*n[1]+front[0]*n[2],y=safeSide[1]*n[0]-axis[1]*n[1]+front[1]*n[2],z=safeSide[2]*n[0]-axis[2]*n[1]+front[2]*n[2],inv=1/Math.max(1e-8,Math.hypot(x,y,z));return [x*inv,y*inv,z*inv]}
 const x=q[0]-side*.375,z=q[2];return [center[0]+safeSide[0]*x+front[0]*z,center[1]+safeSide[1]*x+front[1]*z,center[2]+safeSide[2]*x+front[2]*z];""")
rep("const yawRotate=([x,y,z])=>[x*cs+z*sn,y,-x*sn+z*cs];let data=[];", "const yawRotate=([x,y,z])=>[x*cs+z*sn,y,-x*sn+z*cs];let offset=0;")
rep("const high=!jtSquadActive||a===player||a===hero;", "const high=a===hero||a===player||(!jtSquadActive&&Math.hypot(a.x-player.x,a.z-player.z)<10);")
rep("const gripAttached=arm&&!dead&&!(a.emoteT>0)&&!(a===hero&&jtPreviewId);const transform=q=>{if(gripAttached)return jtGripArm(a,g,sg,human(q),null);", "const gripAttached=arm&&!dead&&!(a.emoteT>0)&&!(a===hero&&jtPreviewId),gripFrames=gripAttached?new Map():null;const transform=q=>{if(gripAttached)return jtGripArm(a,g,sg,human(q),null,gripFrames);")
rep("if(gripAttached)return jtGripArm(a,g,sg,human(q),base);", "if(gripAttached)return jtGripArm(a,g,sg,human(q),base,gripFrames);")
rep("""const coords=derived&&!name.endsWith('_detail')&&!isFoot&&!anatomy?uv.map((q,k)=>jtInsetSkinUV(uv,sourceMesh[1][2],k,skinImage.naturalWidth,skinImage.naturalHeight)):uv;
 const tris=meshTriangles(mesh,coords,leg&&crouch>0,derived?("skin:"+skinImage.naturalWidth+":"+skinImage.naturalHeight):false);
 for(const tri of tris){const v=tri.map(k=>transform(k.p)),n=normal(tri[0].n,tri[0].p);if(fallback){if(dot(n,sub(cam,v[0]))<=0)continue;if(name.endsWith('_detail')){const col=detailColor(skinImage,uv[0]);angelSoft.push({v,n,col,e:.6,alpha:1});}else angelSoft.push({v,n,col:[.65,.65,.65],e:.6,alpha:1,uv:tri.map(k=>k.uv),tex:skinImage});}else for(let i=0;i<3;i++)data.push(...v[i],...normal(tri[i].n,tri[i].p),...tri[i].uv);}""","""const coords=jtCachedUV(mesh,sourceMesh,skinImage,derived,isFoot,anatomy);
 const tris=meshTriangles(mesh,coords,leg&&crouch>0,derived?("skin:"+skinImage.naturalWidth+":"+skinImage.naturalHeight):false);
 jtFramePosCache.clear();jtFrameNormCache.clear();
 const pos=k=>{let v=jtFramePosCache.get(k.p);if(!v){v=transform(k.p);jtFramePosCache.set(k.p,v)}return v};
 const nor=k=>{let v=jtFrameNormCache.get(k.p);if(!v){v=normal(k.n,k.p);jtFrameNormCache.set(k.p,v)}return v};
 if(!fallback&&offset+tris.length*24>jtModelScratch.length){let size=jtModelScratch.length;while(size<offset+tris.length*24)size*=2;const buf=new Float32Array(size);buf.set(jtModelScratch.subarray(0,offset));jtModelScratch=buf}
 for(const tri of tris){if(fallback){const v=tri.map(pos),n=nor(tri[0]);if(dot(n,sub(cam,v[0]))<=0)continue;if(name.endsWith('_detail')){const col=detailColor(skinImage,uv[0]);angelSoft.push({v,n,col,e:.6,alpha:1});}else angelSoft.push({v,n,col:[.65,.65,.65],e:.6,alpha:1,uv:tri.map(k=>k.uv),tex:skinImage});}else for(let i=0;i<3;i++){const k=tri[i],v=pos(k),n=nor(k),u=k.uv;const data=jtModelScratch;data[offset++]=v[0];data[offset++]=v[1];data[offset++]=v[2];data[offset++]=n[0];data[offset++]=n[1];data[offset++]=n[2];data[offset++]=u[0];data[offset++]=u[1];}}""")
rep("gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(data),gl.DYNAMIC_DRAW);","gl.bufferData(gl.ARRAY_BUFFER,jtModelScratch.subarray(0,offset),gl.DYNAMIC_DRAW);")
rep("gl.drawArrays(gl.TRIANGLES,0,data.length/8);","gl.drawArrays(gl.TRIANGLES,0,offset/8);")
# Current frustum logic already tested on Neon, use the conservative test for all static scenery.
rep("const neonCull=neonScene?jtNeonCuller(cam,dir,w/h,aiming?.75:1.12):null;if(neonScene)jtNeonLastDrawn=0;", "const staticCull=jtNeonCuller(cam,dir,w/h,aiming?.75:1.12);if(neonScene)jtNeonLastDrawn=0;")
rep("if(neonCull&&!neonCull(b))continue;if(neonCull)jtNeonLastDrawn++;","if(!staticCull(b))continue;if(neonScene)jtNeonLastDrawn++;")
# adaptive canvas resolution, only affects presentation; simulation/network timing unmodified.
rep("function render(){paintWeaponArt();", """let jtPerfAuto=true,jtPerfScale=1,jtPerfAvg=16.7,jtPerfSlow=0,jtPerfFast=0,jtPerfFps=0,jtPerfLastMeter=0,jtPerfLastResize=0;
try{if(gameStorage.getItem('jt_perf_auto_v36')==='fixed')jtPerfAuto=false}catch{}
function jtPerfSet(auto){jtPerfAuto=!!auto;jtPerfScale=1;jtPerfAvg=16.7;jtPerfSlow=0;jtPerfFast=0;jtPerfLastResize=performance.now();try{gameStorage.setItem('jt_perf_auto_v36',jtPerfAuto?'auto':'fixed')}catch{}}
function jtPerfTick(raw,t){if(!Number.isFinite(raw)||raw<0||raw>1000)return;jtPerfAvg=jtPerfAvg*.92+Math.max(1,raw)*.08;
 if(jtPerfAuto&&!document.hidden){if(jtPerfAvg>27){jtPerfSlow++;jtPerfFast=0}else if(jtPerfAvg<19){jtPerfFast++;jtPerfSlow=0}else{jtPerfSlow=Math.max(0,jtPerfSlow-1);jtPerfFast=0}
  if(jtPerfSlow>=35&&t-jtPerfLastResize>1200&&jtPerfScale>.65){jtPerfScale=Math.max(.65,+(jtPerfScale-.10).toFixed(2));jtPerfSlow=0;jtPerfLastResize=t}
  else if(jtPerfFast>=150&&t-jtPerfLastResize>3500&&jtPerfScale<1){jtPerfScale=Math.min(1,+(jtPerfScale+.05).toFixed(2));jtPerfFast=0;jtPerfLastResize=t}
 }
 if(t-jtPerfLastMeter>600){jtPerfLastMeter=t;jtPerfFps=Math.round(1000/Math.max(1,jtPerfAvg));const el=$('jtFpsHud');if(el)el.textContent='FPS '+jtPerfFps;const ui=$('jtPerfMeter');if(ui)ui.textContent=jtPerfFps+' FPS · '+Math.round(jtPerfScale*100)+'% de resolução';}
}
function render(){paintWeaponArt();""")
rep("let w=Math.min(1800,Math.floor(cv.clientWidth*Math.min(devicePixelRatio,1.5))),h=Math.min(1200,Math.floor(cv.clientHeight*Math.min(devicePixelRatio,1.5)));","let w=Math.max(1,Math.floor(Math.min(1800,cv.clientWidth*Math.min(devicePixelRatio,1.5))*jtPerfScale)),h=Math.max(1,Math.floor(Math.min(1200,cv.clientHeight*Math.min(devicePixelRatio,1.5))*jtPerfScale));")
rep("function loop(t){let dt=Math.min(.05,(t-prev)/1000);prev=t;update(dt);for(let v of traces)v.t-=dt;traces=traces.filter(v=>v.t>0);render();requestAnimationFrame(loop)}", "function loop(t){const raw=Math.max(0,t-prev),total=Math.min(.10,raw/1000),steps=Math.max(1,Math.ceil(total/.05)),dt=total/steps;prev=t;jtPerfTick(raw,t);for(let j=0;j<steps;j++)update(dt);for(let v of traces)v.t-=total;traces=traces.filter(v=>v.t>0);render();requestAnimationFrame(loop)}")
rep("id=\"hud\">", "id=\"hud\"><div id=\"jtFpsHud\" aria-label=\"Quadros por segundo\">FPS —</div>")
rep("line('GRÁFICOS DO CENÁRIO','<select id=\"jtMaterialUi\"><option value=\"detail\">Detalhado — materiais e sombras</option><option value=\"light\">Leve — desempenho</option></select>')", "line('GRÁFICOS DO CENÁRIO','<select id=\"jtMaterialUi\"><option value=\"detail\">Detalhado — materiais e sombras</option><option value=\"light\">Leve — desempenho</option></select>')+line('FLUIDEZ','<select id=\"jtPerfUi\"><option value=\"auto\">Automática — ajusta a resolução</option><option value=\"fixed\">Qualidade fixa</option></select><small id=\"jtPerfMeter\">'+(jtPerfFps||'—')+' FPS · '+Math.round(jtPerfScale*100)+'% de resolução</small>')")
rep("$('jtMaterialUi').value=jtMaterialQuality;$('jtMaterialUi').onchange", "$('jtPerfUi').value=jtPerfAuto?'auto':'fixed';$('jtPerfUi').onchange=e=>jtPerfSet(e.target.value==='auto');$('jtMaterialUi').value=jtMaterialQuality;$('jtMaterialUi').onchange")
rep('</head>','<style id="jtPerfStyle">#jtFpsHud{position:absolute;bottom:5px;left:5px;padding:3px 6px;background:#081321aa;border:1px solid #4bc8bd55;border-radius:4px;font:700 10px Arial;color:#b0f4e5;pointer-events:none}#jtPerfMeter{color:#97e7d8;font-size:10px;display:block;text-align:right;margin-top:4px}@media(max-height:475px){#jtFpsHud{font-size:8px;padding:2px 4px;bottom:3px}}</style></head>')
rep("V36 · CIDADE NEON + MISSÕES","V36 · FLUIDEZ + CIDADE NEON")
p.write_text(s)
