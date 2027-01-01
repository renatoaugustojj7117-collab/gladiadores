'use strict';
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const file=process.argv[2]||'v35-online/index.html';let h=fs.readFileSync(file,'utf8');
function one(a,b){assert.equal(h.split(a).length,2,'Unexpected anchor '+a.slice(0,160));h=h.replace(a,b);}
assert(!h.includes('jtSquadActive'),'Already patched');
const squadCode=`
let jtSquadActive=false,jtSquadBlue=[],jtSquadRed=[],jtSquadKills=0,jtSquadTerrain=null;
function jtSquadArena(){
 staticBoxes=[];solid=[];
 const ground=[.35,.40,.43],steel=[.19,.24,.30],cream=[.82,.76,.61],blue=[.16,.42,.66],red=[.69,.25,.16],yellow=[.98,.72,.14],track=[.26,.20,.17],dark=[.11,.14,.17];
 deco(0,-.15,0,36,.3,48,ground);
 for(const s of [-1,1])block(s*17.5,0,.5,48,4,steel);
 for(const s of [-1,1])block(0,s*23.5,35,.5,4,cream);
 for(const x of [-8.9,8.9]){
  for(const dx of [-.84,.84])deco(x+dx,.018,0,.12,.036,45,steel);
  for(let z=-21;z<=21;z+=2)deco(x,.008,z,2.5,.016,.20,track);
 }
 for(const s of [-1,1]){
  for(const x of [-9,9]){const z=s*7.5,c=s<0?blue:red;block(x,z,3.2,7.8,2.65,c);deco(x,2.72,z,3.35,.14,8.0,dark);for(const j of [-2.7,-.9,.9,2.7]){deco(x,1.83,z+j,3.25,.45,1.03,steel);deco(x,.49,z+j,3.25,.12,1.2,yellow);}}
  block(s*3.6,s*8.3,2.0,2.0,1.00,cream);block(-s*13.3,s*1.7,1.8,2.5,1.25,steel);
  block(s*5.9,s*1.9,1.3,2.8,1.4,yellow);
  deco(0,.018,s*19.5,24,.036,.24,s===-1?blue:red,0,1);
  for(const x of [-12,-4,4,12])deco(x,.020,s*18,2.8,.040,1.5,s===-1?blue:red,0,.3);
  for(const x of [-15,15])deco(x,.022,0,.13,.044,38,yellow,0,.15);
 }
 block(0,0,3.5,2.4,.85,cream);deco(0,.9,0,3.6,.1,2.5,yellow);
 // Overhead station canopy, visual only, above player collision height.
 for(const x of [-16,16])deco(x,3.8,0,.35,7.6,.35,steel);
 deco(0,6.4,0,33,.23,1.15,steel);for(const x of [-11,-5,5,11])deco(x,6.22,0,1.5,.10,.9,cream,0,.7);
 jtSquadTerrain=solid.slice();
}
function jtSquadStop(){jtSquadActive=false;jtSquadBlue=[];jtSquadRed=[];jtSquadTerrain=null;$('jtTeamHUD').hidden=true;}
function jtSquadStart(){jtSquadActive=true;jtSquadKills=0;jtSquadArena();}
function jtSquadReset(){
 player.squadAlly=true;player.squadName='VOCÊ';jtSquadBlue=[player];jtSquadRed=[];
 const skinList=['classic','vampiro','clown_color','ninja_1','jacket_fire','gray_red_boy','ciborgue'];
 const mk=(x,z,i,ally)=>Object.assign(actor(x,z,ally?0:Math.PI),{squadAlly:ally,squadName:(ally?'AZUL ':'VERMELHO ')+(i+1),skinId:skinList[(i+(ally?0:3))%skinList.length],arm:[0,4,5,6][i%4],shotCD:.7+Math.random()*.7,pathCD:0,path:[],target:null,side:i%2?1:-1});
 [-9,-3,9].forEach((x,i)=>jtSquadBlue.push(mk(x,-18,i,true)));
 [0,9,3,-9].forEach((x,i)=>jtSquadRed.push(mk(x,18,i,false)));
 bot=jtSquadRed[0];notice='ESTAÇÃO JAVALI · 4V4';
}
const jtSquadAlive=team=>team.filter(a=>a.hp>0);
function jtSquadRay(o,d,shooter=player){let best={t:Infinity,head:false,actor:null};for(const a of [...jtSquadBlue,...jtSquadRed]){if(a===shooter||a.hp<=0)continue;const hit=targetRay(o,d,a);if(hit.t<best.t)best={...hit,actor:a}}return best;}
function jtSquadAim(){if(state!=='play'||player.hp<=0)return null;camera();let best=null;for(const a of jtSquadAlive(jtSquadRed)){const v=sub([a.x,a.y+1.28-crouchDrop(a),a.z],cam),dist=Math.hypot(...v);if(dist<.1||dist>Math.min(42,weapons[weapon].range))continue;const d=norm(v),angle=Math.acos(clamp(dot(dir,d),-1,1));if(angle>(aiming?.105:.145)||best&&angle>=best.angle||obstacleRay(cam,d)<dist-.28)continue;const hit=jtSquadRay(cam,d);if(hit.actor!==a)continue;const muzzle=gunPose(player,false).muzzle;if(!clearLine(muzzle,[a.x,a.y+1.28,a.z]))continue;best={d,angle};}return best;}
function jtSquadResult(){const a=jtSquadAlive(jtSquadBlue),b=jtSquadAlive(jtSquadRed);if(a.length&&b.length)return false;if(!a.length&&!b.length){state='round';roundDelay=3;notice='EMPATE · NOVO ROUND';fireHeld=false;return true}finishRound(a.length?0:1);return true;}
function jtSquadSafe(dt,preparing){if(preparing||state!=='play')return;safeElapsed+=dt;const b=safeBounds(),d=safeDamage()*dt;for(const a of [...jtSquadBlue,...jtSquadRed])if(a.hp>0&&outsideSafe(a,b)){a.hp=Math.max(0,a.hp-d);if(a===player)hurtT=Math.max(hurtT,.13)}jtSquadResult();}
function jtSquadTime(){if(time>0||state!=='play')return;const a=jtSquadAlive(jtSquadBlue),b=jtSquadAlive(jtSquadRed),hp=q=>q.reduce((n,p)=>n+p.hp,0);if(a.length!==b.length)finishRound(a.length>b.length?0:1);else if(Math.abs(hp(a)-hp(b))>.01)finishRound(hp(a)>hp(b)?0:1);else{state='round';roundDelay=3;notice='EMPATE · NOVO ROUND';fireHeld=false;}}
function jtSquadPath(a,target){
 const step=2,nx=17,nz=23,idx=(x,z)=>z*nx+x,pt=i=>[i%nx*step-16,Math.floor(i/nx)*step-22],cell=(x,z)=>idx(clamp(Math.round((x+16)/step),0,nx-1),clamp(Math.round((z+22)/step),0,nz-1)),obs=obstacles();
 const free=i=>{const [x,z]=pt(i);return !obs.some(b=>b.y<1.65&&overlap(x,z,b,.45))};
 const from=cell(a.x,a.z),dest=cell(target.x,target.z),queue=[from],parent=new Int16Array(nx*nz).fill(-2);parent[from]=-1;let best=from,bd=Infinity;
 for(let k=0;k<queue.length;k++){const i=queue[k],[x,z]=pt(i),d=(x-target.x)**2+(z-target.z)**2;if(d<bd){best=i;bd=d}if(i===dest)break;
  const cx=i%nx,cz=Math.floor(i/nx);for(const [dx,dz] of [[1,0],[-1,0],[0,1],[0,-1]]){const xx=cx+dx,zz=cz+dz;if(xx<0||xx>=nx||zz<0||zz>=nz)continue;const j=idx(xx,zz);if(parent[j]!==-2||!free(j))continue;parent[j]=i;queue.push(j);}
 }
 let path=[];for(let cur=best;cur!==from&&cur>=0;cur=parent[cur])path.push(pt(cur));path.reverse();return path;
}
function jtSquadAI(dt){
 if(prepActive()||state!=='play')return;
 const stats=botStats(),spd=clamp(stats.speed*.72,3.1,5.4);
 for(const a of [...jtSquadBlue.slice(1),...jtSquadRed]){
  if(a.hp<=0)continue;const others=jtSquadAlive(a.squadAlly?jtSquadRed:jtSquadBlue);if(!others.length)break;
  const dist=(p)=>Math.hypot(p.x-a.x,p.z-a.z);
  let target=others.slice().sort((p,q)=>dist(p)-dist(q))[0];a.target=target;a.angle=Math.atan2(target.x-a.x,target.z-a.z);
  let point=[target.x,target.y+1.25,target.z],origin=gunPose(a,true,point).muzzle,visible=clearLine(origin,point),d=dist(target),b=safeBounds(),needs=Math.abs(a.x)>b.x-.7||Math.abs(a.z)>b.z-.7;
  let tx=target.x,tz=target.z;
  if(needs){tx=clamp(a.x,-b.x+1.2,b.x-1.2);tz=clamp(a.z,-b.z+1.2,b.z-1.2);}
  a.pathCD-=dt;
  if(!visible||needs){
   if(a.pathCD<=0){a.path=jtSquadPath(a,{x:tx,z:tz});a.pathCD=.60+Math.random()*.24;}
   while(a.path.length&&Math.hypot(a.path[0][0]-a.x,a.path[0][1]-a.z)<.75)a.path.shift();
   if(a.path.length)[tx,tz]=a.path[0];
  }else{
   const aa=a.angle,forward=d>11?1:d<5?-.75:.08;
   tx=a.x+Math.sin(aa)*forward*7+Math.cos(aa)*a.side*2.2;tz=a.z+Math.cos(aa)*forward*7-Math.sin(aa)*a.side*2.2;
  }
  let vx=tx-a.x,vz=tz-a.z;
  for(const p of [...jtSquadBlue,...jtSquadRed])if(p!==a&&p.hp>0){const dx=a.x-p.x,dz=a.z-p.z,sep=Math.hypot(dx,dz);if(sep<1.45&&sep>.001){vx+=dx/sep*(1.45-sep)*2.5;vz+=dz/sep*(1.45-sep)*2.5;}}
  const n=Math.max(1,Math.hypot(vx,vz));const ox=a.x,oz=a.z;move(a,vx/n*spd*dt,vz/n*spd*dt,dt);
  if(Math.hypot(a.x-ox,a.z-oz)<.003)a.pathCD=Math.min(a.pathCD,.10);
  a.angle=Math.atan2(target.x-a.x,target.z-a.z);a.shotCD-=dt;
  origin=gunPose(a,true,point).muzzle;visible=clearLine(origin,point);d=dist(target);
  if(a.shotCD<=0&&visible&&d<30){
   a.shotCD=.62+Math.random()*.48;
   const w=weapons[a.arm],chance=clamp(stats.accuracy*.70,.36,.73)*(d>15?.75:1),ideal=norm(sub(point,origin)),hit=Math.random()<chance;
   const ray=hit?ideal:norm(sub(add(point,[(Math.random()-.5)*3,.45+Math.random()*.8,(Math.random()-.5)*3]),origin)),r=jtSquadRay(origin,ray,a),wall=obstacleRay(origin,ray),length=Math.min(w.range,wall,r.t,d+3);
   a.flashUntil=elapsed+.055;a.shotMuzzle=origin.slice();a.shotDirection=ray.slice();traces.push({a:origin,b:add(origin,mul(ray,length)),t:.09,c:a.squadAlly?[.3,.8,1]:[1,.36,.15]});
   if(hit&&r.actor&&r.actor.squadAlly!==a.squadAlly&&r.t<wall&&r.t<w.range){const victim=r.actor;victim.hp=Math.max(0,victim.hp-(r.head?23:14));if(victim===player){hurtT=.28;if(victim.hp<=0){fireHeld=false;runTouch=false;aiming=false;jtEmoteClose();notice='ELIMINADO · ACOMPANHANDO EQUIPE';}}}
  }
 }
 jtSquadResult();
}
function jtSquadRender(){for(const a of [...jtSquadBlue.slice(1),...jtSquadRed]){if(a.hp<=0)continue;character(a,true);const c=a.squadAlly?[.12,.84,1]:[1,.26,.2];box(a.x,a.y+2.24,a.z,.24,.10,.24,c,a.angle,1);}}
function jtSquadCamera(){const a=jtSquadAlive(jtSquadBlue).find(x=>x!==player);if(!a)return false;const f=[Math.sin(a.angle),0,Math.cos(a.angle)],center=[a.x,a.y+1.5,a.z],off=add(mul(f,-4.4),[0,2,0]),d=Math.hypot(...off),hit=obstacleRay(center,norm(off));cam=add(center,mul(off,Math.min(1,Math.max(.12,(hit-.15)/d))));dir=norm(sub(add(center,mul(f,2)),cam));return true;}
function jtSquadHud(){const e=$('jtTeamHUD');e.hidden=!jtSquadActive;if(!jtSquadActive)return;const a=jtSquadAlive(jtSquadBlue).length,b=jtSquadAlive(jtSquadRed).length;$('jtBlueCount').textContent=a+'/4';$('jtRedCount').textContent=b+'/4';$('aliveCount').textContent=a+b;$('killCount').textContent=jtSquadKills;for(const [id,team] of [['jtBlueDots',jtSquadBlue],['jtRedDots',jtSquadRed]]){const dots=$(id).children;team.forEach((p,i)=>dots[i].classList.toggle('out',p.hp<=0));}if(player.hp<=0&&state==='play')$('notice').textContent='ELIMINADO · ACOMPANHANDO EQUIPE';}
function jtSquadMap(X,Z){for(const a of [...jtSquadBlue.slice(1),...jtSquadRed]){if(a.hp<=0)continue;mx.fillStyle=a.squadAlly?'#68e8ff':'#ff7053';mx.beginPath();mx.arc(X(a.x),Z(a.z),3,0,Math.PI*2);mx.fill()}}
`;
one('function actor(x,z,angle){',squadCode+'\nfunction actor(x,z,angle){');
one("function resetRound(){jtEmoteClose();jtValeMarks=[];","function resetRound(){jtEmoteClose();jtValeMarks=[];");
one("player.emoteT=0;bot.emoteT=0;paintEmote();","player.emoteT=0;bot.emoteT=0;if(jtSquadActive)jtSquadReset();paintEmote();");
one("function brRestore(){valeSwitchV36(false);","function brRestore(){jtSquadStop();valeSwitchV36(false);");
one("valeSwitchV36(valeSelectedV36&&mode.type==='classic');resetRound();","valeSwitchV36(valeSelectedV36&&mode.type==='classic');if(mode.type==='cs')jtSquadStart();resetRound();");
one("function showMenu(msg=''){jtEmoteClose();if(!hasGame)valeSwitchV36(false);","function showMenu(msg=''){jtEmoteClose();if(!hasGame){if(jtSquadActive)brRestore();else valeSwitchV36(false);}");
one("function stepSafe(dt,protectedRound){if(brActive)","function stepSafe(dt,protectedRound){if(jtSquadActive){jtSquadSafe(dt,protectedRound);return;}if(brActive)");
one("function aimTarget(){if(brActive)","function aimTarget(){if(jtSquadActive)return jtSquadAim();if(brActive)");
one("function updateCrosshair(){if(brActive)","function updateCrosshair(){if(jtSquadActive){let red=false;if(state==='play'&&!prepActive()&&player.hp>0){camera();const hit=jtSquadRay(cam,dir);red=!!hit.actor&&!hit.actor.squadAlly&&hit.t<obstacleRay(cam,dir)&&hit.t<weapons[weapon].range;}$('cross').classList.toggle('enemy',red);return;}if(brActive)");
one("const hit=brActive?brRay(muzzle,d):{...targetRay(muzzle,d,bot),actor:bot}","const hit=jtSquadActive?jtSquadRay(muzzle,d):brActive?brRay(muzzle,d):{...targetRay(muzzle,d,bot),actor:bot}");
one("hit.actor&&hit.actor.hp>0){let damage=","hit.actor&&hit.actor.hp>0&&(!jtSquadActive||!hit.actor.squadAlly)){let damage=");
one("if(brActive)brEliminate(hit.actor,player,hit.head);else finishRound(0,hit.head)","if(jtSquadActive){jtSquadKills++;$('feed').textContent='Você eliminou '+hit.actor.squadName;jtSquadResult();}else if(brActive)brEliminate(hit.actor,player,hit.head);else finishRound(0,hit.head)");
one("function shoot(){if(state!=='play'||","function shoot(){if(state!=='play'||player.hp<=0||");
one("function heal(){if(state!=='play'||medCount<=0","function heal(){if(state!=='play'||player.hp<=0||medCount<=0");
one("if(state!=='play'||prepActive()||(owner!=='bot'&&player.emoteT>0))","if(state!=='play'||prepActive()||(owner!=='bot'&&(player.emoteT>0||player.hp<=0)))");
one("function botAI(dt){if(brActive)","function botAI(dt){if(jtSquadActive){jtSquadAI(dt);return;}if(brActive)");
one("let x=((keys.KeyA||keys.ArrowLeft)?1:0)","if(jtSquadActive&&player.hp<=0&&!preparing){fireHeld=false;runTouch=false;jtEmoteClose();jtSquadAI(dt);jtSquadTime();updateHUD();return;}let x=((keys.KeyA||keys.ArrowLeft)?1:0)");
one("if(time<=0&&state==='play'&&!brActive){","if(jtSquadActive)jtSquadTime();else if(time<=0&&state==='play'&&!brActive){");
one("function camera(){if(brActive&&brFlight)","function camera(){if(jtSquadActive&&player.hp<=0&&jtSquadCamera())return;if(brActive&&brFlight)");
one("if(a===player||a===bot||(brActive&&isBot))","if(a===player||a===bot||((brActive||jtSquadActive)&&isBot))");
one("const target=brActive?a.target:player;","const target=(brActive||jtSquadActive)?a.target:player;");
one("const hit=brActive?brRay(cam,dir):targetRay(cam,dir,bot)","const hit=jtSquadActive?jtSquadRay(cam,dir):brActive?brRay(cam,dir):targetRay(cam,dir,bot)");
one("gl.uniform1f(m.enemy,isBot?1:0)","gl.uniform1f(m.enemy,isBot&&!a.squadAlly?1:0)");
one("box(a.x-.43*(1-a.hp/200)*cs,a.y+2.085-crouchDrop(a),a.z+.43*(1-a.hp/200)*sn,.86*a.hp/200,.035,.085,[.95,.24,.24],r)","box(a.x-.43*(1-a.hp/200)*cs,a.y+2.085-crouchDrop(a),a.z+.43*(1-a.hp/200)*sn,.86*a.hp/200,.035,.085,a.squadAlly?[.15,.75,1]:[.95,.24,.24],r)");
one("else if(valeActiveV36)gl.clearColor(.24,.76,.90,1);","else if(jtSquadActive)gl.clearColor(.38,.63,.83,1);else if(valeActiveV36)gl.clearColor(.24,.76,.90,1);");
one("else{character(bot,true);drawIntroEmote(player);drawIntroEmote(bot)}drawSafe()","else if(jtSquadActive){jtSquadRender();drawIntroEmote(player);}else{character(bot,true);drawIntroEmote(player);drawIntroEmote(bot)}drawSafe()");
one("mx.fillStyle='#ff7053';mx.beginPath();mx.arc(X(bot.x),Z(bot.z),3,0,Math.PI*2);mx.fill();","if(jtSquadActive)jtSquadMap(X,Z);else{mx.fillStyle='#ff7053';mx.beginPath();mx.arc(X(bot.x),Z(bot.z),3,0,Math.PI*2);mx.fill();}");
one("if(brActive)brHUD();}","if(brActive)brHUD();jtSquadHud();}");
one("headshotKill?'Você eliminou o BOT com HEADSHOT':winner===0?'Você eliminou o bot':'O bot venceu o round'","jtSquadActive?(winner===0?'EQUIPE AZUL VENCEU O ROUND':'EQUIPE VERMELHA VENCEU O ROUND'):headshotKill?'Você eliminou o BOT com HEADSHOT':winner===0?'Você eliminou o bot':'O bot venceu o round'");
one("cs:['CONTRA SQUAD','4 ROUNDS · ECONOMIA RÁPIDA','CONTRA SQUAD']","cs:['CONTRA SQUAD 4V4','ESTAÇÃO JAVALI · EQUIPES COM BOTS · 4 VITÓRIAS','CONTRA SQUAD · 4V4']");
one("<b>CONTRA SQUAD</b><span class=\"muted\">4 rounds · combate rápido</span>","<b>CONTRA SQUAD 4V4</b><span class=\"muted\">Estação Javali · 7 bots · eliminação em equipe · 4 vitórias</span>");
one("V36 · ARSENAL + EMOTES + ROTA DUPLA","V36 · 4V4 + ARSENAL + EMOTES");
one('<div id="gameModeTag"','<div id="jtTeamHUD" hidden><b>AZUL <span id="jtBlueCount">4/4</span></b><div id="jtBlueDots"><i></i><i></i><i></i><i></i></div><div id="jtRedDots"><i></i><i></i><i></i><i></i></div><b>VERMELHO <span id="jtRedCount">4/4</span></b></div><div id="gameModeTag"');
// New phase-of-purchase layout. Keep the same item IDs and economy, no Dimas spent.
const catalog=JSON.parse(h.match(/const weapons=(\[[^\n]*?\]);let goal=5;/)[1]);
const icons=JSON.parse(h.match(/const weaponSilhouettes=(\[[^\n]*?\]);let lastArt=-1;/)[1]);
const ids=['buySMG','buySG','jtBuy2','jtBuy3','jtBuy4','jtBuy5','jtBuy6','jtBuy7'],classes=['SMG','ESCOPETA','PISTOLA','PRECISÃO','SMG','FUZIL','FUZIL','ESCOPETA'];
const cards=catalog.map((w,i)=>`<button id="${ids[i]}" class="jtShopCard" data-weapon="${i}"><svg viewBox="0 0 64 32" aria-hidden="true"><path fill="currentColor" d="${icons[i]}"/></svg><b>${w.name}</b><small>${classes[i]} · ${w.mag} MUNIÇÕES</small><span data-shop-price>${w.cost||0}</span></button>`).join('');
const shop='<section id="roundShop" hidden><header class="jtShopHead"><div><strong>FASE DE COMPRA</strong><small>Escolha seu equipamento</small></div><div class="jtShopCredits">CRÉDITOS <b id="roundCash">500</b></div><button id="shopClose" aria-label="Fechar compra">✕</button></header><div class="jtShopTimer"><i id="jtShopTimerBar"></i></div><div class="jtShopTime"><b id="jtShopTime">15s</b><span id="jtShopFeedback">Escolha uma arma</span></div><div class="jtShopGrid">'+cards+'</div><div class="jtShopBottom"><button id="buyGel">+ GELO · 50</button><span>GELOS <b id="shopGelCount">0</b>/3</span><small>Créditos apenas do round</small></div></section>';
const oldShop=h.match(/<section id="roundShop" hidden>[\s\S]*?<\/section>/);assert(oldShop);one(oldShop[0],shop);
const oldPaint=h.match(/function paintRoundShop\(\)\{[^\n]*\}/);assert(oldPaint);
one(oldPaint[0],`function paintRoundShop(){const active=state==='play'&&prepActive();$('roundShieldStatus').hidden=!active;$('roundShop').hidden=!active||shopClosed;$('shieldSeconds').textContent=Math.ceil(shieldLeft);if(!active)return;const put=(e,v)=>{v=String(v);if(e.textContent!==v)e.textContent=v};put($('roundCash'),roundCash);put($('shopGelCount'),gelPurchased);put($('jtShopTime'),Math.ceil(shieldLeft)+'s');$('jtShopTimerBar').style.width=(100*shieldLeft/SHIELD_DURATION)+'%';put($('jtShopFeedback'),weapons[weapon].name+' EQUIPADA');$('buyGel').disabled=gelPurchased>=ROUND_GEL_LIMIT||roundCash<50;put($('buyGel'),gelPurchased>=ROUND_GEL_LIMIT?'LIMITE DE GELO':'+ GELO · 50');for(let i=0;i<weapons.length;i++){const b=document.querySelector('[data-weapon="'+i+'"]'),owned=!!roundOwned[i];b.disabled=!owned&&roundCash<weapons[i].cost;b.classList.toggle('jtOwned',owned);b.classList.toggle('jtSelected',weapon===i);put(b.querySelector('[data-shop-price]'),weapon===i?'EQUIPADA':owned?'EQUIPAR':roundCash<weapons[i].cost?weapons[i].cost+' · INSUF.':weapons[i].cost+' CR');}}`);
const oldBuy=h.match(/function jtBuyWeapon\(i\)\{[^\n]*\}/);assert(oldBuy);
one(oldBuy[0],`function jtBuyWeapon(i){if(state!=='play'||!prepActive()||!weapons[i])return;if(roundOwned[i]){switchWeapon(i);return;}if(roundCash<weapons[i].cost)return;roundCash-=weapons[i].cost;roundOwned[i]=true;weapon=i;reloadT=0;sound(520,.09,'sine',.035);updateHUD();}`);
one("$('buySMG').onclick=()=>buyRoundItem(0);$('buySG').onclick=()=>buyRoundItem(1);$('buyGel').onclick=()=>buyRoundItem(3);for(let i=3;i<weapons.length;i++)$('jtBuy'+i).onclick=()=>jtBuyWeapon(i);","document.querySelectorAll('#roundShop [data-weapon]').forEach(b=>b.onclick=()=>jtBuyWeapon(+b.dataset.weapon));$('buyGel').onclick=()=>buyRoundItem(3);");
one('id="roundShieldStatus" hidden>PROTEÇÃO •','id="roundShieldStatus" hidden>COMPRA ·');
one('</head>',`<style>
#jtTeamHUD[hidden]{display:none!important}#jtTeamHUD{position:absolute;left:50%;top:55px;transform:translateX(-50%);display:flex;align-items:center;gap:5px;color:#e8f2ff;background:#14243ae6;border-radius:6px;padding:4px 7px;font:700 10px Arial;z-index:12;white-space:nowrap;pointer-events:none}#jtTeamHUD b:first-child{color:#72ddff}#jtTeamHUD b:last-child{color:#ff8a7d}#jtBlueDots,#jtRedDots{display:flex;gap:2px}#jtBlueDots i,#jtRedDots i{display:block;width:7px;height:7px;background:#62d7f9;border-radius:2px}#jtRedDots i{background:#ff7566}#jtTeamHUD i.out{background:#414653;opacity:.6}
#roundShop{top:105px!important;width:min(620px,72vw)!important;max-height:75vh;overflow:auto;padding:12px!important;background:linear-gradient(145deg,#102437fa,#152f42f7)!important;border:1px solid #55c9df!important;border-radius:12px!important;box-shadow:0 9px 34px #0008!important;pointer-events:auto;}
.jtShopHead{display:flex;align-items:center;justify-content:space-between;text-align:left;gap:8px}.jtShopHead strong{font:900 16px Arial!important;letter-spacing:1px;color:#d0f6ff!important}.jtShopHead small{display:block!important;font-size:10px!important;color:#9eb5c9!important}.jtShopCredits{font:700 11px Arial;color:#ffda78;white-space:nowrap}.jtShopCredits b{font-size:17px;color:#ffe087}.jtShopHead #shopClose{border-radius:6px;background:#283d51;padding:5px 12px;color:white}
.jtShopTimer{height:4px;background:#ffffff22;overflow:hidden;border-radius:3px;margin:8px 0 3px}.jtShopTimer i{display:block;height:100%;background:linear-gradient(90deg,#f4c94b,#6fe6d6);transition:width .18s linear}.jtShopTime{display:flex;justify-content:space-between;margin-bottom:5px;font:700 11px Arial;color:#c5efff}.jtShopTime b{color:#ffda78}
.jtShopGrid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:6px}.jtShopGrid button.jtShopCard{min-width:0;padding:4px!important;border:1px solid #4e6a7e!important;background:#203b50!important;border-radius:7px!important;color:#edf7ff;display:flex;flex-direction:column;align-items:center;gap:1px;line-height:1.12;white-space:normal;touch-action:manipulation;min-height:78px}.jtShopCard svg{width:58px;height:27px;color:#d1e6fa}.jtShopCard b{font-size:11px;letter-spacing:.2px}.jtShopCard small{font-size:8px!important;color:#afc5d8!important}.jtShopCard span{font:bold 10px Arial;color:#ffdc76}.jtShopGrid button.jtSelected{border-color:#ffce50!important;background:#354b4a!important;box-shadow:inset 0 0 0 1px #ffce50}.jtShopGrid button.jtOwned:not(.jtSelected){border-color:#66dcae!important}.jtShopGrid button:disabled{opacity:.45}
.jtShopBottom{display:flex;align-items:center;justify-content:space-between;gap:6px;margin-top:8px;font:700 11px Arial;color:#d2e7f5}.jtShopBottom button{border-radius:5px;padding:6px 13px;background:#274761;color:#fff}.jtShopBottom small{font-size:9px!important}
@media(max-height:550px){#roundShop{top:86px!important;padding:6px!important;width:min(480px,67vw)!important;max-height:76vh}.jtShopHead strong{font-size:12px!important}.jtShopHead small{display:none!important}.jtShopHead #shopClose{padding:2px 8px}.jtShopTimer{margin:4px 0 2px}.jtShopTime{font-size:9px;margin-bottom:3px}.jtShopGrid{gap:3px}.jtShopGrid button.jtShopCard{min-height:57px;padding:2px!important;gap:0}.jtShopCard svg{width:42px;height:19px}.jtShopCard b{font-size:9px}.jtShopCard small{font-size:7px!important}.jtShopCard span{font-size:9px}.jtShopBottom{margin-top:4px;font-size:9px}.jtShopBottom button{padding:3px 7px}.jtShopBottom small{font-size:8px!important}#jtTeamHUD{top:66px;font-size:9px;padding:3px 5px}}
</style></head>`);
for(const m of h.matchAll(/<script(?:\s[^>]*)?>([\s\S]*?)<\/script>/gi))if(m[1].trim())new vm.Script(m[1]);
fs.writeFileSync(file,h);console.log('PASS: squad, team rules, shop, inline syntax');
