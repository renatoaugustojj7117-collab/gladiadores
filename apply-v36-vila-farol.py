from pathlib import Path
import sys
p=Path(sys.argv[1]);s=p.read_text()
def rep(a,b):
 global s
 assert s.count(a)==1,(a[:120],s.count(a))
 s=s.replace(a,b)
rep("neon:'Cidade Neon',rotate:'Rotação automática'", "neon:'Cidade Neon',vila:'Vila do Farol',rotate:'Rotação automática'")
rep("const jtSquadRotation=['station','terminal','neon'];","const jtSquadRotation=['station','terminal','neon','vila'];")
rep("else if(map==='terminal')jtTerminalArena();else jtSquadArena();","else if(map==='terminal')jtTerminalArena();else if(map==='vila')jtVilaArena();else jtSquadArena();")
rep("k==='neon'?' · NOVO':''","k==='vila'?' · NOVO':''")
rep("const neon=jtSquadMapChoice==='neon',rotation=jtSquadMapChoice==='rotate';", "const neon=jtSquadMapChoice==='neon',vila=jtSquadMapChoice==='vila',rotation=jtSquadMapChoice==='rotate';")
rep("  if(neon){const X=x=>52+x*2", """  if(vila){const X=x=>52+x*2,Z=z=>36-z*1.27;const b=(x,z,w,d,col)=>rect(X(x-w/2),Z(z+d/2),w*2,d*1.27,col);
   rect(16,7,72,58,'#718154');b(0,0,6.4,46,'#777d7a');b(0,0,34,4.4,'#b7aa87');
   for(const side of [-1,1]){const hx=side*8,hz=side*6;
    b(hx,hz,6,8,'#e4c59a');b(hx,hz,5.2,7.2,'#7f8870');b(hx,hz+4,2.7,.65,'#b2a47b');b(hx,hz-4,2.7,.65,'#b2a47b');
    b(-side*10,side*10,4.4,3.2,'#9e8050');b(side*4.5,side*5,1.7,2.4,'#d0bd9b');b(-side*13,side*2,1.3,3.5,'#b1a07d');}
   b(0,0,2.8,2.8,'#f4e1bf');b(0,0,1.65,1.65,'#b85e47');
   rect(20,7,64,6,'#188dcb');rect(20,59,64,6,'#e97c41');
  }else if(neon){const X=x=>52+x*2""")
