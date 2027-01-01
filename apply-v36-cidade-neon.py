from pathlib import Path
import sys
p=Path(sys.argv[1])/'index.html';s=p.read_text()
def rep(a,b):
 global s
 assert s.count(a)==1,(a[:120],s.count(a))
 s=s.replace(a,b,1)
rep("const jtSquadMaps={station:'Estação Javali',terminal:'Terminal Marítimo',rotate:'Rotação automática'};","const jtSquadMaps={station:'Estação Javali',terminal:'Terminal Marítimo',neon:'Cidade Neon',rotate:'Rotação automática'};\nconst jtSquadRotation=['station','terminal','neon'];")
rep("let jtSquadMapChoice='terminal',jtSquadMapActive='station',jtSquadLastMap='';","let jtSquadMapChoice='neon',jtSquadMapActive='station',jtSquadLastMap='';")
rep("const k=jtSquadMapChoice==='rotate'?(jtSquadLastMap==='terminal'?'station':'terminal'):jtSquadMapChoice;", "const k=jtSquadMapChoice==='rotate'?jtSquadRotation[(jtSquadRotation.indexOf(jtSquadLastMap)+1)%jtSquadRotation.length]:jtSquadMapChoice;")
rep("function jtTerminalArena(){",'''// Cidade Neon: original stylized urban arena, 180-degree rotationally symmetric play geometry.
function jtNeonScene(){return jtSquadActive&&jtSquadMapActive==='neon'&&mode.type==='cs'}
let jtNeonLastDrawn=0;const jtNeonRadius=new WeakMap();
function jtNeonCuller(eye,forward,aspect,fov){
 const right=norm(cross([0,1,0],forward)),up=cross(forward,right),ty=Math.tan(fov/2),tx=ty*aspect,px=Math.hypot(1,tx),py=Math.hypot(1,ty),light=jtMaterialQuality==='light';
 return b=>{const face=b.jtFace;if(face&&(eye[face.axis]-face.plane)*face.sign<-.12)return false;let rad=jtNeonRadius.get(b);if(rad===undefined){rad=.5*Math.hypot(b[3],b[4],b[5]);jtNeonRadius.set(b,rad)}const dx=b[0]-eye[0],dy=b[1]-eye[1],dz=b[2]-eye[2],depth=dx*forward[0]+dy*forward[1]+dz*forward[2];if(depth+rad<.06)return false;const xx=dx*right[0]+dy*right[1]+dz*right[2],yy=dx*up[0]+dy*up[1]+dz*up[2];if(Math.abs(xx)>Math.max(0,depth)*tx+rad*px+.25||Math.abs(yy)>Math.max(0,depth)*ty+rad*py+.25)return false;
 // Light profile additionally drops distant tiny emissive window props, never colliders.
 if(light&&depth>45&&rad<.8&&(b[8]||0)>.9)return false;return true;};
}
function jtNeonArena(){
 staticBoxes=[];solid=[];
 const asphalt=[.27,.31,.39],pavement=[.40,.43,.48],slate=[.24,.28,.37],navy=[.15,.20,.30],deep=[.09,.13,.23],glass=[.12,.27,.39],steel=[.30,.34,.43],cream=[.76,.80,.86],cyan=[.10,.94,1],pink=[1,.25,.73],violet=[.55,.34,.99],amber=[1,.72,.26],white=[.90,.95,1],leaf=[.12,.42,.38];
 const glow=(x,y,z,w,h,d,c)=>deco(x,y,z,w,h,d,c,0,1);
 const faceTag=(start,axis,sign,plane)=>{for(let i=start;i<staticBoxes.length;i++)staticBoxes[i].jtFace={axis,sign,plane}};
 const floor=(x,z,w,d,c,mat=1,y=.004)=>{deco(x,y,z,w,.008,d,c);jtMatCache.set(staticBoxes[staticBoxes.length-1],mat)};
 // Asphalt and continuous sidewalks. The blue/amber team markings are visual only.
 deco(0,-.15,0,36,.30,48,pavement);
 floor(0,0,12,46.2,asphalt,7);
 for(const side of [-1,1]){
  floor(side*12.05,0,9.15,46.2,[.32,.37,.45],1);
  floor(side*6.17,0,.23,46.1,steel,6,.013);
  glow(side*6.30,.019,0,.065,.012,44,side<0?cyan:pink);
  for(let z=-22;z<=22;z+=3.5){deco(side*.37,.015,z,.065,.012,1.65,cream);deco(side*13.6,.015,z,5.4,.012,.035,[.17,.21,.30]);}
  for(let i=0;i<8;i++)deco(side*9.25,.016,-19.25+i*5.5,.085,.012,3.4,[.21,.25,.35]);
 }
 // Boundary walls are real colliders. Skyline and ornaments beyond the bounds are scenery.
 for(const side of [-1,1]){
  block(side*17.5,0,.5,48,1.55,navy);
  block(0,side*23.5,35,.5,2.55,navy);
  glow(side*17.5,1.59,0,.55,.08,48,side<0?cyan:pink);
  glow(0,2.59,side*23.5,35,.08,.56,side<0?cyan:pink);
  for(const z of [-18,-9,0,9,18]){
   deco(side*17.6,2.75,z,.24,2.40,.24,steel);glow(side*17.6,4.0,z,.85,.12,.42,white);
   deco(side*17.6,3.92,z,.48,.09,.15,side<0?cyan:pink,0,.9);
  }
  // Spawn stripes and broad pedestrian crossing.
  const team=side<0?cyan:amber;
  glow(0,.027,side*20.55,27,.025,.21,team);
  for(const x of [-9,-3,0,3,9]){
   glow(x,.03,side*18.95,1.7,.022,.11,team);
   deco(x,.024,side*17.2,1.7,.025,.075,team,0,.45);
  }
  for(let x=-4.9;x<=4.9;x+=.72)deco(x,.021,side*14.6,.36,.022,1.0,cream,0,.22);
 }
 // Rectangular storefront collision volumes. Facades are decoration, never invisible walls.
 function storefront(x,z,w,d,h,base,trim){
  block(x,z,w,d,h,base);
  deco(x,h+.08,z,w+.25,.16,d+.25,navy);
  for(const side of [-1,1]){
   const zFaceStart=staticBoxes.length;
   glow(x,h+.20,z+side*(d/2+.09),w+.22,.09,.10,trim);
   deco(x,h*.62,z+side*(d/2+.015),w*.84,h*.35,.04,deep);
   for(const k of [-.28,0,.28]){deco(x+w*k,h*.64,z+side*(d/2+.04),w*.22,h*.25,.045,glass,0,.12);glow(x+w*k,h*.48,z+side*(d/2+.07),w*.22,.055,.06,trim);}
   deco(x,h*.20,z+side*(d/2+.055),w*.28,h*.40,.08,navy);
   glow(x,h*.42,z+side*(d/2+.07),w*.30,.07,.08,trim);
   faceTag(zFaceStart,2,side,z+side*d/2);const xFaceStart=staticBoxes.length;
   deco(x+side*(w/2+.02),h*.58,z,.055,h*.33,d*.78,glass,0,.10);
   glow(x+side*(w/2+.055),h*.80,z,.07,.08,d*.82,trim);
   deco(x+side*(w/2+.065),.20,z,.10,.12,d+.10,steel);faceTag(xFaceStart,0,side,x+side*w/2);
  }
 }
 function transit(x,z,c){block(x,z,2.65,4.1,1.25,slate);deco(x,1.3,z,2.77,.10,4.22,steel);glow(x,1.37,z,2.60,.06,.16,c);for(const side of [-1,1]){deco(x,2.12,z+side*1.87,.14,1.7,.14,steel);glow(x,2.97,z+side*2.02,2.75,.10,.14,c);}deco(x,3,z,2.9,.18,4.3,navy)}
 function planter(x,z,w,d,h){block(x,z,w,d,h,steel);deco(x,h+.04,z,w+.15,.08,d+.15,navy);deco(x,h+.13,z,w*.82,.18,d*.78,leaf);for(const a of [-.25,.25])deco(x+w*a,h+.34,z,w*.30,.48,d*.58,leaf);glow(x,h*.62,z+d/2+.03,w*.66,.035,.06,cyan);}
 for(const side of [-1,1]){
  storefront(side*10.1,side*6.5,4.65,6.35,4.1,[.29,.34,.45],side<0?pink:cyan);
  storefront(-side*8.9,side*10.2,4.8,2.85,3.05,[.36,.32,.48],side<0?cyan:pink);
  transit(side*12.8,-side*11.0,side<0?cyan:pink);
  planter(-side*5.8,side*4.9,2.15,2.55,.98);
  block(side*3.7,-side*9.1,1.65,2.1,1.15,slate);
  glow(side*3.7,1.19,-side*9.1,1.74,.08,2.14,side<0?cyan:amber);
  block(side*12.9,side*1.1,1.85,1.85,.92,navy);deco(side*12.9,.96,side*1.1,1.95,.08,1.95,steel);glow(side*12.9,1.015,side*1.1,1.12,.045,1.12,white);
 }
 // Central power pavilion, signed in original low-poly pixel lettering; matching facades.
 block(0,0,4.0,3.7,3.45,slate);
 deco(0,3.56,0,4.25,.22,3.95,navy);
 const glyph={N:['101','111','111','101','101'],E:['111','100','110','100','111'],O:['111','101','101','101','111']};
 function sign(side){
  const start=staticBoxes.length;deco(0,2.58,side*1.87,3.55,1.10,.07,deep);
  glow(0,3.17,side*1.91,3.65,.065,.08,side<0?cyan:pink);
  const word='NEON',sz=.19,total=word.length*4-1;
  for(let i=0;i<word.length;i++)for(let row=0;row<5;row++){const line=glyph[word[i]][row];for(let a=0;a<3;){if(line[a]==='0'){a++;continue;}let end=a+1;while(end<3&&line[end]==='1')end++;const px=((i*4+(a+end-1)/2)-(total-1)/2)*sz;glow(side*px,3.0-row*sz,side*1.93,(end-a)*sz*.95,sz*.88,.06,side<0?cyan:pink);a=end;}}
  deco(0,1.02,side*1.88,1.54,2.0,.065,deep);glow(0,2.06,side*1.93,1.65,.08,.08,violet);faceTag(start,2,side,side*1.85);const startX=staticBoxes.length;
  deco(side*2.02,1.95,0,.06,.92,2.8,glass);glow(side*2.07,2.45,0,.08,.10,2.9,side<0?cyan:pink);faceTag(startX,0,side,side*2);
 }
 sign(-1);sign(1);
 // Rooftop beacons and color-band simulations on the wet-looking street.
 deco(0,3.89,0,2.4,.44,1.8,deep);glow(0,4.15,0,2.5,.10,1.9,violet);deco(0,5.0,0,.14,1.6,.14,steel);glow(0,5.8,0,.30,.20,.30,white);
 for(const side of [-1,1]){
  for(let i=0;i<7;i++){const x=side*(2.7+i*.44);deco(x,.014,side*3.0,.18,.013,1.1+i*.13,[.23,.28,.42],0,.18);}
 }
 // Skyline: modest geometry budget, windows on inward-facing facades, rooftops and led accents.
 const skyline=[[22.4,-17,6.4,7.6,9.6],[23.7,-7,8.2,7.2,13.2],[24.0,4.8,7.5,8.0,11.0],[23.0,16,6.6,8.7,15.0]];
 for(const side of [-1,1]){
  for(let i=0;i<skyline.length;i++){
   const [x,z,w,d,h]=skyline[i],X=side*x,Z=side*z,col=i%2?[.15,.20,.31]:[.19,.23,.35],trim=i%2?pink:cyan;
   deco(X,h/2-.3,Z,w,h,d,col);deco(X,h-.24,Z,w+.32,.16,d+.32,deep);
   glow(X-side*(w/2+.02),h-.03,Z,.08,.12,d+.1,trim);
   for(let row=1;row<=Math.floor(h/2.25);row++){
    const y=row*2.05-.12;for(let col=0;col<2;col++)if((row*7+col+i)%5!==0)glow(X-side*(w/2+.03),y,Z+(col-.5)*d*.42,.07,.68,d*.25,(row+col)%3===0?amber:[.42,.67,.90]);
   }
   if(i%2===1){deco(X,h+1,Z,.21,2.1,.21,steel);glow(X,h+2.10,Z,.34,.18,.34,pink);}
  }
  for(const [i,x,h] of [[0,-12,10.2],[1,-2.8,15.8],[2,9.6,12.8]]){
   const X=side*x,Z=side*31.3,w=7.7,d=7.2,c=i===1?[.16,.20,.34]:[.12,.17,.28];
   deco(X,h/2-.5,Z,w,h,d,c);deco(X,h-.44,Z,w+.26,.15,d+.26,navy);
   glow(X,h-.25,Z-side*(d/2+.025),w+.1,.12,.08,i===1?violet:cyan);
   for(let row=1;row<=Math.floor(h/2.4);row++)for(let col=0;col<2;col++)if((row+col+i)%5!==0)glow(X+(col-.5)*w*.42,row*2.1,Z-side*(d/2+.04),w*.25,.58,.07,(row+col)%3===0?amber:[.34,.59,.84]);
  }
 }
 jtSquadTerrain=solid.slice();
}
function jtTerminalArena(){''')
rep("if(map==='terminal')jtTerminalArena();else jtSquadArena();","if(map==='neon')jtNeonArena();else if(map==='terminal')jtTerminalArena();else jtSquadArena();")
rep("Terminal Marítimo NOVO · Estação Javali · 7 bots · 4 vitórias","Cidade Neon NOVO · Terminal Marítimo · Estação Javali · 7 bots · 4 vitórias")
rep("o.textContent=v+(k==='terminal'?' · NOVO':'');","o.textContent=v+(k==='neon'?' · NOVO':'');")
rep("function preview(){svg.replaceChildren();rect(0,0,104,72,'#144757');rect(12,3,80,66,'#596776');rect(16,7,72,58,'#354552');rect(20,7,64,6,'#188dcb');rect(20,59,64,6,'#e97c41');\n  const terminal=jtSquadMapChoice!=='station';\n  if(terminal)", """function preview(){svg.replaceChildren();const neon=jtSquadMapChoice==='neon',rotation=jtSquadMapChoice==='rotate';rect(0,0,104,72,neon?'#16142b':'#144757');rect(12,3,80,66,neon?'#675383':'#596776');rect(16,7,72,58,neon?'#29384e':'#354552');rect(20,7,64,6,'#188dcb');rect(20,59,64,6,'#e97c41');
  const terminal=jtSquadMapChoice==='terminal'||rotation;
  if(neon){const X=x=>52+x*2,Z=z=>36-z*1.27;const b=(x,z,w,d,col)=>rect(X(x-w/2),Z(z+d/2),w*2,d*1.27,col);
    rect(40,14,24,44,'#303c54');rect(39,14,1,44,'#3be8f1');rect(64,14,1,44,'#ff6cb7');
    b(0,0,4,3.7,'#aa80f8');for(const side of [-1,1]){b(side*10.1,side*6.5,4.65,6.35,'#f062b8');b(-side*8.9,side*10.2,4.8,2.85,'#66dbe9');b(side*12.8,-side*11,2.65,4.1,'#778ca8');b(-side*5.8,side*4.9,2.15,2.55,'#68a995');b(side*3.7,-side*9.1,1.65,2.1,'#7d9aba');b(side*12.9,side*1.1,1.85,1.85,'#9b87c6');}}
  else if(terminal)""")
