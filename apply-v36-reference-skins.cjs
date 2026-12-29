'use strict';
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const catalog=[
{id:'jt_vexia',name:'VEXIA',cost:1000,currency:'diamonds',origin:'shop',c:[.10,.16,.20],suit:'#222832',pants:'#1b202b',accent:'#21dfed',hair:'#bfc3d2',face:'#c78e75',style:'vexia',shape:[1.02,.94,.93,1.05]},
{id:'jt_morrow',name:'MORROW',cost:1000,currency:'diamonds',origin:'shop',c:[.80,.85,.92],suit:'#dce4ef',pants:'#818b9e',accent:'#37baf1',hair:'#593d32',face:'#cb9374',style:'morrow',shape:[1.04,1.15,1.06,1.09]},
{id:'jt_eclipse',name:'ECLIPSE',cost:1000,currency:'diamonds',origin:'shop',c:[.16,.10,.24],suit:'#2b2339',pants:'#251e30',accent:'#c64eff',hair:'#332742',face:'#181321',style:'eclipse',shape:[1.08,1.19,1.12,1.14]}
];
function jtReferenceAtlas(s){
 const cv=document.createElement('canvas');cv.width=cv.height=512;const c=cv.getContext('2d'),W=512;
 const rect=(x,y,w,h,col)=>{c.fillStyle=col;c.fillRect(x,y,w,h)},poly=(pts,col)=>{c.beginPath();pts.forEach(([x,y],i)=>i?c.lineTo(x,y):c.moveTo(x,y));c.closePath();c.fillStyle=col;c.fill()};
 for(const [part,[p,n,uv]] of modelParts.slice(0,6))for(let f=0;f<6;f++){
  const u=uv.slice(f*4,f*4+4),x=Math.round(Math.min(...u.map(t=>t[0]))*W),y=Math.round(Math.min(...u.map(t=>t[1]))*W),w=Math.round(Math.max(...u.map(t=>t[0]))*W)-x,h=Math.round(Math.max(...u.map(t=>t[1]))*W)-y;
  const head=part==='cabeca',torso=part==='torso',arm=part.startsWith('braco'),leg=part.startsWith('perna');
  c.save();c.translate(x,y);c.scale(w,h);c.beginPath();c.rect(0,0,1,1);c.clip();
  rect(0,0,1,1,head?(f===0?s.face:s.hair):leg?s.pants:s.suit);
  const shade=c.createLinearGradient(0,0,1,1);shade.addColorStop(0,'#ffffff35');shade.addColorStop(.5,'#ffffff00');shade.addColorStop(1,'#00000055');rect(0,0,1,1,shade);
  if(head&&f===0){
   if(s.style==='eclipse'){poly([[0,0],[1,0],[.92,.8],[.5,1],[.08,.8]],'#15101c');poly([[.07,.36],[.5,.55],[.93,.36],[.9,.47],[.5,.67],[.10,.47]],s.accent);}
   else{poly([[0,0],[1,0],[1,.30],[.74,.21],[.56,.30],[.29,.19],[0,.33]],s.hair);for(const e of [.22,.61]){poly([[e,.42],[e+.20,.39],[e+.18,.50],[e,.51]],'#30252d');rect(e+.05,.44,.11,.042,'#f7e8e3');rect(e+.09,.43,.045,.065,'#46372e');}poly([[.40,.70],[.60,.68],[.53,.74],[.45,.74]],'#97565a');}
  }
  if(torso&&f<4){poly([[.12,0],[.21,0],[.37,.44],[.20,1],[.12,1],[.27,.46]],s.accent);poly([[.88,0],[.79,0],[.63,.44],[.80,1],[.88,1],[.73,.46]],s.accent);if(s.style==='eclipse'){for(let i=0;i<3;i++){const v=.12+i*.24;poly([[.22,v],[.78,v],[.72,v+.16],[.5,v+.24],[.28,v+.16]],'#493b58');}rect(.43,.16,.14,.09,s.accent);}else{rect(.38,0,.24,.08,s.pants);rect(.70,.19,.13,.05,s.accent);}}
  if(arm&&f<4){rect(.13,0,.11,.75,s.accent);rect(0,.79,1,.05,s.pants);rect(0,.84,1,.16,s.face);}
  if(leg&&f<4){rect(.12,0,.12,.80,s.accent);if(s.style==='eclipse'){poly([[.1,.4],[.9,.4],[.82,.62],[.5,.70],[.18,.62]],'#514361');rect(.39,.48,.22,.11,s.accent);}rect(0,.78,1,.22,s.style==='morrow'?'#dce4ef':'#181d28');rect(0,.96,1,.04,s.accent);}
  c.restore();
 }
 for(const [i,col] of [s.hair,s.accent,s.suit,s.pants,s.face].entries())rect(470+i*8,470,8,8,col);
 return cv.toDataURL('image/png');
}
function jtReferenceDetails(s){
 const uv=i=>[(474+i*8)/512,474/512],out=[],put=(p,c,d,i)=>out.push([p,c,d,uv(i)]);
 if(s.style==='vexia'){put('cabeca',[0,1.98,-.01],[.48,.12,.47],0);for(const k of [-1,1]){put('cabeca',[k*.235,1.76,-.035],[.085,.34,.37],0);put('cabeca',[k*.235,1.65,.14],[.06,.07,.06],1);}put('cabeca',[0,1.76,-.23],[.47,.33,.085],0);}
 else if(s.style==='morrow'){for(const [x,y,z,w] of [[-.15,1.99,0,.19],[.02,2.04,0,.22],[.15,1.99,.02,.19],[-.07,2.08,-.08,.16]])put('cabeca',[x,y,z],[w,.12,.27],0);}
 else{put('cabeca',[0,2.0,-.02],[.52,.13,.51],0);for(const k of [-1,1]){put('cabeca',[k*.245,1.75,-.02],[.08,.40,.42],0);put('torso',[k*.24,1.43,0],[.24,.13,.26],2);}put('cabeca',[0,1.75,-.25],[.5,.36,.07],0);}
 for(const side of ['direita','esquerda']){const k=side==='direita'?-1:1;put('perna_'+side,[k*.125,.065,.025],[.24,.10,.31],1);}
 return out;
}
function jtReferencePreview(s){
 const svg='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 160 220"><rect width="160" height="220" fill="#101825"/><circle cx="80" cy="100" r="62" fill="none" stroke="'+s.accent+'" stroke-width="2"/><path d="M57 82L40 132L52 137L67 105M103 82L120 132L108 137L93 105" fill="'+s.suit+'" stroke="'+s.accent+'" stroke-width="3"/><path d="M59 76Q80 69 101 76L106 121L95 139H65L54 121Z" fill="'+s.suit+'" stroke="'+s.accent+'" stroke-width="3"/><path d="M65 136L60 187H73L80 148L87 187H100L95 136Z" fill="'+s.pants+'" stroke="'+s.accent+'" stroke-width="2"/><rect x="57" y="184" width="18" height="8" rx="3" fill="'+s.accent+'"/><rect x="85" y="184" width="18" height="8" rx="3" fill="'+s.accent+'"/><ellipse cx="80" cy="55" rx="19" ry="23" fill="'+s.face+'"/><path d="M61 55V42Q80 21 99 42V55L92 42L70 47Z" fill="'+s.hair+'"/><path d="M69 55L75 54M85 54L91 55" stroke="'+(s.style==='eclipse'?s.accent:'#39252b')+'" stroke-width="3"/><text x="80" y="211" fill="white" font-family="Arial" font-size="14" text-anchor="middle" font-weight="bold">'+s.name+'</text></svg>';
 return 'data:image/svg+xml;charset=utf-8,'+encodeURIComponent(svg);
}
function patch(s){
 const sub=(a,b)=>{assert.equal(s.split(a).length,2,'Unexpected base '+a.slice(0,100));s=s.replace(a,b)};
 sub('function characterTexture(id){','const jtReferenceCollection='+JSON.stringify(catalog)+';\n'+[jtReferenceAtlas,jtReferenceDetails,jtReferencePreview].map(f=>f.toString()).join('\n')+'\nfunction characterTexture(id){');
 sub("im.src=previewAssets['assets/skins_v25/'+id+'.png'];","const jtSpec=jtReferenceCollection.find(s=>s.id===id);im.src=jtSpec?jtReferenceAtlas(jtSpec):previewAssets['assets/skins_v25/'+id+'.png'];");
 sub('const availableSkinIds=new Set(skins.map(s=>s.id));','for(const s of jtReferenceCollection){skinShapes[s.id]=s.shape;skinDetails[s.id]=jtReferenceDetails(s);skins.push({...s,img:jtReferencePreview(s)});}const availableSkinIds=new Set(skins.map(s=>s.id));');
 return s;
}
assert.equal(new Set(catalog.map(s=>s.id)).size,3);
for(const s of catalog){assert.equal(s.cost,1000);assert(jtReferenceDetails(s).every(d=>d[3].every(v=>v>=0&&v<=1)));assert(jtReferencePreview(s).startsWith('data:image/svg+xml'));}
if(process.argv.includes('--apply')){const f='v35-online/index.html',out=patch(fs.readFileSync(f,'utf8'));for(const m of out.matchAll(/<script(?:\s[^>]*)?>([\s\S]*?)<\/script>/gi))if(m[1].trim())new vm.Script(m[1]);fs.writeFileSync(f,out);console.log('PASS: three new store skins, own atlas, accessories, price and syntax');}
