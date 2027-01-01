from pathlib import Path
import json, sys
d=Path(sys.argv[1]);p=d/'index.html';s=p.read_text()
def rep(a,b):
 global s
 assert s.count(a)==1,(a[:120],s.count(a))
 s=s.replace(a,b,1)
thumbs_path=Path(__file__).with_name("jt-colecoes-thumbnails.json")
thumbs=json.loads(thumbs_path.read_text()) if thumbs_path.exists() else {}
new=[
 dict(id='jt_mare_de_aco',name='MARÉ DE AÇO',cost=1000,currency='diamonds',origin='shop',c=[.11,.30,.39],suit='#254858',pants='#202f39',accent='#60dce6',trim='#b7dbe1',hair='#292629',face='#b98160',motif='wave',group='expedicao',description='Jaqueta naval, linhas de maré e calça cargo.',shape=[1.01,1.04,1.02,1.04]),
 dict(id='jt_rota_solar',name='ROTA SOLAR',cost=1000,currency='diamonds',origin='shop',c=[.61,.34,.13],suit='#a76529',pants='#3b392e',accent='#ffd477',trim='#f5e7b4',hair='#4a2d20',face='#d2a078',motif='sun',group='expedicao',description='Casaco de expedição, sol bordado e bolsos utilitários.',shape=[1.00,1.07,1.02,1.07]),
 dict(id='jt_pulso_jade',name='PULSO JADE',cost=1000,currency='diamonds',origin='shop',c=[.12,.28,.21],suit='#273e36',pants='#202824',accent='#86fbb8',trim='#c6e6c9',hair='#231b19',face='#9d694c',motif='pulse',group='pulso',description='Roupa urbana verde, trilhas luminosas e joelheiras.',shape=[1.02,.98,.97,1.03]),
 dict(id='jt_magenta_77',name='MAGENTA 77',cost=1000,currency='diamonds',origin='shop',c=[.50,.13,.29],suit='#67334c',pants='#29283e',accent='#f89ed6',trim='#eed8fa',hair='#a99ba9',face='#c58c72',motif='bolt',group='pulso',description='Streetwear roxo, raios e acabamento refletivo.',shape=[1.03,1.08,1.02,1.04])
]
rep('function jtReferenceAtlas(s){','const jtNewThumbs='+json.dumps(thumbs,separators=(',',':'))+';\nconst jtNewCollection='+json.dumps(new,separators=(',',':'),ensure_ascii=False)+';\nlet jtPreviewId=null,jtPreviewAngle=0,jtPreviewFrom="shop",jtPreviewDrag=null,jtShopGroup="novidades";\n'+'''function jtOriginalAtlas(s){
 const cv=document.createElement('canvas');cv.width=cv.height=1024;const c=cv.getContext('2d'),W=cv.width;
 function fill(x,y,w,h,col){c.fillStyle=col;c.fillRect(x,y,w,h)}
 function poly(pts,col){c.beginPath();pts.forEach(([x,y],i)=>i?c.lineTo(x,y):c.moveTo(x,y));c.closePath();c.fillStyle=col;c.fill()}
 function ellipse(x,y,rx,ry,col){c.beginPath();c.ellipse(x,y,rx,ry,0,0,Math.PI*2);c.fillStyle=col;c.fill()}
 function stroke(pts,col,w=.02){c.beginPath();pts.forEach(([x,y],i)=>i?c.lineTo(x,y):c.moveTo(x,y));c.strokeStyle=col;c.lineWidth=w;c.lineJoin='round';c.lineCap='round';c.stroke()}
 function emblem(x,y,k){c.save();c.translate(x,y);c.scale(k,k);if(s.motif==='wave'){for(let n=0;n<3;n++)stroke([[-.4,-.2+n*.2],[-.15,-.35+n*.2],[.08,-.14+n*.2],[.4,-.28+n*.2]],s.accent,.075)}
 else if(s.motif==='sun'){ellipse(0,0,.26,.26,s.accent);for(let i=0;i<10;i++){const a=i*Math.PI/5;stroke([[Math.cos(a)*.34,Math.sin(a)*.34],[Math.cos(a)*.43,Math.sin(a)*.43]],s.trim,.06)}}else if(s.motif==='pulse'){stroke([[-.45,.14],[-.20,.14],[-.09,-.23],[.08,.30],[.22,-.08],[.45,-.08]],s.accent,.085)}else{poly([[-.1,-.43],[.31,-.43],[.04,-.02],[.35,-.02],[-.30,.42],[-.07,.07],[-.37,.07]],s.accent)}c.restore()}
 for(const [part,[p,n,uv]] of modelParts.slice(0,6))for(let f=0;f<6;f++){
 const u=uv.slice(f*4,f*4+4),x=Math.round(Math.min(...u.map(v=>v[0]))*W),y=Math.round(Math.min(...u.map(v=>v[1]))*W),w=Math.round(Math.max(...u.map(v=>v[0]))*W)-x,h=Math.round(Math.max(...u.map(v=>v[1]))*W)-y;
 const head=part==='cabeca',torso=part==='torso',arm=part.startsWith('braco'),leg=part.startsWith('perna');
 c.save();c.translate(x,y);c.scale(w,h);c.beginPath();c.rect(0,0,1,1);c.clip();
 fill(0,0,1,1,head?(f===4?s.hair:s.face):leg?s.pants:s.suit);
 const shade=c.createLinearGradient(0,0,1,1);shade.addColorStop(0,'#ffffff30');shade.addColorStop(.45,'#ffffff00');shade.addColorStop(1,'#0000004c');fill(0,0,1,1,shade);
 if(head){if(f===0){poly([[0,0],[1,0],[1,.26],[.83,.22],[.68,.16],[.37,.22],[.12,.24],[0,.34]],s.hair);for(let i=0;i<25;i++){let a=i/24;stroke([[a-.1,0],[a-.05,.1],[a,.18+.035*Math.sin(i*.4)]],'#ffffff20',.006)}
 for(const a of [.30,.67]){stroke([[a-.08,.405],[a+.07,.39]],'#332721',.026);ellipse(a,.46,.072,.028,'#574036');ellipse(a,.46,.056,.018,'#e6d6c4');ellipse(a+.008,.458,.024,.021,'#392b24');ellipse(a+.014,.451,.008,.007,'#f7eee4')}
 ellipse(.50,.60,.065,.045,'#00000012');ellipse(.47,.627,.018,.009,'#5c392c');ellipse(.54,.627,.018,.009,'#5c392c');stroke([[.41,.71],[.50,.722],[.59,.71]],'#794e40',.017);
 }else if(f===1){poly([[0,0],[1,0],[1,.72],[.8,.80],[.20,.80],[0,.72]],s.hair);}else if(f===2||f===3){poly([[0,0],[1,0],[1,.28],[.81,.30],[.62,.24],[.18,.28],[0,.40]],s.hair);ellipse(.5,.52,.13,.13,'#986d51');ellipse(.52,.53,.07,.082,'#76523e')}else if(f===4){for(let i=0;i<30;i++)stroke([[i/30,0],[i/30-.04,.42],[i/30+.05,1]],'#ffffff18',.007);}
 }else{
 for(let i=1;i<48;i++)fill(i/48,0,.003,1,i%2?'#ffffff0a':'#00000010');for(let j=1;j<40;j++)fill(0,j/40,1,.004,'#ffffff08');
 if(torso){fill(0,.90,1,.10,'#19252b');fill(.47,.04,.06,.86,'#111b21');fill(.49,.04,.014,.86,s.trim);
 if(f===0){poly([[.06,.07],[.34,.02],[.49,.34],[.32,.50],[.10,.24]],'#00000045');poly([[.94,.07],[.66,.02],[.51,.34],[.68,.50],[.90,.24]],'#00000045');stroke([[.09,.12],[.30,.07],[.42,.34]],s.accent,.03);stroke([[.91,.12],[.70,.07],[.58,.34]],s.accent,.03);emblem(.25,.52,.27);fill(.61,.43,.26,.20,'#15232988');fill(.63,.45,.22,.032,s.trim);fill(.15,.75,.27,.075,'#17212a');fill(.58,.75,.27,.075,'#17212a')}
 else if(f===1){fill(.12,.14,.76,.66,'#00000032');stroke([[.15,.25],[.15,.14],[.85,.14],[.85,.25]],s.trim,.024);emblem(.5,.43,.82);c.fillStyle=s.trim;c.textAlign='center';c.font='bold .105px Arial';c.fillText(s.group==='expedicao'?'EXPEDIÇÃO':'PULSO',.5,.79);}
 else if(f===2||f===3){stroke([[.14,.14],[.18,.50],[.60,.80]],s.accent,.035);fill(.1,.79,.8,.035,s.trim)}
 }else if(arm){fill(0,.08,1,.07,s.accent);fill(.18,.2,.64,.22,'#00000038');if(f<4)emblem(.5,.31,.42);stroke([[.12,.56],[.86,.56]],s.trim,.035);fill(0,.77,1,.08,'#141a1f');fill(0,.86,1,.14,'#263037');}
 else if(leg){if(f<4){fill(.12,.13,.17,.48,'#00000026');fill(.69,.13,.17,.48,'#00000026');fill(.13,.18,.1,.31,s.trim);fill(.69,.58,.17,.09,s.accent);poly([[.22,.49],[.77,.49],[.80,.62],[.68,.66],[.32,.66],[.19,.62]],'#00000045');stroke([[.24,.50],[.74,.50]],s.trim,.018)}fill(0,.80,1,.20,'#17212a');fill(0,.94,1,.027,s.accent);}
 // Individual clothing cuts and insignia, not merely alternate colors.
 if(torso&&f===0&&s.motif==='sun'){fill(.12,.34,.30,.29,'#66431f');fill(.58,.34,.30,.29,'#66431f');poly([[.10,.34],[.43,.34],[.40,.45],[.13,.45]],'#cea15a');poly([[.57,.34],[.90,.34],[.87,.45],[.60,.45]],'#cea15a');ellipse(.26,.414,.026,.021,s.trim);ellipse(.74,.414,.026,.021,s.trim);for(let y=.20;y<.85;y+=.14)ellipse(.50,y,.022,.018,s.accent);poly([[.09,.05],[.34,.04],[.32,.22],[.10,.18]],'#d19a51');poly([[.66,.04],[.91,.05],[.90,.18],[.68,.22]],'#d19a51');}
 if(torso&&f===0&&s.motif==='pulse'){poly([[0,.03],[.43,.04],[.42,.32],[.13,.68],[0,.58]],'#141f1a');stroke([[.05,.11],[.32,.11],[.32,.31],[.15,.50],[.15,.72]],s.accent,.032);stroke([[.63,.12],[.86,.12],[.86,.48],[.74,.65],[.74,.84]],s.accent,.028);for(const [x,y] of [[.15,.72],[.74,.84],[.32,.31]])ellipse(x,y,.036,.028,s.trim);emblem(.65,.40,.45);}
 if(torso&&s.motif==='bolt'&&(f===0||f===1)){fill(0,.08,1,.20,'#36263e');fill(0,.35,1,.08,s.accent);fill(0,.46,1,.035,s.trim);c.fillStyle=s.trim;c.textAlign='center';c.font='bold .32px Arial';c.fillText('77',f===0?.70:.5,f===0?.80:.76);if(f===1)emblem(.5,.27,.22);}
 if(arm&&f<4&&s.motif==='sun'){fill(0,.28,1,.27,'#9c6a34');fill(.10,.30,.80,.06,s.trim);fill(.24,.43,.52,.04,'#392c21')}
 if(arm&&f<4&&s.motif==='bolt'){fill(0,.20,1,.05,s.trim);fill(0,.30,1,.035,s.accent);fill(0,.68,1,.05,s.trim)}
 if(leg&&f<4&&s.motif==='sun'){fill(.09,.14,.28,.35,'#6b5737');fill(.07,.14,.32,.08,'#b49355');fill(.67,.22,.23,.29,'#5a4a32');fill(.67,.22,.23,.055,s.trim)}
 if(leg&&f<4&&s.motif==='pulse')stroke([[.13,.16],[.28,.16],[.28,.35],[.12,.49],[.12,.70]],s.accent,.035);
 if(leg&&f<4&&s.motif==='bolt'){fill(.12,.15,.065,.65,s.accent);fill(.22,.15,.025,.65,s.trim)}
 }c.restore();}
 return cv.toDataURL('image/png');
}
function jtReferenceAtlas(s){''')
rep("const jtSpec=jtReferenceCollection.find(s=>s.id===id);im.src=id==='classic'?jtClassicHumanAtlas():jtSpec?jtReferenceAtlas(jtSpec):previewAssets", "const jtSpec=jtReferenceCollection.find(s=>s.id===id),jtNew=jtNewCollection.find(s=>s.id===id);im.src=id==='classic'?jtClassicHumanAtlas():jtNew?jtOriginalAtlas(jtNew):jtSpec?jtReferenceAtlas(jtSpec):previewAssets")
rep("}const availableSkinIds=new Set(skins.map(s=>s.id));","}for(const s of jtNewCollection){skinShapes[s.id]=s.shape;skinDetails[s.id]=[];skins.push({...s,img:jtNewThumbs[s.id]||jtReferencePreview(s)});}const availableSkinIds=new Set(skins.map(s=>s.id));")
# preview renderer uses same 3D character, never changes profile
rep('const skinId=isBot?(a.skinId||"classic"):skinDef().id,skinImage','const skinId=isBot?(a.skinId||"classic"):(a===hero&&jtPreviewId?jtPreviewId:skinDef().id),skinImage')
rep("const gripAttached=arm&&!dead&&!(a.emoteT>0);","const gripAttached=arm&&!dead&&!(a.emoteT>0)&&!(a===hero&&jtPreviewId);")
rep("const spread=a===hero&&arm?sg*.15:0;", "const spread=a===hero&&arm?sg*(jtPreviewId?.065:.15):0;")
rep("let v=add(rz(rotate(sub(jtFlex(human(q),motion),p),angle*(leg?1-crouch:1))),p);", "let v=add(rz(rotate(sub(jtFlex(human(q),motion),p),angle*(leg?1-crouch:1))),p);if(a===hero&&jtPreviewId&&arm)v[0]-=sg*.046;")
rep("if(!dead){if(!(a.emoteT>0.05)&&(a===hero||!brActive", "if(!dead){if(!(a===hero&&jtPreviewId)&&!(a.emoteT>0.05)&&(a===hero||!brActive")
rep("cam=[0,1.52,w/h<1?5.1:3.25];dir=norm(sub([0,1.03,0],cam))", "cam=[0,1.52,w/h<1?5.1:3.25];dir=norm(sub([0,1.03,0],cam));if(jtPreviewId){cam=w/h<1?[0,1.35,4.8]:[0,1.43,2.95];dir=norm(sub(w/h<1?[0,.55,0]:[.82,1.03,0],cam));}")
rep("hero.angle=heroAngle+Math.sin(elapsed*.65)*.04;hero.y=.008*(1+Math.sin(elapsed*1.8));","hero.angle=jtPreviewId?jtPreviewAngle:heroAngle+Math.sin(elapsed*.65)*.04;hero.y=jtPreviewId?0:.008*(1+Math.sin(elapsed*1.8));")
# add separate stage layer
rep('<div id="lobbyModal" hidden><section id="lobbyPanel">','<div id="lobbyModal" hidden><div id="jtPreviewStage" hidden aria-label="Arraste para girar o personagem"><div><b>PROVADOR 3D</b><small>ARRASTE PARA GIRAR · 360°</small></div></div><section id="lobbyPanel">')
# more modern store styling
css='''<style id="jtCollectionStyles">
#lobbyModal.jtCollectionMode{background:#050b15d9;padding:12px}#lobbyModal.jtCollectionMode #lobbyPanel{width:min(1120px,96vw);max-height:96%;border-top:3px solid #6ce1dc;border-radius:12px;background:linear-gradient(135deg,#142638,#101825 72%);padding:16px}
.jtStoreHero{display:flex;align-items:center;justify-content:space-between;gap:14px;padding:14px 18px;margin-bottom:12px;background:radial-gradient(ellipse at 85% 30%,#2f6470,#17283b 60%);border:1px solid #467681;border-radius:9px}
.jtStoreHero b{font-size:clamp(20px,3vw,35px);font-style:italic;display:block;color:#f2ffff}.jtStoreHero small{color:#82f0e6;font-weight:bold;letter-spacing:1.6px}.jtStoreHero span{color:#cfdbeb;font-size:12px;display:block;margin-top:6px}.jtStoreWallet{min-width:100px;text-align:right;font-weight:800;color:#c6f9ff;font-size:15px}
.jtStoreTabs{display:flex;gap:7px;flex-wrap:wrap;margin:10px 0 13px}.jtStoreTabs button{padding:8px 11px;border:1px solid #526781;background:#15253a;color:#cbdde9;font-size:12px}.jtStoreTabs button.jtActive{background:#83e3d6;color:#0c2430;border-color:#a0f3e6}
.jtStoreGrid{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px}.jtStoreCard{overflow:hidden;display:flex;flex-direction:column;gap:7px;background:#101d2c;border:1px solid #384e67;border-radius:9px;padding:8px}.jtStoreCard .skinPrev{height:clamp(140px,34vh,255px);border-radius:6px;background:radial-gradient(ellipse at 50% 70%,var(--jtTint,#27475b),#101725 75%);position:relative}.jtStoreCard .skinPrev img{height:100%;object-fit:contain}.jtBadgeNew{position:absolute;left:6px;top:5px;padding:4px 6px;font-size:9px;background:#82f0d4;color:#0b2728;font-weight:bold;border-radius:4px}.jtStoreCard strong{font-size:14px;color:#eff7ff}.jtStoreCard small{font-size:10px;color:#aabdd1}.jtStoreCard button{font-size:11px;padding:9px 6px}.jtStoreCard .jtPrice{display:flex;justify-content:space-between;align-items:center;font-size:12px;color:#ffda70;padding:4px 0}.jtStoreCard .jtPrice span{color:#7be5cb;font-size:10px}
#panelBody>.jtSupportShop{margin-top:14px;display:flex;align-items:center;gap:10px;flex-wrap:wrap;padding:10px;border-radius:8px}#panelBody>.jtSupportShop p{margin:0;flex:1}#panelBody>.jtSupportShop button{font-size:11px;padding:8px 10px}#menu.jtPreviewMode{background:transparent!important}#menu.jtPreviewMode>:not(#lobbyModal):not(#lobbyToast){visibility:hidden}
#lobbyModal.jtPreviewMode{background:linear-gradient(90deg,transparent 55%,#091524aa 100%);display:block;padding:0}
#lobbyModal.jtPreviewMode #lobbyPanel{position:absolute;right:2%;top:5%;width:min(36vw,420px);max-height:90%;border-radius:12px;border-top:3px solid #7df4df;background:linear-gradient(140deg,#1b3249f5,#101a29fa);padding:16px}
#jtPreviewStage{position:absolute;inset:0 39% 0 0;touch-action:none!important;cursor:grab;z-index:0;border:0;overflow:hidden}#jtPreviewStage[hidden]{display:none}#jtPreviewStage:active{cursor:grabbing}#jtPreviewStage>div{position:absolute;left:5%;bottom:5%;padding:11px 16px;border-radius:8px;background:#101a2ae0;border:1px solid #77e5cc;color:white;pointer-events:none}#jtPreviewStage b{display:block;font-size:16px;letter-spacing:1px}#jtPreviewStage small{font-size:10px;color:#9cf4e4}
.jtPreviewInfo{display:grid;gap:8px}.jtPreviewInfo .jtMeta{font-size:11px;letter-spacing:1.6px;color:#8bf0dd;font-weight:800}.jtPreviewInfo h3{margin:0!important;color:#fff!important;font-size:24px!important;line-height:1}.jtPreviewInfo p{margin:2px 0!important}.jtPreviewControls{display:flex;gap:6px;align-items:center}.jtPreviewControls button{padding:8px;min-width:40px}.jtPreviewControls input{min-width:0;width:100%;accent-color:#83f1d8}.jtPreviewInfo .jtBuyActions{display:grid;gap:6px}.jtPreviewInfo .jtBuyActions button{padding:12px;font-size:13px}.jtPreviewInfo .jtPreviewAngle{font-size:11px;color:#bcd6e0}
@media(max-height:475px) and (orientation:landscape){#lobbyModal.jtCollectionMode{padding:5px}#lobbyModal.jtCollectionMode #lobbyPanel{padding:10px}.jtStoreHero{padding:8px 12px;margin-bottom:5px}.jtStoreHero b{font-size:19px}.jtStoreHero span{display:none}.jtStoreTabs{margin:6px 0;gap:4px}.jtStoreTabs button{padding:5px 7px;font-size:10px}.jtStoreGrid{grid-template-columns:repeat(auto-fit,minmax(120px,1fr));gap:7px}.jtStoreCard{padding:6px;gap:4px}.jtStoreCard .skinPrev{height:100px}.jtStoreCard strong{font-size:11px}.jtStoreCard button{padding:6px}.jtStoreCard .jtPrice{font-size:10px}.jtStoreCard small{font-size:9px}#lobbyModal.jtPreviewMode #lobbyPanel{top:3%;max-height:94%;padding:9px}.jtPreviewInfo{gap:5px}.jtPreviewInfo h3{font-size:19px!important}.jtPreviewInfo .jtBuyActions button{padding:8px}.jtPreviewInfo p{font-size:11px!important}#jtPreviewStage>div{bottom:3%;left:3%;padding:6px 9px}#jtPreviewStage b{font-size:12px}}
@media(orientation:portrait){#lobbyModal.jtPreviewMode #lobbyPanel{top:auto;bottom:1%;right:2%;width:96%;max-height:45%;padding:10px}#jtPreviewStage{inset:0 0 45% 0}.jtStoreGrid{grid-template-columns:repeat(2,minmax(0,1fr))}.jtStoreHero{padding:10px}.jtPreviewInfo{gap:5px}}
</style>'''
rep('</head>',css+'</head>')
logic='''const jtShopGroups=[['novidades','NOVIDADES'],['expedicao','EXPEDIÇÃO'],['pulso','PULSO URBANO'],['originais','ORIGINAIS'],['todos','CATÁLOGO']];
const jtGroupName=id=>id==='expedicao'?'EXPEDIÇÃO':id==='pulso'?'PULSO URBANO':id==='originais'?'ORIGINAIS':'CATÁLOGO';
function jtShopLabel(sk){return sk.group?jtGroupName(sk.group):jtReferenceCollection.some(s=>s.id===sk.id)?'ORIGINAIS':'CATÁLOGO CLÁSSICO'}
function jtShopPrice(sk){return sk.cost.toLocaleString('pt-BR')+(sk.currency==='diamonds'?' DIMAS':' OURO')}
function jtShopAction(sk){return profile.skin===sk.id?'<button disabled>EQUIPADO</button>':profile.owned.includes(sk.id)?btn('EQUIPAR','equip:'+sk.id,'goldBtn'):sk.origin==='vault'?'<button disabled>EXCLUSIVO DO COFRE</button>':btn('COMPRAR · '+jtShopPrice(sk),'buy:'+sk.id,'goldBtn')}
function jtShopClearPreview(){jtPreviewId=null;jtPreviewDrag=null;$('jtPreviewStage').hidden=true;$('menu').classList.remove('jtPreviewMode');$('lobbyModal').classList.remove('jtPreviewMode','jtCollectionMode')}
function jtShopMode(){const preview=page==='skinPreview'&&!!jtPreviewId;$('menu').classList.toggle('jtPreviewMode',preview);$('lobbyModal').classList.toggle('jtPreviewMode',preview);$('lobbyModal').classList.toggle('jtCollectionMode',page==='shop'||page==='vault');$('jtPreviewStage').hidden=!preview}
function jtShopMarkup(k){
 const all=skins.filter(sk=>k==='vault'?profile.owned.includes(sk.id):sk.origin!=='vault'),g=k==='vault'?'todos':jtShopGroup;
 const list=all.filter(sk=>g==='todos'||g==='novidades'&&!!sk.group||g==='originais'&&jtReferenceCollection.some(s=>s.id===sk.id)||g===sk.group);
 const title=k==='vault'?'MEU COFRE':g==='novidades'?'COLEÇÕES DE JANEIRO':jtGroupName(g);
 const subtitle=k==='vault'?'Seus trajes adquiridos. Experimente antes de equipar.':g==='novidades'?'4 trajes originais • duas novas coleções':g==='expedicao'?'Do litoral ao deserto • uniformes de aventura':g==='pulso'?'Identidade urbana • detalhes em neon':'Escolha, experimente e equipe seu visual.';
 const tabs=k==='vault'?'': '<div class="jtStoreTabs">'+jtShopGroups.map(([id,n])=>btn(n,'shopGroup:'+id,g===id?'jtActive':'')).join('')+'</div>';
 return '<div class="jtStoreHero"><div><small>JAVALI TECH · '+(k==='vault'?'INVENTÁRIO':'LOJA')+'</small><b>'+title+'</b><span>'+subtitle+'</span></div><div class="jtStoreWallet">◆ '+profile.diamonds.toLocaleString('pt-BR')+'<br><small>● '+profile.gold.toLocaleString('pt-BR')+'</small></div></div>'+tabs+'<div class="jtStoreGrid">'+list.map(sk=>{const owned=profile.owned.includes(sk.id),status=profile.skin===sk.id?'EQUIPADO':owned?'NO COFRE':'';const image=sk.img?'<img src="'+sk.img+'" alt="">':'<span>♟</span>';return '<article class="jtStoreCard" style="--jtTint:'+(sk.accent||'#34516a')+'44"><div class="skinPrev">'+image+(sk.group?'<span class="jtBadgeNew">NOVO</span>':'')+'</div><small>'+jtShopLabel(sk)+'</small><strong>'+sk.name+'</strong><div class="jtPrice">'+(owned?'ADQUIRIDO':jtShopPrice(sk))+'<span>'+status+'</span></div>'+btn('VER EM 3D · 360°','previewSkin:'+sk.id)+ (owned?jtShopAction(sk):'')+'</article>'}).join('')+'</div>'+(list.length?'':'<p>Nenhum traje nessa coleção.</p>');
}
function jtPreviewMarkup(){const sk=skins.find(s=>s.id===jtPreviewId);if(!sk)return '<p>Traje indisponível.</p>';return '<div class="jtPreviewInfo"><div class="jtMeta">'+jtShopLabel(sk)+' · PROVADOR</div><h3>'+sk.name+'</h3><p>'+ (sk.description||'Visual cosmético para o seu personagem.')+'</p><p>Prévia sem equipar ou gastar Dimas. Gire o modelo real para conferir todos os lados.</p><div class="jtPreviewControls">'+btn('↶','previewTurn:-90')+'<input id="jtPreviewRange" aria-label="Rotação do personagem" type="range" min="0" max="360" step="1" value="'+Math.round(jtPreviewAngle*180/Math.PI+360)%360+'">'+btn('↷','previewTurn:90')+'</div><div id="jtPreviewAngleText" class="jtPreviewAngle">Ângulo '+Math.round(jtPreviewAngle*180/Math.PI+360)%360+'°</div><div class="jtBuyActions">'+jtShopAction(sk)+btn(jtPreviewFrom==='vault'?'VOLTAR AO COFRE':'VOLTAR À LOJA','previewBack')+'</div></div>'}
function jtPreviewSetAngle(a){jtPreviewAngle=((a%(Math.PI*2))+Math.PI*2)%(Math.PI*2);const deg=Math.round(jtPreviewAngle*180/Math.PI)%360;if($('jtPreviewRange'))$('jtPreviewRange').value=deg;if($('jtPreviewAngleText'))$('jtPreviewAngleText').textContent='Ângulo '+deg+'°'}
function jtOpenPreview(id){if(!availableSkinIds.has(id)||!['shop','vault'].includes(page))return;const sk=skins.find(s=>s.id===id);if(page==='vault'&&!profile.owned.includes(id)||page==='shop'&&sk.origin==='vault')return;jtPreviewFrom=page;jtPreviewId=id;jtPreviewAngle=0;page='skinPreview';characterTexture(id);paintPage()}
function jtPreviewBack(){const k=jtPreviewFrom;jtShopClearPreview();page=k;paintPage()}
$('jtPreviewStage').addEventListener('pointerdown',e=>{if(!jtPreviewId)return;jtPreviewDrag={id:e.pointerId,x:e.clientX};e.currentTarget.setPointerCapture(e.pointerId);e.preventDefault()});
$('jtPreviewStage').addEventListener('pointermove',e=>{if(!jtPreviewDrag||e.pointerId!==jtPreviewDrag.id)return;jtPreviewSetAngle(jtPreviewAngle+(e.clientX-jtPreviewDrag.x)*.013);jtPreviewDrag.x=e.clientX});
for(const event of ['pointerup','pointercancel','lostpointercapture'])$('jtPreviewStage').addEventListener(event,()=>{jtPreviewDrag=null});
'''
rep('function closePage(){',logic+'function closePage(){jtShopClearPreview();')
rep("function openPage(k){if(!onlineIdentity)return;if(hasGame&&k!=='settings')return;page=k;", "function openPage(k){if(!onlineIdentity)return;if(hasGame&&k!=='settings')return;jtShopClearPreview();if(k==='shop')jtShopGroup='novidades';page=k;")
rep("function paintPage(){if(page==='mail')", "function paintPage(){jtShopMode();if(page==='mail')")
start=s.index("case 'shop':case 'vault':title=page==='shop'?'LOJA':'COFRE';")
end=s.index("\ncase 'rank':",start)
s=s[:start]+"case 'shop':case 'vault':title=page==='shop'?'LOJA · COLEÇÕES':'COFRE';h=jtShopMarkup(page);break;\ncase 'skinPreview':title='VISUAL 360°';h=jtPreviewMarkup();break;"+s[end:]
rep("$('panelBody').innerHTML=h;valeMenuV36();", "$('panelBody').innerHTML=h;if(page==='skinPreview'&&$('jtPreviewRange'))$('jtPreviewRange').oninput=e=>jtPreviewSetAngle(+e.target.value*Math.PI/180);valeMenuV36();")
rep("let [a,v]=b.dataset.act.split(':');if(a==='hudEdit')", "let [a,v]=b.dataset.act.split(':');if(a==='shopGroup'){if(page==='shop'&&jtShopGroups.some(([id])=>id===v)){jtShopGroup=v;paintPage()}return}if(a==='previewSkin'){jtOpenPreview(v);return}if(a==='previewTurn'){if(jtPreviewId)jtPreviewSetAngle(jtPreviewAngle+Number(v)*Math.PI/180);return}if(a==='previewBack'){jtPreviewBack();return}if(a==='hudEdit')")
# lobby feature banner directs to shop
rep('<button data-page="vault"><small>COLEÇÃO 2026</small><b>SKINS CLÁSSICAS</b><span>VER COFRE ▸</span></button>','<button data-page="shop"><small>COLEÇÕES · NOVO</small><b>EXPEDIÇÃO + PULSO</b><span>EXPERIMENTAR 3D ▸</span></button>')
rep("cv.style.background=lobbyScene?", "cv.style.background=lobbyScene&&jtPreviewId?'radial-gradient(ellipse at 37% 55%,#315066 0%,#172a3c 42%,#0b1322 85%)':lobbyScene?")
rep("for(let b of (state==='menu'&&!hasGame?lobbyStage:staticBoxes)){", "for(let b of (lobbyScene&&jtPreviewId?[]:state==='menu'&&!hasGame?lobbyStage:staticBoxes)){")
rep('V36 · PERSONAGEM 3D + DUELO 2V2','V36 · COLEÇÕES 360° + PERSONAGEM 3D')
p.write_text(s)
# allow new ids on existing mailbox path only, no schema change
m=d/'mailbox.cjs';x=m.read_text();needle="'ravena','robin']);";assert x.count(needle)==1
m.write_text(x.replace(needle,"'ravena','robin',"+','.join(repr(v['id']) for v in new)+"]);"))

# Move the existing optional supporter card below the free-currency catalogue, without changing payment.
o=d/'online.js';x=o.read_text();a="b.className='tile';b.innerHTML='<b>LOJA DE APOIO</b>";assert x.count(a)==1;x=x.replace(a,"b.className='tile jtSupportShop';b.innerHTML='<b>LOJA DE APOIO</b>");a="$('panelBody').prepend(b);$('jtShop').onclick=shopPanel";assert x.count(a)==1;o.write_text(x.replace(a,"$('panelBody').append(b);$('jtShop').onclick=shopPanel"))
