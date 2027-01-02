from pathlib import Path
import sys
p=Path(sys.argv[1])/'index.html'
s=p.read_text()
def replace(a,b):
 global s
 assert s.count(a)==1,(a[:100],s.count(a))
 s=s.replace(a,b,1)
# Original scenery is drawn only in lobby. Keep the old pier untouched.
anchor='\nfunction saveAccounts(){}'
replace(anchor,r'''
// V36 Mirante do Farol: original coastal overlook, browser-only preference.
let jtLobbyTheme='farol';
try{if(gameStorage.getItem('jt_lobby_theme_v36')==='pier')jtLobbyTheme='pier'}catch{}
const jtLobbyThemeNames={farol:'MIRANTE DO FAROL',pier:'PIER TROPICAL'};
function jtSetLobbyTheme(value){if(!Object.hasOwn(jtLobbyThemeNames,value))return;jtLobbyTheme=value;try{gameStorage.setItem('jt_lobby_theme_v36',value)}catch{};const note=$('jtLobbyThemeName');if(note)note.textContent=jtLobbyThemeNames[value]}
const jtFarolStage=[];
(function(){
 const add=(...v)=>jtFarolStage.push(v);
 const stone=[.25,.31,.36], slate=[.32,.39,.43], edge=[.12,.19,.24], rail=[.16,.24,.29], brass=[.79,.58,.26], cyan=[.22,.80,.92];
 // Broad slate terrace, divided paving, inlaid brass lines framing the central avatar.
 add(0,-.13,-1.6,16,.24,11.2,stone);
 for(let x=-7.5;x<=7.5;x+=1.5)add(x,-.005,-1.65,.025,.015,11.1,edge);
 for(let z=-6.6;z<4;z+=1.3)add(0,-.004,z,15.9,.014,.025,edge);
 for(const x of [-1.22,1.22])add(x,.003,.05,.036,.013,5.0,brass,0,.30);
 add(0,.004,-2.45,2.46,.014,.036,brass,0,.30);
 // Coastal wall with capped stone posts and thin turquoise marker lights.
 for(const x of [-7.1,-4.7,-2.35,2.35,4.7,7.1]){
  add(x,.40,-6.6,.37,.80,.37,slate);add(x,.82,-6.6,.46,.09,.46,edge);
  add(x,.76,-6.38,.18,.06,.03,cyan,0,.85);
 }
 add(0,.22,-6.72,15.9,.43,.25,edge);
 add(0,.72,-6.72,15.9,.09,.20,rail);
 for(const x of [-7.85,7.85]){add(x,.22,-1.4,.24,.43,10.8,edge);add(x,.72,-1.4,.18,.09,10.8,rail)}
 // A real 3D lighthouse with hand-built polygonal silhouette on a headland.
 const towerX=4.7,towerZ=-11.5;
 add(towerX,-.48,towerZ,4.8,.32,4.8,[.27,.34,.31]);
 add(towerX,-.13,towerZ,2.65,.36,2.65,stone);
 function octagon(y,h,r,col,e=0){
  // Two orthogonal and two diagonal slabs make an octagonal cross-section.
  for(let i=0;i<4;i++)add(towerX,y,towerZ,r*2,h,r*.828,col,i*Math.PI/4,e)
 }
 octagon(.75,1.52,.64,[.73,.76,.71]);octagon(1.74,.46,.60,[.32,.39,.45]);
 octagon(2.64,1.34,.56,[.73,.76,.71]);octagon(3.57,.53,.80,edge);
 octagon(3.96,.36,.58,[.97,.72,.32],.82);octagon(4.23,.18,.80,rail);
 octagon(4.38,.14,.62,edge);octagon(4.5,.12,.36,edge);octagon(4.64,.19,.14,brass);
 for(let i=0;i<8;i++){const a=i*Math.PI/4;add(towerX+.56*Math.cos(a),3.98,towerZ+.56*Math.sin(a),.07,.44,.07,edge)}
 // Low, asymmetric planters (geometric grasses) stay out of avatar silhouette.
 for(const [x,z] of [[-3.7,-3.1],[3.7,-3.1],[-5.8,-4.8],[5.8,-4.8]]){
  add(x,.18,z,1.4,.34,.68,slate);add(x,.36,z,1.48,.08,.76,edge);
  for(let i=0;i<5;i++)add(x-.50+i*.25,.59+(i%2)*.08,z,.13,.45+(i%2)*.16,.13,[.24,.47+.04*(i%3),.39],i*.7,0,(i-2)*.10);
 }
 // Luminous step markers on the distant edge.
 for(const x of [-4,-2,2,4])add(x,.02,-5.6,.62,.027,.045,cyan,0,.8);
})();
const jtFarolSkySvg=`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900"><defs>
<linearGradient id="s" x2="0" y2="1"><stop stop-color="#10253e"/><stop offset=".43" stop-color="#526987"/><stop offset=".74" stop-color="#f1a979"/><stop offset="1" stop-color="#f7c597"/></linearGradient>
<linearGradient id="o" x2="0" y2="1"><stop stop-color="#5a8192"/><stop offset="1" stop-color="#123443"/></linearGradient>
<radialGradient id="g"><stop stop-color="#ffe8ba" stop-opacity=".88"/><stop offset=".2" stop-color="#ffd4a1" stop-opacity=".44"/><stop offset="1" stop-color="#fcb677" stop-opacity="0"/></radialGradient>
</defs><path fill="url(#s)" d="M0 0H1600V900H0Z"/><ellipse cx="1100" cy="355" rx="270" ry="200" fill="url(#g)"/><circle cx="1100" cy="351" r="42" fill="#ffdfab"/>
<path d="M0 368 95 312 190 350 302 275 403 337 490 304 595 363 694 321 812 393 919 333 1008 367 1111 335 1220 371 1355 284 1450 348 1600 278V490H0Z" fill="#62758b"/>
<path d="M0 411 107 376 194 399 276 341 345 358 415 413 509 383 604 442 735 420 821 452 969 409 1044 431 1148 393 1247 424 1338 381 1432 415 1600 350V540H0Z" fill="#405a70"/>
<path d="M0 459H1600V900H0Z" fill="url(#o)"/>
<path d="M0 485 142 467 283 472 386 506 463 541 367 536 301 518 172 526 0 576Z M1600 457 1450 459 1370 476 1240 510 1302 526 1412 511 1600 536Z" fill="#294b55"/>
<g fill="none" stroke="#d3c4af" stroke-opacity=".27" stroke-linecap="round"><path d="M1050 483h105m-220 16h230m-145 21h179m-205 19h113m-170 31h245m-780-61h67m122 30h114m-31 43h93"/><path d="M364 550h184m-22 36h89m583-37h95m-43 30h123"/></g>
<g fill="#efc0aa" opacity=".22"><path d="M120 145q110-22 220 0l91 7-251 7Z"/><path d="M972 168q169-25 332 3l110 8-375 3Z"/><path d="M730 234q90-15 181 0l47 8-201 3Z"/></g></svg>`;
const jtFarolBackground='center / cover no-repeat url("data:image/svg+xml,'+encodeURIComponent(jtFarolSkySvg)+'")';
function jtLobbyBackground(){return jtLobbyTheme==='farol'?jtFarolBackground:'radial-gradient(ellipse at 60% 34%,#fffaab 0%,#ffc264 6%,#ed735c 16%,#6e4b96 33%,#163e88 58%,#081a4d 100%)'}
''' +anchor)
replace("lobbyScene?'radial-gradient(ellipse at 60% 34%,#fffaab 0%,#ffc264 6%,#ed735c 16%,#6e4b96 33%,#163e88 58%,#081a4d 100%)':'#303b45'","lobbyScene?jtLobbyBackground():'#303b45'")
replace("function render(){paintWeaponArt();","let jtLobbyLastBackground='';function render(){paintWeaponArt();")
replace("cv.style.background=lobbyScene&&jtPreviewId?","const nextBackground=lobbyScene&&jtPreviewId?")
replace("lobbyScene?jtLobbyBackground():'#303b45';if(lobbyScene)","lobbyScene?jtLobbyBackground():'#303b45';if(nextBackground!==jtLobbyLastBackground){cv.style.background=nextBackground;jtLobbyLastBackground=nextBackground}if(lobbyScene)")

