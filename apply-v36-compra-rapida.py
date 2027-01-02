from pathlib import Path
import sys
d=Path(sys.argv[1]); p=d/'index.html';s=p.read_text()
def rep(a,b):
 global s
 assert s.count(a)==1,(a[:120],s.count(a))
 s=s.replace(a,b,1)
rep('<button id="shopClose" aria-label="Fechar compra">✕</button>','<button id="shopClose" aria-label="Fechar compra">FECHAR</button>')
rep('<div class="jtShopGrid"><button id="buySMG"', '''<div class="jtQuickLabel"><b>COMBOS RÁPIDOS</b><small>Selecione com um toque; sem compra automática</small></div><div id="jtQuickGrid" class="jtQuickGrid" aria-label="Combos de equipamento"><button type="button" data-quick="0"><b>COMBO 01</b><small></small><span></span></button><button type="button" data-quick="1"><b>COMBO 02</b><small></small><span></span></button><button type="button" data-quick="2"><b>COMBO 03</b><small></small><span></span></button><button type="button" data-quick="last"><b>REPETIR ROUND</b><small></small><span></span></button></div><div class="jtQuickLabel jtQuickCatalog"><b>ARSENAL</b><small>Ou escolha item por item</small></div><div class="jtShopGrid"><button id="buySMG"''')
rep('<small>Créditos apenas do round</small></div></section><canvas id="map"', '<small>Créditos apenas do round</small></div><div id="jtQuickNotice" role="status" aria-live="polite"></div></section><canvas id="map"')
css="""<style id="jtQuickShopStyles">
#roundShop{width:min(740px,77vw)!important;max-height:calc(100vh - 115px)!important;background:linear-gradient(145deg,#102437fc,#182f42fa)!important;overscroll-behavior:contain;touch-action:pan-y!important}
.jt-round-online #roundShop .jtShopCredits,.jt-round-online #buyGel{display:none!important}
.jtQuickLabel{display:flex;justify-content:space-between;align-items:center;gap:8px;color:#e3f1ff;text-align:left;font:bold 11px Arial;margin:7px 0 4px;letter-spacing:.7px}.jtQuickLabel small{font:10px Arial!important;color:#9eb5c9!important;letter-spacing:0}
.jtQuickGrid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:6px}.jtQuickGrid button{min-width:0!important;padding:7px 4px!important;border:1px solid #4a8495!important;background:linear-gradient(145deg,#244a59,#193447)!important;display:flex;flex-direction:column;align-items:flex-start;gap:2px;text-align:left;white-space:normal;line-height:1.1;min-height:55px}.jtQuickGrid button b{font:900 11px Arial;color:#a6f3de}.jtQuickGrid button small{font:bold 10px Arial!important;color:#d5e7f5!important}.jtQuickGrid button span{color:#ffda78;font:bold 11px Arial}.jtQuickGrid button[data-quick=last]{background:linear-gradient(145deg,#4b414c,#293c50)!important;border-color:#877a8e!important}.jtQuickGrid button.jtReady{border-color:#ffcf64!important;box-shadow:inset 0 0 0 1px #ffcf64}.jtQuickGrid button:disabled{opacity:.55}.jtQuickGrid button:focus-visible,#roundShop button:focus-visible{outline:2px solid #b4fff0;outline-offset:1px}
#jtQuickNotice{font:bold 10px Arial;color:#a6f3de;min-height:13px;margin-top:4px;text-align:left}#jtQuickNotice:empty{display:none}#jtQuickNotice.jtError{color:#ffb1a5}.jtShopGrid button.jtShopCard{min-height:70px}
@media(max-height:550px){#roundShop{top:86px!important;width:min(700px,78vw)!important;max-height:calc(100vh - 93px)!important;padding:5px!important}.jtQuickLabel{font-size:9px;margin:4px 0 3px}.jtQuickLabel small{font-size:8px!important}.jtQuickGrid{gap:3px}.jtQuickGrid button{min-height:39px;padding:3px 4px!important;gap:1px}.jtQuickGrid button b{font-size:9px}.jtQuickGrid button small,.jtQuickGrid button span{font-size:8px!important}.jtShopGrid button.jtShopCard{min-height:54px!important}#jtQuickNotice{font-size:9px;min-height:10px;margin:2px 0 0}}
@media(orientation:portrait){#roundShop{width:94vw!important;max-height:calc(100vh - 105px)!important}.jtQuickGrid{grid-template-columns:repeat(2,minmax(0,1fr))}.jtShopGrid{grid-template-columns:repeat(2,minmax(0,1fr))}}
</style>"""
rep('</head>',css+'</head>')
# Before resetRound initialization; selection memory scoped to current match (never persisted).
rep("function prepActive(){return shieldLeft>0}", """function prepActive(){return shieldLeft>0}
const jtQuickPresets=[{id:0,gels:2},{id:4,gels:3},{id:3,gels:1}];
let jtQuickPrevious=null,jtQuickChoice=null;
function jtRoundShopFree(){return document.body.classList.contains('jt-round-online')}
function jtQuickResetMatch(){jtQuickPrevious=null;jtQuickChoice=null;jtQuickNotice('')}
function jtQuickNextRound(){jtQuickPrevious=jtQuickChoice;jtQuickChoice=null;jtQuickNotice('');$('roundShop').scrollTop=0}
function jtQuickNotice(msg,error=false){const el=$('jtQuickNotice');if(el.textContent!==msg)el.textContent=msg;el.classList.toggle('jtError',error)}
function jtQuickSpec(key){return key==='last'?jtQuickPrevious:jtQuickPresets[Number(key)]}
function jtQuickPlan(spec){
 if(!spec||!Number.isInteger(spec.id)||!weapons[spec.id]||!Number.isInteger(spec.gels)||spec.gels<0||spec.gels>ROUND_GEL_LIMIT)return null;
 const free=jtRoundShopFree(),wanted=free?0:Math.max(0,spec.gels-gelPurchased),cost=free?0:(roundOwned[spec.id]?0:weapons[spec.id].cost)+wanted*50;
 return {id:spec.id,gels:wanted,cost,free,ok:free?!!roundOwned[spec.id]:roundCash>=cost,ready:!!roundOwned[spec.id]&&weapon===spec.id&&wanted===0};
}
function jtQuickApply(key){
 if(state!=='play'||!prepActive()||shopClosed)return false;
 const plan=jtQuickPlan(jtQuickSpec(key));if(!plan)return false;
 if(!plan.ok){jtQuickNotice('CRÉDITOS INSUFICIENTES · nada comprado',true);return false}
 if(plan.ready){jtQuickNotice('COMBO JÁ EQUIPADO · sem novo débito');return true}
 // Validate full cost before updating existing temporary round inventory; no partial purchase.
 if(!plan.free){roundCash-=plan.cost;roundOwned[plan.id]=true;gelPurchased+=plan.gels;gelCount+=plan.gels}
 weapon=plan.id;reloadT=0;sound(520,.09,'sine',.035);jtQuickNotice(plan.free?'EQUIPAMENTO GRATUITO SELECIONADO':plan.cost?'COMBO EQUIPADO · '+plan.cost+' CR usados':'COMBO EQUIPADO · sem novo débito');updateHUD();return true
}
function jtQuickPaint(free,put){
 jtQuickChoice={id:weapon,gels:free?0:gelPurchased};
 for(const b of $('jtQuickGrid').querySelectorAll('[data-quick]')){
  const spec=jtQuickSpec(b.dataset.quick),plan=jtQuickPlan(spec);
  const detail=spec?weapons[spec.id].name+(free?'':spec.gels?' + '+spec.gels+' GELO'+(spec.gels>1?'S':''):''):'Disponível no próximo';
  put(b.querySelector('small'),detail);
  put(b.querySelector('span'),!plan?'—':plan.ready?'EQUIPADO':!plan.ok?plan.cost+' CR · INSUF.':free?'GRÁTIS':plan.cost?plan.cost+' CR':'EQUIPAR · 0 CR');
  b.disabled=!plan||!plan.ok;b.classList.toggle('jtReady',!!plan?.ready);
 }
}
""")
rep("const free=document.body.classList.contains('jt-duel-online'),active=state==='play'&&prepActive();","const free=jtRoundShopFree(),active=state==='play'&&prepActive();")
rep("put($('jtShopFeedback'),weapons[weapon].name+' EQUIPADA');","put($('jtShopFeedback'),weapons[weapon].name+' EQUIPADA');jtQuickPaint(free,put);")
rep("function buyRoundItem(i){if(state!=='play'||!prepActive())return;","function buyRoundItem(i){if(state!=='play'||!prepActive()||jtRoundShopFree())return;")
rep("function resetRound(){jtEmoteClose();","function resetRound(){jtQuickNextRound();jtEmoteClose();")
rep("if(!hasGame||matchEnded){goal=mode.rounds;score=[0,0];","if(!hasGame||matchEnded){jtQuickResetMatch();document.body.classList.remove('jt-round-online');goal=mode.rounds;score=[0,0];")
rep("document.querySelectorAll('#roundShop [data-weapon]').forEach(b=>b.onclick=()=>jtBuyWeapon(+b.dataset.weapon));","document.querySelectorAll('#roundShop [data-weapon]').forEach(b=>b.onclick=()=>{jtQuickNotice('');jtBuyWeapon(+b.dataset.weapon)});$('jtQuickGrid').querySelectorAll('[data-quick]').forEach(b=>b.onclick=()=>jtQuickApply(b.dataset.quick));")
rep("$('buyGel').onclick=()=>buyRoundItem(3);","$('buyGel').onclick=()=>{jtQuickNotice('');buyRoundItem(3)};")
# keyboard / pointer re-open remains visible through shield. 
p.write_text(s)
o=d/'online.js';x=o.read_text()
def ore(a,b):
 global x
 assert x.count(a)==1,(a[:120],x.count(a))
 x=x.replace(a,b,1)
ore("document.body.classList.remove('jt-duel-online');","document.body.classList.remove('jt-duel-online','jt-round-online');jtQuickResetMatch();")
ore("function startRound(s){if(!roundId)jtStatsBegin(","function startRound(s){if(!roundId)jtQuickResetMatch();document.body.classList.add('jt-round-online');if(!roundId)jtStatsBegin(")
ore("shopClosed=!duel();roundCash=0;","shopClosed=false;roundCash=0;")
o.write_text(x)
