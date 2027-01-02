from pathlib import Path
import sys
root=Path(sys.argv[1]);client=root/'online.js';host=root/'server.cjs';index=root/'index.html'
def rep(s,a,b):
 assert s.count(a)==1,(s.count(a),a[:100])
 return s.replace(a,b,1)
s=client.read_text()
s=rep(s,"function api(path,body={},timeout=15000){","function api(path,body={},timeout=15000,netProbe=null){")
s=rep(s,"if(!jtWs||jtWs.readyState!==WebSocket.OPEN)return httpApi(path,body,timeout);\n  return new Promise", "if(!jtWs||jtWs.readyState!==WebSocket.OPEN){if(netProbe)netProbe.transport='HTTP';return httpApi(path,body,timeout);}\n  if(netProbe)netProbe.transport='WS';\n  return new Promise")
# Pure bounded calculation, independent of server rules.
anchor="function jtConnected(){return performance.now()-lastOK<1250&&pending.length<24;}"
net="""// Local room diagnostic, sampled only from the existing room polls. No additional requests.
let jtNetSamples=[],jtNetTransport='',jtNetSampleAt=-Infinity,jtNetFailAt=-Infinity,jtNetPaintAt=-Infinity;
function jtNetReset(){jtNetSamples=[];jtNetTransport='';jtNetSampleAt=-Infinity;jtNetFailAt=-Infinity;jtNetPaintAt=-Infinity}
function jtNetRecord(rtt,transport,now){
 if(!Number.isFinite(rtt)||rtt<0||!['WS','HTTP'].includes(transport))return;
 if(transport!==jtNetTransport){jtNetTransport=transport;jtNetSamples=[];jtNetSampleAt=-Infinity;}
 if(now-jtNetSampleAt<150)return;
 jtNetSampleAt=now;jtNetSamples.push({rtt,at:now});if(jtNetSamples.length>12)jtNetSamples.shift();
}
function jtNetReading(now,ok,failed,transport,samples){
 const recent=samples.filter(x=>now-x.at<=8000).map(x=>x.rtt).sort((a,b)=>a-b),n=recent.length;
 const median=n?Math.round((recent[Math.floor((n-1)/2)]+recent[Math.floor(n/2)])/2):null;
 const variation=n>=4?Math.round(recent[Math.ceil((n-1)*.9)]-recent[Math.floor((n-1)*.1)]):null;
 const stale=now-ok>1250,interrupt=failed>ok,unstable=now-failed<4000||(variation!==null&&variation>=60);
 let status,short,color;
 if(stale){status='SEM RESPOSTA';short=status;color='#ff8b85'}
 else if(interrupt){status='RECONECTANDO';short=status;color='#ffb277'}
 else if(unstable){status='INSTÁVEL';short=status;color='#ffb277'}
 else if(n<4){status='MEDINDO CONEXÃO';short='MEDINDO';color='#a7dbea'}
 else if(median<100){status='BOA LATÊNCIA';short='BOA';color='#9eea83'}
 else if(median<200){status='LATÊNCIA MODERADA';short='MODERADA';color='#ffd34c'}
 else {status='ALTA LATÊNCIA';short='ALTA LATÊNCIA';color='#ff8b85'}
 return {n,median,variation,stale,interrupt,status,short,color,transport};
}
function jtNetText(el,value){if(el&&el.textContent!==value)el.textContent=value}
function jtNetColor(el,value){if(el&&el.dataset.netColor!==value){el.style.color=value;el.dataset.netColor=value}}
function jtConnectionPaint(force=false){
 if(!session)return;
 const now=performance.now();if(!force&&now-jtNetPaintAt<200)return;jtNetPaintAt=now;
 const q=jtNetReading(now,lastOK,jtNetFailAt,jtNetTransport,jtNetSamples),lost=q.stale||q.interrupt;
 const hud=$('jtPing');if(hud){const value=lost?q.short:(q.median===null?'':q.median+' ms | ')+q.short+(q.transport?' · '+q.transport:'');jtNetText(hud,value);jtNetColor(hud,q.color)}
 const panel=$('jtNetCheck');if(!panel||!panel.isConnected||online())return;
 const label=$('jtNetStatus');jtNetText(label,q.status);jtNetColor(label,q.color);jtNetText($('jtNetMedian'),lost||q.median===null?'—':q.median+' ms');
 jtNetText($('jtNetVariation'),lost||q.variation===null?'—':q.variation+' ms');
 jtNetText($('jtNetTransport'),lost?(q.transport?'Último: '+q.transport:'—'):(q.transport||'—'));
 jtNetText($('jtNetCount'),q.n+'/12 amostras recentes');
}
function jtConnectionHud(el){jtConnectionPaint()}
"""
s=rep(s,anchor,net+anchor)
# Waiting panel under the invitation, so the roster/join button are not replaced or moved.
s=rep(s,'Envie o link; seu amigo entra com a própria conta.</p></div><div class="tile jtRoomInfo">','''Envie o link; seu amigo entra com a própria conta.</p><section id="jtNetCheck" class="jtNetCheck" aria-label="Sua conexão com o servidor"><div class="jtNetHead"><b>CONEXÃO NESTE DISPOSITIVO</b><strong id="jtNetStatus" role="status">MEDINDO CONEXÃO</strong></div><div class="jtNetMetrics"><div><small>PING AO SERVIDOR</small><b id="jtNetMedian">—</b></div><div title="Diferença entre as amostras recentes de ping"><small>VARIAÇÃO</small><b id="jtNetVariation">—</b></div><div><small>TRANSPORTE</small><b id="jtNetTransport">—</b></div></div><small id="jtNetCount">0/12 amostras recentes</small><p>Seu amigo vê a medição da própria internet.</p></section></div><div class="tile jtRoomInfo">''')
s=rep(s,"if(lastLobby){duelRoster(lastLobby);jtRoomProgress(lastLobby)}jtRoomScroll()}","if(lastLobby){duelRoster(lastLobby);jtRoomProgress(lastLobby)}jtConnectionPaint(true);jtRoomScroll()}")
s=rep(s,"lastLobby=s;inFlight=0;ping=0;jtReceiptReset();","lastLobby=s;inFlight=0;ping=0;jtNetReset();jtReceiptReset();")
s=rep(s,"session=null;inFlight=0;jtWsClose(false);","session=null;inFlight=0;jtNetReset();jtWsClose(false);")
# Poll anchor retained for the existing transport-priority patch (no change to lane limits).
s=rep(s,"if(!online()&&(inFlight||performance.now()-lastWaitPoll<350))return;","if(!online())jtConnectionPaint();if(!online()&&(inFlight||performance.now()-lastWaitPoll<350))return;")
s=rep(s,"const started=performance.now(),id=++poseSeq;try{","const started=performance.now(),id=++poseSeq;const netProbe={transport:'HTTP'};try{")
s=rep(s,"const s=await api('room/poll',{...active,round:roundId,poseSeq:id,pose,actions:pending.slice(0,40)},3000);","const s=await api('room/poll',{...active,round:roundId,poseSeq:id,pose,actions:pending.slice(0,40)},3000,netProbe);")
s=rep(s,"lastOK=performance.now();errors=0;const el=$('jtPing');","lastOK=performance.now();errors=0;jtNetRecord(rtt,netProbe.transport,lastOK);jtConnectionPaint();const el=$('jtPing');")
s=rep(s,"el.textContent='PING '+Math.round(ping)+' ms';el.style.color=ping<100?'#9eea83':ping<200?'#ffd34c':'#ff7777'","jtConnectionHud(el)")
s=rep(s,"catch(e){if(session===active){errors++;if(e.message==='Sala encerrada ou código inválido.')","catch(e){if(session===active){errors++;jtNetFailAt=performance.now();jtConnectionPaint(true);if(e.message==='Sala encerrada ou código inválido.')")
s=rep(s,"if(el){el.textContent='RECONECTANDO';el.style.color='#ff7777'}else status('Reconectando à sala… mantenha esta tela aberta. Se a conexão voltar, você continuará na mesma sala.')","if(!el)status('Reconectando à sala… mantenha esta tela aberta. Se a conexão voltar, você continuará na mesma sala.')")
s=rep(s,"el.textContent='PING —';let shot=","el.textContent='PING —';jtConnectionPaint(true);let shot=")
client.write_text(s)
# Keep the existing runtime X1 priority/animation patches, updating only changed exact anchors.
s=host.read_text()
s=rep(s,'["const started=performance.now(),id=++poseSeq;try{","const started=performance.now(),id=++poseSeq;let dispatched=false;try{"]','["const started=performance.now(),id=++poseSeq;const netProbe={transport:\'HTTP\'};try{","const started=performance.now(),id=++poseSeq;const netProbe={transport:\'HTTP\'};let dispatched=false;try{"]')
s=rep(s,"actions:pending.slice(0,40)},3000);\",\"const batch=pending.slice(0,40);","actions:pending.slice(0,40)},3000,netProbe);\",\"const batch=pending.slice(0,40);")
s=rep(s,"actions:batch},3000);\"]","actions:batch},3000,netProbe);\"]")
start=s.index(',["const oldUpdate=update;","function jtConnectionHud(el){')
end=s.index('])online=jtPatchAll(online,a,c);',start)
s=s[:start]+s[end:]
host.write_text(s)
s=index.read_text()
css='''<style id="jtNetCheckStyles">
#jtNetCheck{display:grid;gap:6px;background:#102a37;border:1px solid #407284;border-radius:7px;padding:8px;color:#d5e6ed;min-width:0}
.jtNetHead{display:flex;flex-wrap:wrap;justify-content:space-between;gap:4px;font-size:10px}
#jtNetStatus{color:#a7dbea;font-size:10px}
.jtNetMetrics{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:5px}
.jtNetMetrics>div{background:#142f40;border-radius:4px;padding:5px;display:grid;gap:2px;min-width:0}
.jtNetMetrics small,#jtNetCount{font-size:9px;color:#aac1d0;overflow-wrap:anywhere}.jtNetMetrics b{font-size:13px;overflow-wrap:anywhere}
#jtNetCheck p{font-size:10px!important;line-height:1.3;margin:0!important;color:#acc4cf}
@media(max-height:475px) and (orientation:landscape){#jtNetCheck{gap:3px;padding:5px}.jtNetMetrics>div{padding:3px}.jtNetMetrics b{font-size:11px}}
</style>'''
s=rep(s,'</style></head><body><div id="loadingScreen"', '</style>'+css+'</head><body><div id="loadingScreen"')
index.write_text(s)
