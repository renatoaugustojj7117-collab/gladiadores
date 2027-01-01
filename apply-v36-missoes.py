from pathlib import Path
import sys
d=Path(sys.argv[1]);p=d/'index.html';s=p.read_text()
def rep(a,b):
 global s
 assert s.count(a)==1,(a[:100],s.count(a))
 s=s.replace(a,b,1)
logic="""// Local mission progression uses Sao Paulo calendar periods; no server grants or account schema changes.
const jtMissionDefs={
 day:[
 {id:'d_games',title:'Em campo',desc:'Conclua 2 partidas válidas',metric:'games',goal:2,gold:50,diamonds:0,icon:'◆'},
 {id:'d_win',title:'Primeira vitória',desc:'Vença 1 partida válida',metric:'wins',goal:1,gold:0,diamonds:25,icon:'★'},
 {id:'d_bull',title:'Mira de precisão',desc:'Acerte 5 centros no Campo de Treinamento',metric:'bull',goal:5,gold:50,diamonds:0,icon:'◎'}],
 week:[
 {id:'w_games',title:'Maratona de arenas',desc:'Conclua 8 partidas válidas',metric:'games',goal:8,gold:200,diamonds:0,icon:'◆'},
 {id:'w_win',title:'Na pressão',desc:'Vença 4 partidas válidas',metric:'wins',goal:4,gold:0,diamonds:100,icon:'★'},
 {id:'w_team',title:'Em equipe',desc:'Conclua 3 Contra Squad ou Duelo 2v2 online',metric:'team',goal:3,gold:120,diamonds:40,icon:'◈'},
 {id:'w_hits',title:'Treino de elite',desc:'Acerte 30 alvos no Campo de Treinamento',metric:'hits',goal:30,gold:100,diamonds:20,icon:'◎'}],
 season:[
 {id:'s_games',title:'Operação da temporada',desc:'Conclua 20 partidas válidas neste mês',metric:'games',goal:20,gold:300,diamonds:150,icon:'★'},
 {id:'s_win',title:'Campeão da temporada',desc:'Vença 10 partidas válidas neste mês',metric:'wins',goal:10,gold:200,diamonds:100,icon:'♛'}]
};
let jtMissionTab='day';
const jtMissionScopes=['day','week','season'];
const jtMissionDateFmt=new Intl.DateTimeFormat('en-CA',{timeZone:'America/Sao_Paulo',year:'numeric',month:'2-digit',day:'2-digit'});
function jtMissionMonth(key){const d=new Date(key+'-15T12:00:00Z');return new Intl.DateTimeFormat('pt-BR',{month:'long',timeZone:'America/Sao_Paulo'}).format(d).toUpperCase()}
function jtMissionDay(now=Date.now()){const a=Object.fromEntries(jtMissionDateFmt.formatToParts(new Date(now)).map(p=>[p.type,p.value]));return a.year+'-'+a.month+'-'+a.day;}
function jtMissionPeriods(now=Date.now()){const day=jtMissionDay(now),d=new Date(day+'T12:00:00Z'),offset=(d.getUTCDay()+6)%7;d.setUTCDate(d.getUTCDate()-offset);return {day,week:d.toISOString().slice(0,10),season:day.slice(0,7)}}
function jtMissionReset(scope,key){const d=new Date((scope==='season'?key+'-01':key)+'T12:00:00Z');if(scope==='season')d.setUTCMonth(d.getUTCMonth()+1);else d.setUTCDate(d.getUTCDate()+(scope==='week'?7:1));return d.toISOString().slice(0,10).split('-').reverse().join('/')}
function jtMissionNormalize(base,now=Date.now()){
 const periods=jtMissionPeriods(now),out={};
 for(const scope of jtMissionScopes){const raw=base&&typeof base==='object'?base[scope]:null,key=periods[scope],re=scope==='season'?/^\\d{4}-\\d{2}$/:/^\\d{4}-\\d{2}-\\d{2}$/;
 const oldKey=typeof raw?.key==='string'&&re.test(raw.key)?raw.key:'',keep=oldKey&&oldKey>=key,progress={},claimed=[];
 for(const m of jtMissionDefs[scope]){const value=keep&&raw.progress?Math.floor(Number(raw.progress[m.id])||0):0;progress[m.id]=Math.max(0,Math.min(m.goal,value));if(keep&&Array.isArray(raw.claimed)&&raw.claimed.includes(m.id)&&progress[m.id]>=m.goal)claimed.push(m.id)}
 out[scope]={key:keep?oldKey:key,progress,claimed};
 }return out;
}
function jtMissionActiveCount(state=profile.jtMissions){const v=jtMissionNormalize(state);return jtMissionScopes.reduce((n,scope)=>n+jtMissionDefs[scope].filter(m=>v[scope].progress[m.id]>=m.goal&&!v[scope].claimed.includes(m.id)).length,0)}
function jtMissionBadge(){const b=$('jtMissionBadge');if(!b)return;const n=jtMissionActiveCount();b.textContent=n?String(n):'NOVO';b.classList.toggle('claimable',n>0);const month=$('jtMissionMonth');if(month)month.textContent='EVENTO · '+jtMissionMonth(jtMissionPeriods().season);const label=$('jtMissionLobbyLabel');if(label)label.textContent=n?n+(n===1?' RECOMPENSA DISPONÍVEL':' RECOMPENSAS DISPONÍVEIS')+' ▸':'VER MISSÕES ▸';}
function jtMissionAdvance(metrics,save=false){if(!onlineIdentity)return false;const previous=profile.jtMissions,next=jtMissionNormalize(previous);let changed=JSON.stringify(previous)!==JSON.stringify(next);
 for(const scope of jtMissionScopes)for(const m of jtMissionDefs[scope]){const inc=Math.min(1,Math.max(0,Math.floor(Number(metrics[m.metric])||0)));if(!inc)continue;const n=Math.min(m.goal,next[scope].progress[m.id]+inc);if(n!==next[scope].progress[m.id]){next[scope].progress[m.id]=n;changed=true}}
 if(changed){profile.jtMissions=next;if(save)saveProfile();}return changed;
}
function jtMissionMatch(win,type,save=false){if(!['classic','rank','cs','x1','duel'].includes(type))return false;return jtMissionAdvance({games:1,wins:win===true?1:0,team:type==='cs'||type==='duel'?1:0},save);}
function jtMissionTrain(head){return jtMissionAdvance({hits:1,bull:head?1:0},true);}
function jtMissionCollect(id){if(page!=='missions'||!onlineIdentity||hasGame)return false;profile.jtMissions=jtMissionNormalize(profile.jtMissions);let gold=0,diamonds=0,claimed=0;
 for(const scope of jtMissionScopes)for(const m of jtMissionDefs[scope]){const bucket=profile.jtMissions[scope];if((id==='all'||m.id===id)&&bucket.progress[m.id]>=m.goal&&!bucket.claimed.includes(m.id)){bucket.claimed.push(m.id);gold+=m.gold;diamonds+=m.diamonds;claimed++;}}
 if(!claimed){paintPage();return false;}profile.gold+=gold;profile.diamonds+=diamonds;saveProfile();toast('RESGATADO · '+(gold?'+'+gold+' OURO ':'')+(diamonds?'+'+diamonds+' DIMAS':''));paintPage();return true;
}
function jtMissionMarkup(){const st=jtMissionNormalize(profile.jtMissions);profile.jtMissions=st;const names={day:'DIÁRIAS',week:'SEMANAIS',season:'TEMPORADA'},scope=jtMissionScopes.includes(jtMissionTab)?jtMissionTab:'day',v=st[scope],tasks=jtMissionDefs[scope],done=tasks.filter(m=>v.progress[m.id]>=m.goal).length,count=jtMissionActiveCount(st),pending=tasks.filter(m=>v.progress[m.id]>=m.goal&&!v.claimed.includes(m.id)).length;
 const tabs=jtMissionScopes.map(k=>btn(names[k]+' '+jtMissionDefs[k].filter(m=>st[k].progress[m.id]>=m.goal).length+'/'+jtMissionDefs[k].length,'missionTab:'+k,k===scope?'jtMissionSelected':'')).join('');
 return '<section class="jtMissionHero"><div class="jtMissionHeroText"><small>EVENTO DE '+jtMissionMonth(st.season.key)+' · JAVALI TECH</small><h3>OPERAÇÃO '+jtMissionMonth(st.season.key)+'</h3><p>Entre na arena, complete desafios e conquiste recompensas.</p></div><div class="jtMissionHeroIcon" aria-hidden="true">★</div></section><div class="jtMissionSummary"><div><small>'+names[scope]+' CONCLUÍDAS</small><b>'+done+'/'+tasks.length+'</b></div><div><small>RENOVAM EM</small><b>'+jtMissionReset(scope,v.key)+'</b></div><div><small>PRONTAS PARA RESGATE</small><b>'+count+'</b></div><button data-act="missionClaim:all" class="goldBtn" '+(count?'':'disabled')+'>COLETAR TUDO</button></div><div class="jtMissionTabs">'+tabs+'</div><div class="jtMissionList">'+tasks.map(m=>{const n=v.progress[m.id],claimed=v.claimed.includes(m.id),ready=n>=m.goal;return '<article class="jtMissionCard '+(ready&&!claimed?'jtMissionReady':'')+'"><div class="jtMissionIcon">'+m.icon+'</div><div class="jtMissionContent"><strong>'+m.title+'</strong><small>'+m.desc+'</small><div class="jtMissionTrack"><i style="width:'+Math.round(n/m.goal*100)+'%"></i></div><div class="jtMissionProgress"><span>'+n+' / '+m.goal+'</span><span>'+(claimed?'COLETADO':ready?'CONCLUÍDO':'EM PROGRESSO')+'</span></div></div><div class="jtMissionReward">'+(m.gold?'<b>● '+m.gold+' OURO</b>':'')+(m.diamonds?'<b>◆ '+m.diamonds+' DIMAS</b>':'')+'<button class="'+(ready&&!claimed?'goldBtn':'')+'" data-act="missionClaim:'+m.id+'" '+(!ready||claimed?'disabled':'')+'>'+(claimed?'RESGATADO':ready?'RESGATAR':'BLOQUEADO')+'</button></div></article>'}).join('')+'</div><p class="jtMissionNote">Horário de Brasília. Contam partidas completas de Gladiadores, Ranqueada, Contra Squad, X1 e Duelo 2v2; desistências e salas locais personalizadas não contam. Treino conta somente acertos reais. Recompensas virtuais são resgatadas na carteira deste navegador, não no correio.</p>';
}
"""
rep("function normalizeProfile(base={})",logic+"\nfunction normalizeProfile(base={})")
rep("const out={...defaults,...base};if(!Array.isArray(out.owned))","const out={...defaults,...base};out.jtMissions=jtMissionNormalize(out.jtMissions);if(!Array.isArray(out.owned))")
rep("function paintLobby(){ document.body.classList.toggle","function paintLobby(){ jtMissionBadge();document.body.classList.toggle")
rep("function awardMatch(win){profile.matches++;","function awardMatch(win){jtMissionMatch(win,mode.type);profile.matches++;")
rep("jtTrainStats.hits++;if(hit.head)jtTrainStats.bull++;jtTrainStats.damage+=damage;","jtTrainStats.hits++;if(hit.head)jtTrainStats.bull++;jtTrainStats.damage+=damage;jtMissionTrain(hit.head);")
rep("case 'pass':title='PASSE DE TEMPORADA';","case 'missions':title='EVENTOS · MISSÕES';h=jtMissionMarkup();break;\ncase 'pass':title='PASSE DE TEMPORADA';")
rep("if(a==='shopGroup'){if(page==='shop'", "if(a==='missionTab'){if(page==='missions'&&jtMissionScopes.includes(v)){jtMissionTab=v;paintPage()}return}if(a==='missionClaim'){jtMissionCollect(v);return}if(a==='shopGroup'){if(page==='shop'")
rep('<button data-page="pass"><small>TEMPORADA 01</small><b>PASSE DE ELITE</b><span>RECOMPENSAS ▸</span></button>','<button data-page="missions" id="jtMissionEvent"><small><span id="jtMissionMonth">EVENTO · JANEIRO</span> <em id="jtMissionBadge">NOVO</em></small><b>MISSÕES E PRÊMIOS</b><span id="jtMissionLobbyLabel">VER MISSÕES ▸</span></button>')
rep("V36 · COLEÇÕES 360° + PERSONAGEM 3D","V36 · MISSÕES + COLEÇÕES 360°")
# reset tabs on opening missions only; retain current tab during claim and repaint
rep("if(k==='shop')jtShopGroup='novidades';page=k;", "if(k==='shop')jtShopGroup='novidades';if(k==='missions')jtMissionTab='day';page=k;")
# Styling mission page not dependent on new global storage
rep("$('lobbyModal').classList.toggle('jtCollectionMode',page==='shop'||page==='vault');","$('lobbyModal').classList.toggle('jtCollectionMode',page==='shop'||page==='vault');$('lobbyModal').classList.toggle('jtMissionMode',page==='missions');")
rep("$('lobbyModal').classList.remove('jtPreviewMode','jtCollectionMode')","$('lobbyModal').classList.remove('jtPreviewMode','jtCollectionMode','jtMissionMode')")
css="""<style id="jtMissionStyles">
#jtMissionEvent{position:relative;background:linear-gradient(115deg,#47247b,#1d3d65 80%)!important;border-color:#a489ff!important}
#jtMissionBadge{font-style:normal;border-radius:8px;background:#77e9dc;color:#102c38;padding:2px 5px;font-size:9px;margin-left:4px}#jtMissionBadge.claimable{background:#ffd24d;color:#17212b}
#lobbyModal.jtMissionMode{background:#070c16d8;padding:10px}#lobbyModal.jtMissionMode #lobbyPanel{width:min(930px,96vw);max-height:95%;background:linear-gradient(145deg,#142637,#101823 70%);border-radius:13px;border-top:3px solid #ffcc50;padding:16px}
.jtMissionHero{display:flex;justify-content:space-between;align-items:center;gap:12px;border-radius:9px;border:1px solid #51668a;background:radial-gradient(ellipse at 88% 20%,#88602f 0%,#243957 46%,#182339 85%);padding:16px 22px;overflow:hidden}
.jtMissionHero small{font-size:11px;letter-spacing:2px;color:#ffdf80;font-weight:bold}.jtMissionHero h3{color:white!important;font-size:clamp(20px,3vw,36px)!important;font-style:italic;line-height:1;margin:8px 0!important}.jtMissionHero p{margin:3px 0!important;color:#d4e5f4!important}.jtMissionHeroIcon{color:#f9d36d;font-size:clamp(40px,6vw,78px);padding:5px 16px;text-shadow:0 0 20px #f3b34766;transform:rotate(-12deg)}
.jtMissionSummary{display:grid;grid-template-columns:repeat(3,1fr) auto;gap:8px;align-items:center;margin:12px 0}.jtMissionSummary>div{border:1px solid #37516a;border-radius:6px;padding:9px;background:#122337}.jtMissionSummary small{display:block;color:#aebfd2;font-size:10px}.jtMissionSummary b{font-size:18px;color:#ffdb74;display:block;margin-top:4px}.jtMissionSummary button{font-size:12px;padding:13px}
.jtMissionTabs{display:flex;gap:6px;margin:10px 0 9px;flex-wrap:wrap}.jtMissionTabs button{background:#15263a;color:#c5d6e9;border:1px solid #4c6380;flex:1;font-size:12px}.jtMissionTabs .jtMissionSelected{background:#8be7d6;color:#0e3038;border-color:#abf5e5}
.jtMissionList{display:grid;gap:8px}.jtMissionCard{display:grid;grid-template-columns:50px minmax(0,1fr) 145px;gap:12px;align-items:center;padding:12px;border:1px solid #3b526b;border-radius:8px;background:#122235}.jtMissionCard.jtMissionReady{border-color:#6bd9bd;background:linear-gradient(90deg,#19382f,#142539)}
.jtMissionIcon{height:50px;width:50px;display:grid;place-items:center;border-radius:9px;border:1px solid #6b8297;color:#ffd16a;background:#182c45;font-size:27px}.jtMissionContent{display:grid;gap:5px}.jtMissionContent strong{font-size:16px;color:#f3f8ff}.jtMissionContent small{font-size:12px;color:#c1d2e4}.jtMissionTrack{height:7px;border-radius:10px;background:#0a1420;border:1px solid #33465d;overflow:hidden}.jtMissionTrack i{height:100%;display:block;background:linear-gradient(90deg,#43b9ad,#b0ed9a);transition:width .2s}.jtMissionProgress{font-size:10px;display:flex;justify-content:space-between;color:#a7c4d9}.jtMissionReward{display:grid;gap:4px;text-align:center}.jtMissionReward b{color:#ffd078;font-size:12px}.jtMissionReward b:nth-child(2){color:#a5efff}.jtMissionReward button{font-size:11px;padding:8px}.jtMissionReward button:disabled,.jtMissionSummary button:disabled{opacity:.55;cursor:default}.jtMissionNote{font-size:11px!important;color:#a9bcd2!important;margin:10px 0 0!important}
@media(max-height:475px) and (orientation:landscape){#lobbyModal.jtMissionMode #lobbyPanel{padding:9px}.jtMissionHero{padding:7px 12px}.jtMissionHero h3{font-size:20px!important;margin:3px 0!important}.jtMissionHero small{font-size:9px}.jtMissionHero p{display:none}.jtMissionHeroIcon{font-size:35px;padding:0 12px}.jtMissionSummary{margin:6px 0;gap:4px}.jtMissionSummary>div{padding:5px}.jtMissionSummary small{font-size:8px}.jtMissionSummary b{font-size:13px;margin-top:2px}.jtMissionSummary button{font-size:10px;padding:8px}.jtMissionTabs{margin:5px 0}.jtMissionTabs button{padding:6px;font-size:10px}.jtMissionCard{grid-template-columns:31px minmax(0,1fr) 110px;gap:8px;padding:7px}.jtMissionIcon{width:31px;height:31px;font-size:18px}.jtMissionContent{gap:3px}.jtMissionContent strong{font-size:12px}.jtMissionContent small{font-size:10px}.jtMissionReward b{font-size:10px}.jtMissionReward button{font-size:10px;padding:6px}}
@media(max-width:540px) and (orientation:portrait){.jtMissionSummary{grid-template-columns:1fr 1fr}.jtMissionCard{grid-template-columns:30px minmax(0,1fr) 100px;gap:6px;padding:7px}.jtMissionIcon{width:30px;height:30px;font-size:17px}.jtMissionContent strong{font-size:13px}.jtMissionContent small{font-size:10px}.jtMissionReward b{font-size:10px}.jtMissionReward button{font-size:9px;padding:6px}}
</style>"""
rep('</head>',css+'</head>')
p.write_text(s)
o=d/'online.js';x=o.read_text();a="else if(s.phase==='done'){const won=s.winner===myTeam(),label=duelLabel();leave("
assert x.count(a)==1
o.write_text(x.replace(a,"else if(s.phase==='done'){const won=s.winner===myTeam(),label=duelLabel();jtMissionMatch(won,duel()?'duel':'x1',true);leave("))
