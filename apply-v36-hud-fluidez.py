from pathlib import Path
import sys
p=Path(sys.argv[1])/'index.html';s=p.read_text()
def rep(a,b):
 global s
 assert s.count(a)==1,(a[:120],s.count(a))
 s=s.replace(a,b,1)
# Helpers are declared before the initial resetRound() call.
rep("function prepActive(){return shieldLeft>0}",'''function prepActive(){return shieldLeft>0}
function jtHudHidden(e,v){if(e.hidden!==v)e.hidden=v}
function jtHudDisabled(e,v){if(e.disabled!==v)e.disabled=v}
function jtHudAttribute(e,k,v){if(e.getAttribute(k)!==v)e.setAttribute(k,v)}
function jtHudStyle(e,k,v){if(e.style[k]!==v)e.style[k]=v}
let jtHudBatch=false,jtHudDirty=false,jtHudBatchEnabled=true;
function jtStepHudFrame(total){
 const steps=Math.max(1,Math.ceil(total/.05)),dt=total/steps;
 if(!jtHudBatchEnabled){for(let j=0;j<steps;j++)update(dt);return}
 jtHudBatch=true;try{for(let j=0;j<steps;j++)update(dt)}finally{jtHudBatch=false;if(jtHudDirty){jtHudDirty=false;updateHUD()}}
}''')
rep("let jtQuickPrevious=null,jtQuickChoice=null;","let jtQuickPrevious=null,jtQuickChoice=null,jtRoundShopCacheKey='';")
rep("function jtQuickResetMatch(){jtQuickPrevious=null;jtQuickChoice=null;jtQuickNotice('')}","function jtQuickResetMatch(){jtQuickPrevious=null;jtQuickChoice=null;jtRoundShopCacheKey='';jtQuickNotice('')}")
rep("function jtQuickNextRound(){jtQuickPrevious=jtQuickChoice;jtQuickChoice=null;jtQuickNotice('');","function jtQuickNextRound(){jtQuickPrevious=jtQuickChoice;jtQuickChoice=null;jtRoundShopCacheKey='';jtQuickNotice('');")
rep("function jtQuickPaint(free,put){\n jtQuickChoice={id:weapon,gels:free?0:gelPurchased};","function jtQuickPaint(free,put){")
rep("b.disabled=!plan||!plan.ok;b.classList.toggle('jtReady',!!plan?.ready);","jtHudDisabled(b,!plan||!plan.ok);b.classList.toggle('jtReady',!!plan?.ready);")
# Round shop: keep per-round selection state while closed; only repaint cards when state changes.
a=s.index("function paintRoundShop(){");b=s.index("function jtBuyWeapon",a)
s=s[:a]+'''function paintRoundShop(){
 const free=jtRoundShopFree(),active=state==='play'&&prepActive(),badge=$('roundShieldStatus'),shop=$('roundShop');
 jtHudHidden(badge,!active);jtHudHidden(shop,!active||shopClosed);
 jtHudText('shieldSeconds',Math.ceil(shieldLeft));
 if(!active){jtRoundShopCacheKey='';return}
 const gelTarget=free?0:gelPurchased;
 if(jtQuickChoice?.id!==weapon||jtQuickChoice?.gels!==gelTarget)jtQuickChoice={id:weapon,gels:gelTarget};
 const tag=badge.firstChild,txt=free?'EQUIPAR · ':'COMPRA · ';if(tag.nodeValue!==txt)tag.nodeValue=txt;
 if(shopClosed){jtRoundShopCacheKey='';return}
 const title=shop.querySelector('.jtShopHead strong'),heading=free?'EQUIPAMENTO GRATUITO':'FASE DE COMPRA';if(title.textContent!==heading)title.textContent=heading;
 const put=(e,v)=>{v=String(v);if(e.textContent!==v)e.textContent=v};
 put($('jtShopTime'),Math.ceil(shieldLeft)+'s');jtHudStyle($('jtShopTimerBar'),'width',(100*shieldLeft/SHIELD_DURATION)+'%');
 let ownedMask=0;for(let i=0;i<weapons.length;i++)if(roundOwned[i])ownedMask|=1<<i;
 const key=[free?1:0,weapon,roundCash,gelPurchased,gelCount,ownedMask,jtQuickPrevious?.id??-1,jtQuickPrevious?.gels??-1].join('|');
 if(key===jtRoundShopCacheKey)return;jtRoundShopCacheKey=key;
 put($('roundCash'),roundCash);put($('shopGelCount'),free?gelCount:gelPurchased);put(shop.querySelector('.jtShopBottom small'),free?'Equipamento gratuito · sem gastar Dimas':'Créditos apenas do round');put($('jtShopFeedback'),weapons[weapon].name+' EQUIPADA');
 jtQuickPaint(free,put);jtHudDisabled($('buyGel'),gelPurchased>=ROUND_GEL_LIMIT||roundCash<50);put($('buyGel'),gelPurchased>=ROUND_GEL_LIMIT?'LIMITE DE GELO':'+ GELO · 50');
 for(let i=0;i<weapons.length;i++){const b=shop.querySelector('[data-weapon="'+i+'"]'),owned=!!roundOwned[i];jtHudDisabled(b,!owned&&roundCash<weapons[i].cost);b.classList.toggle('jtOwned',owned);b.classList.toggle('jtSelected',weapon===i);put(b.querySelector('[data-shop-price]'),weapon===i?'EQUIPADA':owned?'EQUIPAR':roundCash<weapons[i].cost?weapons[i].cost+' · INSUF.':weapons[i].cost+' CR')}
}
'''+s[b:]
rep("function paintSafe(){const e=$('safeStatus');if(jtDomActive){e.hidden=state!=='play';e.classList.remove('outside');return;}const b=safeBounds(),outside=outsideSafe(player,b)&&!prepActive();e.hidden=state!=='play';","function paintSafe(){const e=$('safeStatus');if(jtTrainActive){jtHudHidden(e,true);return;}if(jtDomActive){jtHudHidden(e,state!=='play');e.classList.remove('outside');return;}const b=safeBounds(),outside=outsideSafe(player,b)&&!prepActive();jtHudHidden(e,state!=='play');")
rep("const panel=$('jtDomHUD');panel.hidden=!jtDomActive||state==='menu';","const panel=$('jtDomHUD');jtHudHidden(panel,!jtDomActive||state==='menu');")
rep("function jtSquadHud(){const e=$('jtTeamHUD');e.hidden=!jtSquadActive;","function jtSquadHud(){const e=$('jtTeamHUD');jtHudHidden(e,!jtSquadActive);")
rep("dot.hidden=i>=team.length;dot.classList.toggle('out',!team[i]||team[i].hp<=0);","jtHudHidden(dot,i>=team.length);dot.classList.toggle('out',!team[i]||team[i].hp<=0);")
rep("if(!jtDomActive&&player.hp<=0&&state==='play')$('notice').textContent='ELIMINADO · ACOMPANHANDO EQUIPE';","if(!jtDomActive&&player.hp<=0&&state==='play')jtHudText('notice','ELIMINADO · ACOMPANHANDO EQUIPE');")
rep("const active=jtTrainActive&&state==='play';$('jtTrainHUD').hidden=!active;if(!active){$('jtTrainPanel').hidden=true;return;}","const active=jtTrainActive&&state==='play';jtHudHidden($('jtTrainHUD'),!active);if(!active){jtHudHidden($('jtTrainPanel'),true);return;}")
rep("$('jtChallengeBtn').setAttribute('aria-label',c?'Cancelar desafio e voltar ao treino':'Iniciar Desafio 30 segundos');$('jtChallengeBtn').hidden=c?.phase==='result';$('jtTrainMove').disabled=!!c;$('jtTrainClear').disabled=!!c;","jtHudAttribute($('jtChallengeBtn'),'aria-label',c?'Cancelar desafio e voltar ao treino':'Iniciar Desafio 30 segundos');jtHudHidden($('jtChallengeBtn'),c?.phase==='result');jtHudDisabled($('jtTrainMove'),!!c);jtHudDisabled($('jtTrainClear'),!!c);")
rep("$('safeStatus').hidden=true;if(reserve[weapon]<50)reserve[weapon]=999;","jtHudHidden($('safeStatus'),true);if(reserve[weapon]<50)reserve[weapon]=999;")
rep("function jtTrainTick(dt){jtChallengeSync();","function jtTrainTick(dt){if(reserve[weapon]<50)reserve[weapon]=999;jtChallengeSync();")
rep("function paintStanceButtons(){for(const id of ['run','pcRun']){const b=$(id);if(b){b.classList.toggle('active',runTouch);b.setAttribute('aria-pressed',String(runTouch));}}for(const id of ['crouch','pcCrouch']){const b=$(id);if(b){b.classList.toggle('active',crouching);b.setAttribute('aria-pressed',String(crouching));b.style.borderColor=crouching?'#ffc533':'';}}}","function paintStanceButtons(){for(const id of ['run','pcRun']){const b=$(id);if(b){b.classList.toggle('active',runTouch);jtHudAttribute(b,'aria-pressed',String(runTouch));}}for(const id of ['crouch','pcCrouch']){const b=$(id);if(b){b.classList.toggle('active',crouching);jtHudAttribute(b,'aria-pressed',String(crouching));jtHudStyle(b,'borderColor',crouching?'rgb(255, 197, 51)':'');}}}")
a=s.index('function updateHUD(){');b=s.index('function update(dt)',a)
s=s[:a]+'''function updateHUD(){
 if(jtHudBatch){jtHudDirty=true;return}
 paintStanceButtons();const action=reloadT>0?"RECARREGANDO":player.emoteT>0?"EMOTE":player.y>(player.ground||0)+.06?"NO AR":crouching?"AGACHADO":aiming?"MIRANDO":player.run?"CORRENDO":"";
 const status=$('jtActionStatus');jtHudHidden(status,!action);jtHudText('jtActionStatus',action);
 if(!jtTrainActive){jtHudText('ps',score[0]);jtHudText('bs',score[1]);let t=Math.ceil(Math.max(0,time));jtHudText('clock',String(Math.floor(t/60)).padStart(2,'0')+':'+String(t%60).padStart(2,'0'))}
 if(!jtTrainActive&&!jtDomActive)jtHudText('round','OBJETIVO: '+goal+' • ROUND '+Math.min(goal*2-1,score[0]+score[1]+(state==='round'?0:1)));
 jtHudText('hptext','HP '+Math.ceil(player.hp)+'/200');jtHudStyle($('hpfill'),'width',(player.hp/2)+'%');jtHudStyle($('hpfill'),'backgroundColor',player.hp<60?'rgb(243, 79, 74)':'rgb(228, 240, 233)');
 jtHudText('weaponName',weapons[weapon].name);jtHudText('ammo',reloadT>0?'↻':ammo[weapon]);jtHudText('reserve',' / '+reserve[weapon]);jtHudText('gc',gelCount);jtHudText('mc',medCount);if($('bagGel'))jtHudText('bagGel',gelCount);if($('bagMed'))jtHudText('bagMed',medCount);
 if(!jtTrainActive&&!jtSquadActive){jtHudText('killCount',score[0]);jtHudText('aliveCount',(player.hp>0?1:0)+(bot.hp>0?1:0))}
 setHudIcon('medTouch','CURA '+medCount);setHudIcon('gel','GELO '+gelCount);for(let i=3;i<weapons.length;i++)jtHudHidden($('w'+i),!roundOwned[i]);for(let i=0;i<weapons.length;i++){const wb=$('w'+i);wb.classList.toggle('chosen',weapon===i);jtHudDisabled(wb,!roundOwned[i])}
 paintRoundShop();paintSafe();jtHudText('notice',!jtDomActive&&jtSquadActive&&player.hp<=0&&state==='play'?'ELIMINADO · ACOMPANHANDO EQUIPE':notice);$('cross').classList.toggle('hit',hitT>0);jtHudStyle($('hurt'),'opacity',String(clamp(hurtT*1.8,0,1)));jtHudStyle($('damage'),'opacity',String(clamp(damageT*3,0,1)));updateCrosshair();jtHudHidden($('reloadStatus'),reloadT<=0);if(brActive)brHUD();jtSquadHud();jtTrainHud();jtDomHud();
}
'''+s[b:]
rep("const raw=Math.max(0,t-prev),total=Math.min(.10,raw/1000),steps=Math.max(1,Math.ceil(total/.05)),dt=total/steps;prev=t;jtPerfTick(raw,t);for(let j=0;j<steps;j++)update(dt);","const raw=Math.max(0,t-prev),total=Math.min(.10,raw/1000);prev=t;jtPerfTick(raw,t);jtStepHudFrame(total);")
p.write_text(s)