rep("Alterna Estação Javali, Terminal Marítimo e Cidade Neon a cada nova partida.", "Alterna Estação Javali, Terminal Marítimo, Cidade Neon e Vila do Farol a cada nova partida.")
rep(":neon?'NOVO · Distrito urbano",":vila?'NOVO · Vila costeira, farol central, duas casas atravessáveis, janelas abertas, praça e caminhos laterais.':neon?'Distrito urbano")
rep("'Cidade Neon','Arena de Ferro'].includes", "'Cidade Neon','Arena de Ferro','Vila do Farol'].includes")
rep("Cidade Neon NOVO · Terminal Marítimo · Estação Javali · 7 bots · 4 vitórias","Vila do Farol NOVO · 4 mapas · 7 bots · 4 vitórias")
rep("for(let b of solid.slice(4)){mx.fillStyle=", "for(let b of solid.slice(4)){if(jtSquadActive&&jtSquadMapActive==='vila'&&b.y>=1.65)continue;mx.fillStyle=")
rep("function jtSquadArena(){", """// Vila do Farol — an original coastal hamlet. All gameplay collision is symmetric under 180° rotation.
function jtVilaArena(){
 staticBoxes=[];solid=[];
 const grass=[.40,.51,.28],grass2=[.48,.56,.31],sand=[.73,.65,.47],road=[.43,.45,.44],stone=[.64,.60,.52],cream=[.86,.79,.62],teal=[.29,.58,.59],ochre=[.83,.62,.37],roof=[.63,.27,.16],roofDark=[.43,.19,.12],wood=[.48,.34,.20],white=[.89,.87,.78],leaf=[.23,.46,.23],leafLight=[.38,.57,.28],ocean=[.11,.45,.61],blue=[.17,.55,.81],red=[.88,.40,.22],dark=[.20,.24,.24];
 const mark=(m)=>jtMatCache.set(staticBoxes[staticBoxes.length-1],m);
 const surf=(x,y,z,w,h,d,c,m=0,r=0,e=0)=>{deco(x,y,z,w,h,d,c,r,e);mark(m)};
 const wall=(x,z,w,d,h,c,y=0,m=8)=>{block(x,z,w,d,h,c,y);mark(m)};
 // A flat playable surface, with textured sand paths and paved street over a grass-coloured base.
 surf(0,-.54,0,95,.2,98,ocean,0,0,.22);
 surf(0,-.17,0,36,.34,48,grass,7);
 surf(0,.012,0,6.4,.024,46.2,road,7);
 surf(0,.018,0,34,.036,4.4,sand,7);
 for(const side of [-1,1]){
  surf(side*3.65,.02,0,.90,.04,46.2,sand,7);
  for(let i=0;i<6;i++){surf(side*(12.6+(i%2)*2.25),.006,side*(-18+i*6.6),3.0,.012,2.2,grass2,7);}
  for(let i=0;i<8;i++)surf(side*.24,.035,-19.7+i*5.6,.065,.01,1.55,white,0);
  surf(side*8,.026,side*6,6.9,.052,8.9,sand,7);
  surf(-side*10,.023,side*10,6.0,.046,4.9,sand,7);
  surf(0,.045,side*20.6,27,.025,.30,side<0?blue:red,0,0,.16);
  for(const x of [-9,-3,0,3,9])surf(x,.055,side*18.85,1.55,.02,.14,side<0?blue:red);
 }
 // Low seawalls retain the view of scenery beyond the arena. Four boundary colliders first for the minimap.
 for(const side of [-1,1]){wall(side*17.5,0,.5,48,1.30,stone,0,5);surf(side*17.5,1.34,0,.65,.08,48,white,8)}
 for(const side of [-1,1]){wall(0,side*23.5,35,.5,1.65,stone,0,5);surf(0,1.69,side*23.5,35,.08,.66,white,8)}
 function house(cx,cz,c){
  const w=6,d=8,t=.30,h=3.15,door=2.7,window=2.4,openingTop=2.25,sill=.94,roofRise=1.35;
  // Front and back doorways: two side jambs and a header. True collision, not a painted door.
  for(const sign of [-1,1]){
   const z=cz+sign*(d/2-t/2),section=(w-door)/2;
   for(const k of [-1,1])wall(cx+k*(door/2+section/2),z,section,t,h,c);
   wall(cx,z,door,t,h-openingTop,c,openingTop);
   for(const k of [-1,1])surf(cx+k*(door/2+.045),1.12,z,.12,2.25,t+.22,wood,4);
   surf(cx,openingTop+.06,z,door+.18,.15,t+.22,wood,4);
   // Side window openings: physical wall segments, sill and header, empty aperture.
   const x=cx+sign*(w/2-t/2),seg=(d-window)/2;
   for(const k of [-1,1])wall(x,cz+k*(window/2+seg/2),t,seg,h,c);
   wall(x,cz,t,window,sill,c);wall(x,cz,t,window,h-openingTop,c,openingTop);
   surf(x,sill+.025,cz,t+.24,.10,window+.16,white,4);
   surf(x,openingTop-.015,cz,t+.22,.12,window+.16,wood,4);
   for(const k of [-1,1])surf(x,(openingTop+sill)/2,cz+k*(window/2+.035),t+.22,openingTop-sill,.15,wood,4);
   // stone skirt stops at actual door; no phantom collision volume in the opening
   for(const k of [-1,1])surf(cx+k*(door/2+section/2),.23,z,section,.46,t+.025,stone,5);
  }
  // Low wooden floor drawn on the flat physics plane, and an actual overhead ceiling.
  surf(cx,.036,cz,w-.28,.026,d-.26,[.67,.49,.29],4);
  wall(cx,cz,w+.12,d+.12,.18,white,h,4);
  // Two sloping, tiled roof halves and stepped gable ends. Roof trim is above jumping height.
  const half=d/2+.38,rise=roofRise*half/(d/2),slope=Math.atan2(rise,half),len=Math.hypot(half,rise);
  for(const sign of [-1,1]){
   const z=cz+sign*half/2,y=h+.22+rise/2;
   staticBoxes.push([cx,y,z,w+.65,.17,len,roof,0,0,sign*slope]);mark(5);
   surf(cx,h+.22,cz+sign*half,w+.72,.14,.16,roofDark,4);
   for(let k=1;k<4;k++){const zr=cz+sign*half*k/4,yr=h+.22+rise*(1-k/4)+.12;
    staticBoxes.push([cx,yr,zr,w+.61,.06,.075,roofDark,0,0,sign*slope]);mark(4);}
  }
  for(const sign of [-1,1])for(let k=0;k<5;k++){
   const span=d*(1-k/5),y=h+.18+roofRise*(k+.5)/5;
   surf(cx+sign*(w/2-.12),y,cz,.28,roofRise/5+.015,span,c,8);
  }
  surf(cx,h+.28+rise,cz,w+.71,.14,.21,roofDark,4);
  // One interior crate for cover, offset in x outside the straight doorway axis.
  wall(cx+Math.sign(cx)*1.95,cz,1.15,1.35,.95,wood,0,4);
  surf(cx+Math.sign(cx)*1.95,.98,cz,1.22,.06,1.42,wood,4);
 }
 for(const side of [-1,1]){
  house(side*8,side*6,side<0?teal:ochre);
  // Open-sided market shelter, four narrow posts and a low counter facing the square.
  const x=-side*10,z=side*10;
  wall(x,z+side*.75,4.4,.65,1.08,stone,0,5);
  surf(x,1.14,z+side*.75,4.55,.12,.84,wood,4);
  for(const a of [-1,1])for(const b of [-1,1])wall(x+a*2.05,z+b*1.7,.20,.20,2.65,wood,0,4);
  surf(x,2.75,z,4.85,.20,4.10,side<0?teal:ochre,5);
  for(const k of [-1,0,1])surf(x+k*1.5,2.88,z,.66,.065,4.0,white,8);
  wall(side*4.5,side*5,1.7,2.4,1.0,stone,0,5);surf(side*4.5,1.06,side*5,1.80,.12,2.5,cream,8);
  wall(-side*13,side*2,1.3,3.5,.92,stone,0,5);surf(-side*13,.98,side*2,1.4,.12,3.6,cream,8);
 }
 // Square masonry lighthouse landmark. All visible lower geometry uses matching solid collision.
 wall(0,0,2.8,2.8,6.9,cream,0,8);
 for(const y of [1.7,4.45])surf(0,y,0,2.86,.48,2.86,roof,8);
 surf(0,6.96,0,3.30,.16,3.30,stone,5);surf(0,7.20,0,3.2,.3,3.2,roofDark,4);
 surf(0,7.96,0,2.1,1.20,2.1,[.35,.65,.70],0,0,.20);
 for(const a of [-1,1])for(const b of [-1,1])surf(a*1.07,7.95,b*1.07,.16,1.4,.16,dark,6);
 surf(0,8.65,0,2.45,.20,2.45,roof,8);
 surf(0,8.86,0,1.68,.30,1.68,roofDark,5);
 surf(0,9.05,0,.70,.18,.70,roofDark,5);
 for(const side of [-1,1]){
  surf(0,.95,side*1.425,1.04,1.90,.055,wood,4);
  // Distant landscaped shoreline and palms, outside the playable bounds; no gameplay collision.
  surf(side*26,-.30,side*13,15,.50,36,sand,7);
  surf(side*29,-.04,side*14,12,.15,29,grass2,7);
  for(let k=0;k<3;k++){
   const x=side*(23.8+(k%2)*3),z=side*(-9+k*12),ht=3.8+(k%2)*.8;
   surf(x,ht/2,z,.34,ht,.34,wood,4);
   for(let n=0;n<5;n++){const q=n*2*Math.PI/5;
    staticBoxes.push([x+Math.sin(q)*1.1,ht+.13,z+Math.cos(q)*1.1,.64,.18,2.5,n%2?leaf:leafLight,q,0,-.20]);mark(0);}
   surf(x,ht+.15,z,.8,.36,.8,leaf,0);
  }
 }
 jtSquadTerrain=solid.slice();
}

function jtSquadArena(){""")
p.write_text(s)