replace("state==='menu'&&!hasGame?lobbyStage:staticBoxes","state==='menu'&&!hasGame?(jtLobbyTheme==='farol'?jtFarolStage:lobbyStage):staticBoxes")
replace("for(const [radius,count,thickness,col] of [[.87,36,.055,[.10,.70,1]],[.68,28,.026,[.28,.88,1]],[.96,32,.022,[.10,.34,.85]]])","for(const [radius,count,thickness,col] of (!jtPreviewId&&jtLobbyTheme==='farol'?[[.89,32,.046,[.24,.92,.92]],[.98,36,.024,[.95,.66,.26]]]:[[.87,36,.055,[.10,.70,1]],[.68,28,.026,[.28,.88,1]],[.96,32,.022,[.10,.34,.85]]]))")
replace('<div id="lobbyNote"><strong>ARENA CLÁSSICA</strong><br>V36 · NOVO CONTRA SQUAD ONLINE</div>','<div id="lobbyNote"><strong id="jtLobbyThemeName">MIRANTE DO FAROL</strong><br>V36 · CENÁRIO DO LOBBY EM CONFIGURAÇÕES</div>')
replace("function paintLobby(){ jtMissionBadge();","function paintLobby(){ $('jtLobbyThemeName').textContent=jtLobbyThemeNames[jtLobbyTheme];jtMissionBadge();")
replace("case 'settings':title='CONFIGURAÇÕES';h=line('CONTROLES'","case 'settings':title='CONFIGURAÇÕES';h=line('CENÁRIO DO LOBBY','<select id=\"jtLobbyThemeUi\"><option value=\"farol\">Mirante do Farol</option><option value=\"pier\">Pier Tropical (original)</option></select>')+line('CONTROLES'")
replace("if(page==='settings'){initMusicSettings();","if(page==='settings'){initMusicSettings();$('jtLobbyThemeUi').value=jtLobbyTheme;$('jtLobbyThemeUi').onchange=e=>jtSetLobbyTheme(e.target.value);")
p.write_text(s)