rep("desc.textContent=jtSquadMapChoice==='rotate'?'Alterna entre Terminal e Estação a cada nova partida.':terminal?'NOVO · Píer industrial, guindastes, contêineres empilhados, rotas laterais e alfândega no centro.':'Estação industrial clássica, trilhos, carga e passagem central.';", "desc.textContent=rotation?'Alterna Estação Javali, Terminal Marítimo e Cidade Neon a cada nova partida.':neon?'NOVO · Distrito urbano à noite, lojas iluminadas, ponto de ônibus, avenida central e rotas laterais.':terminal?'Píer industrial, guindastes, contêineres empilhados, rotas laterais e alfândega no centro.':'Estação industrial clássica, trilhos, carga e passagem central.';")
# Separate sky texture without replacing the daylight sky of other arenas
rep('function jtDrawSky(){','''function jtNeonSkyTexture(){
 const canvas=document.createElement('canvas');canvas.width=512;canvas.height=256;const c=canvas.getContext('2d'),im=c.createImageData(512,256);
 for(let y=0;y<256;y++)for(let x=0;x<512;x++){
  const u=x/512,v=y/256,cloud=jtMatNoise(u,v,9,4,403)*.55+jtMatNoise(u,v,23,11,407)*.45;
  const glow=Math.exp(-Math.pow((v-.74)*3.1,2))*(.48+.52*Math.sin(u*Math.PI*2+.7)**2),t=clamp((cloud-.49)*2.1,0,.45),off=(y*512+x)*4;
  im.data[off]=Math.round(11+30*v+49*glow+27*t);im.data[off+1]=Math.round(18+25*v+14*glow+14*t);im.data[off+2]=Math.round(42+42*v+50*glow+30*t);im.data[off+3]=255;
 }c.putImageData(im,0,0);
 for(let i=0;i<95;i++){const x=(i*113.73+31)%512,y=(i*59.37+17)%138;let a=.22+(i%5)*.10;c.fillStyle='rgba(219,231,255,'+a+')';c.fillRect(x,y,i%9===0?2:1,i%9===0?2:1)}
 const g=c.createRadialGradient(383,62,1,383,62,30);g.addColorStop(0,'rgba(218,225,255,.75)');g.addColorStop(.13,'rgba(194,205,255,.25)');g.addColorStop(1,'rgba(150,155,255,0)');c.fillStyle=g;c.fillRect(351,30,64,64);c.fillStyle='#dae6ff';c.beginPath();c.arc(383,62,8.5,0,Math.PI*2);c.fill();return canvas;
}
function jtDrawSky(night=false){''')
rep("const g=jtSkyGPU;gl.useProgram(g.program);","const g=jtSkyGPU;if(night&&!g.nightTex){g.nightTex=gl.createTexture();gl.activeTexture(gl.TEXTURE3);gl.bindTexture(gl.TEXTURE_2D,g.nightTex);gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL,false);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,jtNeonSkyTexture());for(const k of [gl.TEXTURE_MIN_FILTER,gl.TEXTURE_MAG_FILTER])gl.texParameteri(gl.TEXTURE_2D,k,gl.LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.REPEAT);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);}gl.useProgram(g.program);")
rep("gl.bindTexture(gl.TEXTURE_2D,g.tex);gl.uniform1i(g.sampler,3);","gl.bindTexture(gl.TEXTURE_2D,night?g.nightTex:g.tex);gl.uniform1i(g.sampler,3);")
rep("vec3 fogCol=mix(vec3(.22,.27,.31),vec3(.42,.58,.69),outdoor);","vec3 fogCol=outdoor>1.5?vec3(.11,.12,.23):mix(vec3(.22,.27,.31),vec3(.42,.58,.69),outdoor);")
rep("gl.uniform1f(U.outdoor,!lobby&&(valeActiveV36||jtSquadActive||jtTrainActive)?1:0);","gl.uniform1f(U.outdoor,!lobby&&jtNeonScene()?2:!lobby&&(valeActiveV36||jtSquadActive||jtTrainActive)?1:0);")
rep("const lobbyScene=state==='menu'&&!hasGame,outdoorScene=", "const lobbyScene=state==='menu'&&!hasGame,neonScene=!lobbyScene&&jtNeonScene(),outdoorScene=")
rep("if(lobbyScene)gl.clearColor(0,0,0,0);else if(outdoorScene)", "if(lobbyScene)gl.clearColor(0,0,0,0);else if(neonScene)gl.clearColor(.075,.095,.21,1);else if(outdoorScene)")
rep("if(outdoorScene)jtDrawSky();","if(outdoorScene)jtDrawSky(neonScene);")
rep("jtPrepareMaterials(lobbyScene);for(let b of", "jtPrepareMaterials(lobbyScene);const neonCull=neonScene?jtNeonCuller(cam,dir,w/h,aiming?.75:1.12):null;if(neonScene)jtNeonLastDrawn=0;for(let b of")
rep("if(brActive&&!lobbyScene&&Math.hypot(b[0]-cam[0],b[2]-cam[2])>", "if(neonCull&&!neonCull(b))continue;if(neonCull)jtNeonLastDrawn++;if(brActive&&!lobbyScene&&Math.hypot(b[0]-cam[0],b[2]-cam[2])>")
rep("ctx.fillStyle=brActive?'#8caec3':'#303b45';","ctx.fillStyle=jtNeonScene()?'#171c39':brActive?'#8caec3':'#303b45';")
a="(brActive?[.52,.64,.72]:[.22,.27,.31])[k]*fog";assert s.count(a)==2;s=s.replace(a,"(jtNeonScene()?[.11,.12,.23]:brActive?[.52,.64,.72]:[.22,.27,.31])[k]*fog")
rep("V36 · MISSÕES + COLEÇÕES 360°","V36 · CIDADE NEON + MISSÕES")
p.write_text(s)
