'use strict';const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');const file=process.argv[2]||'v35-online/index.html';let s=fs.readFileSync(file,'utf8');
function one(a,b){assert.equal(s.split(a).length,2,'anchor '+a.slice(0,140));s=s.replace(a,b);}
const vOld=s.match(/const vs=`[^\n]*`;/);const fOld=s.match(/const fs=`[^\n]*`;/);assert(vOld&&fOld);
const vs=`const vs=\`attribute vec3 p;attribute vec3 n;uniform mat4 vp;uniform vec3 pos,scale;uniform float rot,tilt;varying vec3 normal;varying vec3 world;varying vec3 surfacePoint;varying vec3 cubePoint;varying vec3 localNormal;void main(){float c=cos(rot),s=sin(rot);float ct=cos(tilt),st=sin(tilt);vec3 q=p*scale;surfacePoint=q;cubePoint=p;localNormal=n;q=vec3(q.x,q.y*ct-q.z*st,q.y*st+q.z*ct);vec3 nn=vec3(n.x,n.y*ct-n.z*st,n.y*st+n.z*ct);world=vec3(q.x*c+q.z*s,q.y,-q.x*s+q.z*c)+pos;normal=vec3(nn.x*c+nn.z*s,nn.y,-nn.x*s+nn.z*c);gl_Position=vp*vec4(world,1.);}\`;`;
const frag=`const fs=\`precision mediump float;uniform vec3 color;uniform vec3 eye;uniform float emissive,alpha,material,sceneShadow,outdoor;uniform sampler2D materialAtlas,floorShadow;varying vec3 normal;varying vec3 world;varying vec3 surfacePoint;varying vec3 cubePoint;varying vec3 localNormal;
void main(){
 vec3 Nn=normalize(normal);vec3 sun=normalize(vec3(-.35,.85,.42));float light=.48+.52*max(dot(Nn,sun),0.);float dist=distance(eye,world);vec3 col;
 if(material>.5&&emissive<.85){
  float k=material-1.;vec2 tile=vec2(mod(k,4.),floor(k/4.));
  bool top=abs(localNormal.y)>.5;vec2 plane=top?world.xz:abs(localNormal.x)>.5?vec2(surfacePoint.z,world.y):vec2(surfacePoint.x,world.y);
  vec2 faceA=top?cubePoint.xz:abs(localNormal.x)>.5?cubePoint.zy:cubePoint.xy;
  float rate=material<1.5?.255:material<2.5?.34:material<3.5?.46:material<4.5?.49:material<5.5?.36:material<6.5?.38:material<7.5?.36:.42;
  vec2 f=fract(plane*rate);vec2 tileUV=(tile+(.006+f*.988))/vec2(4.,2.);
  vec4 tex=texture2D(materialAtlas,tileUV);
  float nearDetail=1.-smoothstep(26.,60.,dist);
  vec3 texel=mix(vec3(1.),tex.rgb*1.30,nearDetail);
  float bevel=.87+.13*smoothstep(.0,.045,min(.5-abs(faceA.x),.5-abs(faceA.y)));
  float baseAO=top?1.:mix(.78,1.,smoothstep(.0,1.35,world.y));
  float illum=.57+.43*max(dot(Nn,sun),0.);
  float metal=(material>2.5&&material<3.5)?1.:(material>5.5&&material<6.5)?.42:0.;
  vec3 H=normalize(sun+normalize(eye-world));float shine=pow(max(dot(Nn,H),0.),mix(12.,36.,1.-tex.a))*(1.-tex.a)*metal*.20;
  col=clamp(color*texel*illum*baseAO*bevel+shine,0.,1.);
  if(sceneShadow>.5&&top&&normal.y>.65&&world.y<.13&&material<1.5){
   vec2 uv=clamp((world.xz+vec2(17.5,23.5))/vec2(35.,47.),vec2(.0),vec2(1.));
   col*=mix(.42,1.,texture2D(floorShadow,uv).r);
  }
  col=mix(col,color,emissive);
 }else{
  float grain=fract(sin(dot(floor(world*33.),vec3(12.9898,78.233,37.719)))*43758.5453);float detail=.91+grain*.15;col=color*mix(light,1.,emissive)*mix(detail,1.,emissive);
 }
 float fog=clamp((dist-29.)/67.,0.,.60);vec3 fogCol=mix(vec3(.22,.27,.31),vec3(.42,.58,.69),outdoor);
 gl_FragColor=vec4(mix(col,fogCol,fog),alpha);
}\`;`;
one(vOld[0],vs);one(fOld[0],frag);
one("['vp','pos','scale','rot','tilt','color','eye','emissive','alpha']","['vp','pos','scale','rot','tilt','color','eye','emissive','alpha','material','materialAtlas','floorShadow','sceneShadow','outdoor']");
const materialCode=`
// Deterministic, original material atlas. 8 tiles, 256px each, generated once.
// RGB = albedo with baked micro-relief; A = roughness. No external assets.
let jtMaterialQuality='detail',jtAtlasGPU=null,jtShadowGPU=null,jtShadowSource=null,jtLastMaterial=-1,jtSkyGPU=null;
try{if(gameStorage.getItem('jt_material_quality_v36')==='light')jtMaterialQuality='light';}catch{}
const jtMatCache=new WeakMap(),jtMatNames=['SEM MATERIAL','CONCRETO DE PISO','CONCRETO DE PAREDE','METAL CORRUGADO','MADEIRA','ALVENARIA','METAL PINTADO','ASFALTO','REBOCO'];
function jtMatHash(x,y,k){let n=Math.imul(x+197,374761393)^Math.imul(y+269,668265263)^Math.imul(k+73,1442695041);n=Math.imul(n^(n>>>13),1274126177);return ((n^(n>>>16))>>>0)/4294967295;}
function jtMatNoise(u,v,p,q,k){const x=u*p,y=v*q,i=Math.floor(x),j=Math.floor(y),a=x-i,b=y-j,A=a*a*(3-2*a),B=b*b*(3-2*b),wrap=(n,m)=>(n%m+m)%m;
 const f=(x,y)=>jtMatHash(wrap(x,p),wrap(y,q),k);return (f(i,j)*(1-A)+f(i+1,j)*A)*(1-B)+(f(i,j+1)*(1-A)+f(i+1,j+1)*A)*B;}
function jtGenerateMaterials(){
 const tile=256,canvas=document.createElement('canvas');canvas.width=tile*4;canvas.height=tile*2;const ctx=canvas.getContext('2d'),data=ctx.createImageData(canvas.width,canvas.height),dst=data.data;
 const lim=v=>Math.max(0,Math.min(255,Math.round(v))),frac=v=>v-Math.floor(v),edge=v=>Math.min(frac(v),1-frac(v));
 for(let k=0;k<8;k++)for(let y=0;y<tile;y++)for(let x=0;x<tile;x++){
   const u=x/tile,v=y/tile,a=jtMatNoise(u,v,4,4,k+1),b=jtMatNoise(u,v,13,13,k+19),c=jtMatNoise(u,v,43,43,k+37),d=jtMatHash(x,y,k+59),grain=(d-.5)*19;
   let tone=195+(a-.5)*35+(b-.5)*27+(c-.5)*13+grain,rr=0,gg=0,bb=0,rough=218;
   if(k===0){ // concrete slabs, chips, mineral stains, small branching fissures
    const joint=Math.min(edge(u*2),edge(v*2));if(joint<.009)tone-=58*(1-joint/.009);else if(joint<.022)tone+=13*(1-joint/.022);
    const crack=Math.abs(Math.sin((u*2.0+v*.67+.035*Math.sin(v*18.5)+.026*Math.sin(v*49.))*Math.PI*2));if(crack<.025&&b>.44)tone-=30*(1-crack/.025);
    if(c>.74)tone-=20;if(d>.974)tone+=27;if(d<.017)tone-=32;rr=3;bb=-5;rough=232;
   }else if(k===1){ // concrete wall: formwork grid, damp streaks, bolt depressions
    tone+=28*(jtMatNoise(u,v,36,5,121)-.5);const seam=Math.min(edge(u*2),edge(v*2));if(seam<.008)tone-=41*(1-seam/.008);
    const bx=edge(u*4-.5),by=edge(v*4-.5);if(Math.hypot(bx,by)<.035)tone-=45;if(Math.hypot(bx,by)>.035&&Math.hypot(bx,by)<.05)tone+=12;
    if(a<.28){tone-=19;rr=7;gg=2;bb=-8;}rough=229;
   }else if(k===2){ // corrugated painted steel, rib profiles and scuff/rust
    const rib=Math.cos(u*Math.PI*2*13),relief=Math.sin(u*Math.PI*2*13);tone=184+relief*22+Math.max(0,rib)*19+(a-.5)*29+(c-.5)*19+grain*.65;
    if(edge(v*3)<.006)tone-=34;if(edge(u*4)<.007&&edge(v*6)<.06)tone-=25;
    if(a>.73&&b>.50){tone-=23;rr=26;gg=4;bb=-19;}rough=150+Math.round(b*54);
   }else if(k===3){ // uneven wooden grain and plank cuts
    const w=jtMatNoise(u,v,42,3,81),g=Math.sin((u*32+.15*jtMatNoise(u,v,8,4,49))*Math.PI*2);tone=181+(w-.5)*45+g*9+(a-.5)*26+grain*.40;
    const seam=edge(u*5);if(seam<.013)tone-=44*(1-seam/.013);if(edge(v*2+.35*Math.floor(u*5))<.009)tone-=28;
    const knot=Math.hypot(edge(u*3-.35),edge(v*2-.28)*.55);if(knot<.13)tone-=24*(1-knot/.13);rr=14;gg=2;bb=-18;rough=230;
   }else if(k===4){ // staggered stone/brick bonds and mortar relief
    const row=Math.floor(v*8),uu=u*4+(row%2)*.5,col=Math.floor(uu),m=Math.min(edge(uu),edge(v*8));
    tone=182+(jtMatHash(col%4,row,66)-.5)*52+(b-.5)*20+(c-.5)*16+grain*.62;
    if(m<.065){tone=120+18*b+grain*.5;rr=4;bb=-1;}else if(m<.10)tone+=20;else{rr=9;bb=-9;}
    rough=238;
   }else if(k===5){ // chipped paint and mild oxidation for crates/doors
    tone=202+(a-.5)*24+(b-.5)*25+(c-.5)*16+grain*.72;
    if(a<.27&&b<.43){tone-=35;rr=14;bb=-11;}if(edge(v*3+.35*u)<.005&&c>.57)tone-=29;rough=165+Math.round(b*45);
   }else if(k===6){ // asphalt aggregate
    tone=164+(a-.5)*22+(b-.5)*19+(c-.5)*30+grain*1.9;if(d>.88)tone+=36;if(d<.09)tone-=23;bb=2;rough=244;
   }else{ // weathered plaster
    tone=213+(a-.5)*46+(b-.5)*37+(c-.5)*15+grain*.5;if(a<.19){tone-=24;rr=8;bb=-9;}rough=239;
   }
   const off=((Math.floor(k/4)*tile+y)*canvas.width+(k%4)*tile+x)*4;dst[off]=lim(tone+rr);dst[off+1]=lim(tone+gg);dst[off+2]=lim(tone+bb);dst[off+3]=lim(rough);
 }ctx.putImageData(data,0,0);return canvas;
}
function jtSkyTexture(){
 const canvas=document.createElement('canvas');canvas.width=512;canvas.height=256;const c=canvas.getContext('2d'),im=c.createImageData(512,256);
 for(let y=0;y<256;y++)for(let x=0;x<512;x++){const u=x/512,v=y/256,h=clamp(v,0,1),a=jtMatNoise(u,v,9,5,299),b=jtMatNoise(u,v,21,12,301),d=jtMatNoise(u,v,47,23,303),n=.57*a+.29*b+.14*d;const t=clamp((n-.52)/.18,0,1),mask=t*t*(3-2*t)*clamp((.90-v)/.22,0,1)*.88,sky=[52+110*h,120+90*h,187+49*h],cloud=[228+21*t,239+12*t,248+6*t],off=(y*512+x)*4;for(let k=0;k<3;k++)im.data[off+k]=Math.round(sky[k]*(1-mask)+cloud[k]*mask);im.data[off+3]=255;}c.putImageData(im,0,0);return canvas;
}
function jtDrawSky(){
 if(fallback)return;
 if(!jtSkyGPU){const p=gl.createProgram();gl.attachShader(p,shader(gl.VERTEX_SHADER,'attribute vec2 p;varying vec2 v;void main(){v=p*.5+.5;gl_Position=vec4(p,0.,1.);}'));gl.attachShader(p,shader(gl.FRAGMENT_SHADER,'precision mediump float;varying vec2 v;uniform sampler2D sky;uniform vec2 offset;void main(){gl_FragColor=texture2D(sky,vec2(fract(v.x+offset.x),clamp(1.-v.y+offset.y,0.,1.)));}'));gl.linkProgram(p);if(!gl.getProgramParameter(p,gl.LINK_STATUS))throw Error(gl.getProgramInfoLog(p));const buffer=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,buffer);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,1,-1,1,1,-1,-1,1,1,-1,1]),gl.STATIC_DRAW);const tex=gl.createTexture();gl.activeTexture(gl.TEXTURE3);gl.bindTexture(gl.TEXTURE_2D,tex);gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL,false);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,jtSkyTexture());for(const k of [gl.TEXTURE_MIN_FILTER,gl.TEXTURE_MAG_FILTER])gl.texParameteri(gl.TEXTURE_2D,k,gl.LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.REPEAT);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);jtSkyGPU={program:p,buffer,tex,pos:gl.getAttribLocation(p,'p'),offset:gl.getUniformLocation(p,'offset'),sampler:gl.getUniformLocation(p,'sky')};}
 const g=jtSkyGPU;gl.useProgram(g.program);gl.disable(gl.DEPTH_TEST);gl.depthMask(false);gl.bindBuffer(gl.ARRAY_BUFFER,g.buffer);gl.enableVertexAttribArray(g.pos);gl.vertexAttribPointer(g.pos,2,gl.FLOAT,false,8,0);gl.activeTexture(gl.TEXTURE3);gl.bindTexture(gl.TEXTURE_2D,g.tex);gl.uniform1i(g.sampler,3);gl.uniform2f(g.offset,Math.atan2(dir[0],dir[2])/(Math.PI*2),-dir[1]*.35);gl.drawArrays(gl.TRIANGLES,0,6);gl.depthMask(true);gl.enable(gl.DEPTH_TEST);if(g.pos!==P&&g.pos!==N)gl.disableVertexAttribArray(g.pos);gl.activeTexture(gl.TEXTURE0);gl.useProgram(prog);gl.bindBuffer(gl.ARRAY_BUFFER,buf);gl.enableVertexAttribArray(P);gl.enableVertexAttribArray(N);gl.vertexAttribPointer(P,3,gl.FLOAT,false,24,0);gl.vertexAttribPointer(N,3,gl.FLOAT,false,24,12);
}
function jtMaterialClass(b,lobby=false){if(jtMatCache.has(b))return jtMatCache.get(b);const [x,y,z,w,h,d,c,r=0,e=0]=b;let k=0;const red=c[0],green=c[1],blue=c[2],sat=Math.max(...c)-Math.min(...c),warm=red>green*1.14&&green>blue*1.13;
 if(e>.14||h<=.025||Math.min(w,d)<.075)k=0;
 else if(lobby){if(warm&&w*d>.20&&(y<1.6||h>.45))k=4;else if(h>.35&&w*d>.4&&y<1.4)k=sat>.17?3:5;}
 else if(y<.13&&h<.7&&w>13&&d>13)k=1;
 else if(h>1.3&&Math.min(w,d)<.85&&Math.max(w,d)>15)k=warm||red>.67?5:2;
 else if(warm&&red<.73&&blue<.29&&w*d>.45)k=4;
 else if(h>1.48&&w*d>4.0&&sat>.17)k=3;
 else if(h>.45&&w*d>.55)k=red>.65&&green>.55&&blue<green*.9?8:(sat>.20?6:2);
 else if(h<.55&&w*d>2.3&&y>=0)k=warm?4:6;
 jtMatCache.set(b,k);return k;
}
function jtMaterialSet(k){if(jtLastMaterial!==k){gl.uniform1f(U.material,k);jtLastMaterial=k;}}
function jtBindMaterialTextures(){if(fallback||jtAtlasGPU)return;const atlas=jtGenerateMaterials();jtAtlasGPU=gl.createTexture();gl.activeTexture(gl.TEXTURE1);gl.bindTexture(gl.TEXTURE_2D,jtAtlasGPU);gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL,false);gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,false);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,atlas);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.LINEAR);for(const q of [gl.TEXTURE_WRAP_S,gl.TEXTURE_WRAP_T])gl.texParameteri(gl.TEXTURE_2D,q,gl.CLAMP_TO_EDGE);gl.generateMipmap(gl.TEXTURE_2D);gl.uniform1i(U.materialAtlas,1);
 jtShadowGPU=gl.createTexture();gl.activeTexture(gl.TEXTURE2);gl.bindTexture(gl.TEXTURE_2D,jtShadowGPU);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,1,1,0,gl.RGBA,gl.UNSIGNED_BYTE,new Uint8Array([255,255,255,255]));for(const k of [gl.TEXTURE_MIN_FILTER,gl.TEXTURE_MAG_FILTER])gl.texParameteri(gl.TEXTURE_2D,k,gl.LINEAR);for(const k of [gl.TEXTURE_WRAP_S,gl.TEXTURE_WRAP_T])gl.texParameteri(gl.TEXTURE_2D,k,gl.CLAMP_TO_EDGE);gl.uniform1i(U.floorShadow,2);gl.activeTexture(gl.TEXTURE0);
}
function jtBakeFloorShadows(){if(fallback||jtShadowSource===solid)return;jtShadowSource=solid;const canvas=document.createElement('canvas');canvas.width=canvas.height=256;const c=canvas.getContext('2d'),X=x=>(x+17.5)*256/35,Z=z=>(z+23.5)*256/47;
 c.fillStyle='#ffffff';c.fillRect(0,0,256,256);
 // Static directional penumbra and contact occlusion, evaluated once per arena.
 for(const b of solid){if(b.h<.22||b.y>1.5)continue;const left=X(b.x-b.w/2),top=Z(b.z-b.d/2),ww=b.w*256/35,hh=b.d*256/47,dx=b.h*.43*256/35,dz=-b.h*.53*256/47;
  for(let k=3;k>=1;k--){const f=k/3,pad=2.8*k;c.fillStyle='rgba(0,0,0,'+(k===1?.21:.075)+')';c.fillRect(left+dx*f-pad,top+dz*f-pad,ww+2*pad,hh+2*pad);}
  c.fillStyle='rgba(0,0,0,.24)';c.fillRect(left-2,top-2,ww+4,hh+4);
 }
 gl.activeTexture(gl.TEXTURE2);gl.bindTexture(gl.TEXTURE_2D,jtShadowGPU);gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL,false);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,canvas);gl.activeTexture(gl.TEXTURE0);
}
function jtPrepareMaterials(lobby){if(!fallback){jtBindMaterialTextures();if(!lobby&&!brActive&&jtMaterialQuality==='detail')jtBakeFloorShadows();}gl.uniform1f(U.sceneShadow,!lobby&&!brActive&&!fallback&&jtMaterialQuality==='detail'?1:0);gl.uniform1f(U.outdoor,!lobby&&(valeActiveV36||jtSquadActive||jtTrainActive)?1:0);}
function jtDrawStatic(b,lobby){const k=fallback||jtMaterialQuality==='light'?0:jtMaterialClass(b,lobby);box(b[0],b[1],b[2],b[3],b[4],b[5],b[6],b[7]||0,b[8]||0,b[9]||0,k);}
function jtSaveMaterials(){try{gameStorage.setItem('jt_material_quality_v36',jtMaterialQuality)}catch{}}
`;
one('const C={floor:',materialCode+'\nconst C={floor:');
one('function box(x,y,z,w,h,d,c,r=0,e=0,tilt=0){gl.uniform1f(U.tilt,tilt);','function box(x,y,z,w,h,d,c,r=0,e=0,tilt=0,mat=0){jtMaterialSet(mat);gl.uniform1f(U.tilt,tilt);');
one('gl.uniform3fv(U.eye,cam);for(let b of (state===\'menu\'&&!hasGame?lobbyStage:staticBoxes))','gl.uniform3fv(U.eye,cam);jtPrepareMaterials(lobbyScene);for(let b of (state===\'menu\'&&!hasGame?lobbyStage:staticBoxes))');
one('continue;box(...b)}if(valeActiveV36&&!lobbyScene)','continue;jtDrawStatic(b,lobbyScene)}jtMaterialSet(0);if(valeActiveV36&&!lobbyScene)');
// User-selectable light setting, and original procedural sky for outdoor arenas.
one("+line('ASSISTÊNCIA DE MIRA'","+line('GRÁFICOS DO CENÁRIO','<select id=\"jtMaterialUi\"><option value=\"detail\">Detalhado — materiais e sombras</option><option value=\"light\">Leve — desempenho</option></select>')+line('ASSISTÊNCIA DE MIRA'");
one("if(page==='settings'){initMusicSettings();","if(page==='settings'){initMusicSettings();$('jtMaterialUi').value=jtMaterialQuality;$('jtMaterialUi').onchange=e=>{jtMaterialQuality=e.target.value==='light'?'light':'detail';jtSaveMaterials()};");
one("const lobbyScene=state==='menu'&&!hasGame;cv.style.background=lobbyScene?","const lobbyScene=state==='menu'&&!hasGame,outdoorScene=!lobbyScene&&(valeActiveV36||jtSquadActive||jtTrainActive)&&jtMaterialQuality==='detail'&&!fallback;cv.style.background=lobbyScene?");
one("100%)':'#303b45';if(lobbyScene)gl.clearColor(0,0,0,0);","100%)':'#303b45';if(lobbyScene)gl.clearColor(0,0,0,0);else if(outdoorScene)gl.clearColor(.40,.68,.87,1);");
one("}}gl.uniformMatrix4fv(U.vp,false,matmul(proj(aiming?", "}}if(outdoorScene)jtDrawSky();gl.uniformMatrix4fv(U.vp,false,matmul(proj(aiming?");
one('V36 · CAMPO DE TREINO + 4V4','V36 · MATERIAIS + TREINO + 4V4');
for(const m of s.matchAll(/<script(?:\s[^>]*)?>([\s\S]*?)<\/script>/gi))if(m[1].trim())new vm.Script(m[1]);fs.writeFileSync(file,s);console.log('PASS materials, texture atlas, baked floor shadows, lightweight setting, inline syntax');
