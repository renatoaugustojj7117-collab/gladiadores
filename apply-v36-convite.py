from pathlib import Path
import sys
root=Path(sys.argv[1])
p=root/'online.js'
s=p.read_text()
def replace(a,b):
 global s
 assert s.count(a)==1, (a[:100],s.count(a))
 s=s.replace(a,b)
start=s.index('function panel(){')
end=s.index('async function connect(kind)',start)
s=s[:start]+'''// V36: invitation links contain only the public room code and mode.
function jtInviteFromUrl(url){const q=new URL(url).searchParams;if(!q.has('sala'))return null;const code=(q.get('sala')||'').trim().toUpperCase(),mode=q.get('modo')||'x1';return /^[0-9A-F]{6}$/.test(code)&&['x1','duel','cs4'].includes(mode)?{code,mode}: {invalid:true};}
function jtInviteLink(code,mode){const url=new URL(location.pathname,location.origin);url.searchParams.set('sala',code);url.searchParams.set('modo',mode);return url.href;}
function jtRoomScroll(){for(const node of [$('panelBody'),$('lobbyPanel')])if(node)node.scrollTop=0;}
function jtRoomClass(on){$('lobbyModal').classList.toggle('jtRoomMode',on);}
function panel(){const p=$('panelBody');jtRoomClass(true);$('panelTitle').textContent='JOGAR COM AMIGOS';p.innerHTML=`<div class="jtRoomIntro"><p>Arena de Ferro (X1 e 4v4) · Coliseu de Aço (2v2)</p><label>MODO<select class="jtDuelMode" id="jtMode"><option value="x1">X1 ONLINE · 2 pessoas</option><option value="duel" ${page==='duel'?'selected':''}>DUELO RELÂMPAGO 2V2 · 4 pessoas</option><option value="cs4" ${page==='cs4'?'selected':''}>CONTRA SQUAD 4V4 ONLINE · 8 pessoas</option></select></label><label>SEU NICK<input id="jtNick" maxlength="20" value="${escL(profile.name==='TESTE'?'':profile.name||'')}"></label></div><div class="jtRoomChoices"><div class="tile" id="jtCreateTile"><b>CRIAR SALA PRIVADA</b><select id="jtGoal"><option value="1">1 vitória</option><option value="3" selected>3 vitórias</option><option value="5">5 vitórias</option><option value="7">7 vitórias</option></select><button class="goldBtn" id="jtCreate">CRIAR SALA</button></div><div class="tile" id="jtJoinTile"><b>ENTRAR NA SALA</b><input id="jtCode" placeholder="CÓDIGO DE 6 CARACTERES" maxlength="6" autocomplete="off" autocapitalize="characters" spellcheck="false"><button id="jtJoin">ENTRAR</button></div></div><p id="jtRoomStatus" aria-live="polite"></p>`;$('jtCreate').onclick=()=>connect('create');$('jtJoin').onclick=()=>connect('join');if(session)waiting();else jtRoomScroll()}
async function jtCopyRoom(input,what){const value=input.value,notice=$('jtCopyStatus');if(!notice)return;try{if(!navigator.clipboard?.writeText)throw Error('clipboard');await navigator.clipboard.writeText(value);if(notice.isConnected)notice.textContent=what+' copiado! Envie para seus amigos.';}catch{if(!input.isConnected)return;input.focus({preventScroll:true});input.select();try{input.setSelectionRange(0,value.length)}catch{}notice.textContent='Selecione e copie '+(what==='Link'?'o link':'o código')+' manualmente.';}}
function waiting(){const p=$('panelBody');jtRoomClass(true);$('panelTitle').textContent=duel()?duelLabel():'SALA ONLINE';p.innerHTML=`<div class="jtRoomWait"><div class="tile jtRoomShare"><b>CONVIDE SEUS AMIGOS</b><div class="jtRoomCodeRow"><input id="jtRoomCode" aria-label="Código da sala" readonly><button id="jtCopy" class="goldBtn">COPIAR CÓDIGO</button></div><label for="jtInviteUrl">LINK DO CONVITE</label><div class="jtRoomLinkRow"><input id="jtInviteUrl" aria-label="Link do convite" readonly><button id="jtCopyLink" class="goldBtn">COPIAR LINK</button></div><p id="jtCopyStatus" aria-live="polite">Envie o link; seu amigo entra com a própria conta.</p></div><div class="tile jtRoomInfo"><b>ESTADO DA SALA</b><p id="jtRoomStatus" aria-live="polite">Aguardando jogadores… Mantenha esta tela aberta.</p><div class="jtRoomProgress" role="progressbar" aria-label="Jogadores conectados" aria-valuemin="0" aria-valuemax="${roomCapacity()}" aria-valuenow="1"><i></i></div>${duel()?'<div id="jtDuelRoster" class="jtDuelRoster '+(cs4()?'jtCs4Roster':'')+'"></div><p>Os '+(roomCapacity()/2)+' primeiros formam uma equipe. Os próximos '+(roomCapacity()/2)+' formam a outra.</p>':'<p>O X1 começa assim que seu amigo entrar.</p>'}<button id="jtLeave">SAIR DA SALA</button></div></div>`;$('jtRoomCode').value=session.code;$('jtInviteUrl').value=jtInviteLink(session.code,onlineMode());$('jtCopy').onclick=()=>jtCopyRoom($('jtRoomCode'),'Código');$('jtCopyLink').onclick=()=>jtCopyRoom($('jtInviteUrl'),'Link');$('jtLeave').onclick=()=>leave('Você saiu da sala.');if(lastLobby){duelRoster(lastLobby);jtRoomProgress(lastLobby)}jtRoomScroll()}
function jtRoomProgress(s){const bar=document.querySelector('.jtRoomProgress');if(!bar)return;const n=Math.min(roomCapacity(),s.players?.length||0),cap=roomCapacity();bar.setAttribute('aria-valuenow',String(n));bar.firstElementChild.style.width=(100*n/cap)+'%';status(n+'/'+cap+' jogadores conectados · aguardando '+(cap-n)+' para começar.');}
'''+s[end:]
replace("status(duel()?'Sala '+s.code+' · '+s.players.length+'/'+roomCapacity()+' jogadores conectados':'Sala '+s.code+' ativa · aguardando seu amigo.');duelRoster(s);","jtRoomProgress(s);duelRoster(s);")
replace("else status('Reconectando… '+e.message)","else status('Reconectando à sala… mantenha esta tela aberta. Se a conexão voltar, você continuará na mesma sala.')")
replace("if(performance.now()-lastOK>85000)leave(","if(e.message==='Sala encerrada ou código inválido.')leave('A sala foi encerrada. Crie outra ou peça um novo convite.');else if(performance.now()-lastOK>85000)leave(")
replace("oldPage();if(page==='shop')","jtRoomClass(false);oldPage();if(page==='shop')")
replace("return oldClose()};","jtRoomClass(false);return oldClose()};")
replace("// V36: emote selector also uses the X1 cosmetic pose.","""// Wait for account and initial loading; consume once, never join automatically.
let jtPendingInvite=jtInviteFromUrl(location.href);
if(jtPendingInvite){const watch=new MutationObserver(jtOpenInvite);function jtOpenInvite(){if(!jtPendingInvite||!onlineIdentity||!$('accountGate').hidden||!$('loadingScreen').hidden||!$('renameGate').hidden||hasGame||state!=='menu'||session)return;const v=jtPendingInvite;jtPendingInvite=null;watch.disconnect();openPage(v.mode==='duel'?'duel':v.mode==='cs4'?'cs4':'rooms');if(v.invalid){status('Convite inválido. Peça um novo link ou digite o código da sala.');return;} $('jtMode').value=v.mode;$('jtCode').value=v.code;$('jtJoinTile').classList.add('jtInviteReady');$('jtJoinTile').querySelector('b').textContent='CONVITE RECEBIDO';$('jtJoin').classList.add('goldBtn');status('Convite pronto. Confira o código e toque em ENTRAR.');jtRoomScroll();}for(const id of ['loadingScreen','accountGate','renameGate'])watch.observe($(id),{attributes:true,attributeFilter:['hidden']});jtOpenInvite();}
// V36: emote selector also uses the X1 cosmetic pose.""")
p.write_text(s)
p=root/'index.html';h=p.read_text()
css="""<style id="jtInviteStyle">
#lobbyModal.jtRoomMode #lobbyPanel{width:min(820px,96vw);border-top-color:#69d8ce;border-radius:12px;background:linear-gradient(140deg,#1a3444,#111b29 78%)}
.jtRoomIntro label,.jtRoomShare label{display:block;color:#c0d9e4;font-size:11px;font-weight:bold;letter-spacing:.6px}
.jtRoomIntro input,.jtRoomIntro select,.jtRoomChoices input,.jtRoomChoices select{width:100%;margin:5px 0}
.jtRoomChoices,.jtRoomWait{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;align-items:start}
#lobbyPanel .jtRoomChoices .tile,#lobbyPanel .jtRoomWait .tile{display:grid;gap:8px;min-width:0;margin:0;padding:13px;border-radius:9px;background:#122334;border:1px solid #3b6478}
#lobbyPanel .jtRoomChoices .jtInviteReady{border:2px solid #f8cf54;order:-1}
.jtRoomCodeRow,.jtRoomLinkRow{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:6px;align-items:center}
#menu #jtRoomCode{width:100%;font-size:clamp(19px,4vw,29px);font-weight:900;color:#ffdb73;letter-spacing:2px;text-align:center}
#menu #jtInviteUrl{width:100%;font-size:11px;color:#b9f2ee}
#lobbyPanel .jtRoomWait button,#lobbyPanel .jtRoomChoices button{min-height:40px;padding:8px;font-size:12px}
#lobbyPanel .jtRoomWait p,#lobbyPanel #jtRoomStatus{margin:4px 0;overflow-wrap:anywhere}
#lobbyPanel #jtCopyStatus{min-height:2.7em;color:#a5dfd8}
.jtRoomProgress{height:7px;border-radius:8px;background:#233d4c;overflow:hidden}.jtRoomProgress i{display:block;height:100%;width:0;background:linear-gradient(90deg,#52ccaf,#f5ce5d);transition:width .2s}
#lobbyPanel .jtRoomInfo .jtDuelRoster{margin:0}
@media(max-width:600px) and (orientation:portrait){.jtRoomChoices,.jtRoomWait{grid-template-columns:1fr}#lobbyModal.jtRoomMode{padding:6px}#lobbyModal.jtRoomMode #lobbyPanel{padding:10px}}
@media(max-height:475px) and (orientation:landscape){#lobbyModal.jtRoomMode{padding:4px}#lobbyModal.jtRoomMode #lobbyPanel{padding:8px;max-height:96%}#lobbyModal.jtRoomMode header{margin-bottom:6px;padding-bottom:4px}#lobbyModal.jtRoomMode h2{font-size:18px}#lobbyPanel .jtRoomChoices .tile,#lobbyPanel .jtRoomWait .tile{padding:8px;gap:5px}.jtRoomIntro{display:grid;grid-template-columns:1.4fr 1fr;gap:4px 10px}.jtRoomIntro p{grid-column:1/-1;margin:0}.jtRoomIntro input,.jtRoomIntro select{margin:3px 0}.jtRoomWait .jtDuelRoster>div{padding:5px}.jtRoomWait .jtDuelRoster p{font-size:11px!important;margin:2px 0!important}#lobbyPanel .jtRoomWait button,#lobbyPanel .jtRoomChoices button{min-height:36px;font-size:11px;padding:6px}#lobbyPanel .jtRoomWait p{font-size:11px}}
</style>"""
assert h.count('</head>')==1
h=h.replace('</head>',css+'</head>').replace('online.js?v=35.1','online.js?v=36-invite')
p.write_text(h)
