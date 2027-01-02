from pathlib import Path
import json,sys
d=Path(sys.argv[1]); p=d/'index.html'; s=p.read_text()
def rep(a,b):
 global s
 assert s.count(a)==1,(a[:100],s.count(a))
 s=s.replace(a,b,1)
new=[
 dict(id='jt_vertice_artico',name='VÉRTICE ÁRTICO',cost=1000,currency='diamonds',origin='shop',c=[.71,.78,.78],suit='#d4dedc',pants='#3a454e',accent='#ff8c46',trim='#ffffff',hair='#303841',face='#b98c72',motif='vertex',group='circuito',description='Jaqueta técnica marfim, recortes laranja, bolsos e calça de grafite.',shape=[1,1.04,1.01,1.03]),
 dict(id='jt_asfalto_09',name='ASFALTO 09',cost=1000,currency='diamonds',origin='shop',c=[.16,.19,.23],suit='#20232e',pants='#303044',accent='#c4f25b',trim='#9daeb0',hair='#594137',face='#936346',motif='asphalt',group='circuito',description='Streetwear grafite, estampa topográfica verde-lima e punhos esportivos.',shape=[1,1.015,1,1.025])
]
a=s.index('const jtNewCollection=')+len('const jtNewCollection='); b=s.index(';',a)
s=s[:a]+json.dumps(new+json.loads(s[a:b]),ensure_ascii=False,separators=(',',':'))+s[b:]
thumbs=Path(__file__).with_name('jt-circuito-thumbnails.json')
if thumbs.exists():
 a=s.index('const jtNewThumbs=')+len('const jtNewThumbs=');b=s.index(';',a)
 # Data URL string contains semicolon, so use the following declaration instead.
 b=s.index(';\nconst jtNewCollection=',a)
 x=json.loads(s[a:b]);x.update(json.loads(thumbs.read_text()));s=s[:a]+json.dumps(x,separators=(',',':'))+s[b:]
needle="if(torso){fill(0,.90,1,.10,'#19252b');"
assert s.count(needle)==1
style="""if(s.group==='circuito'){
 const v=s.motif==='vertex',right=part.endsWith('direito')||part.endsWith('direita');
 const dark=v?'#3a4852':'#111820',light=v?'#eef3ef':'#424852',seam=v?'#748991':'#758178';
 function label(t,x,y,size,color=s.trim){c.font='bold '+size+'px Arial';c.fillStyle=color;c.textAlign='center';c.fillText(t,x,y)}
 function pocket(x,y,w,h){fill(x,y,w,h,dark);stroke([[x,y+h],[x,y],[x+w,y],[x+w,y+h]],seam,.012);fill(x+.024,y+.025,w-.048,.022,s.accent);fill(x+w-.05,y+.015,.022,.065,'#f2f3e4')}
 function chevron(x,y,k){c.save();c.translate(x,y);c.scale(k,k);poly([[-.48,.40],[0,-.46],[.48,.40],[.24,.40],[0,-.05],[-.24,.40]],s.accent);c.restore()}
 if(torso){
  if(v){
   fill(0,0,1,.09,dark);fill(0,.86,1,.14,dark);
   if(f===0){poly([[0,.06],[.24,.13],[.39,.46],[.25,.72],[0,.69]],dark);poly([[1,.06],[.76,.13],[.61,.46],[.75,.72],[1,.69]],dark);stroke([[.14,.18],[.30,.34],[.38,.47]],s.accent,.028);stroke([[.86,.18],[.70,.34],[.62,.47]],s.accent,.028);fill(.475,.09,.05,.79,'#44555e');fill(.49,.10,.012,.74,'#f1fbfc');pocket(.08,.66,.31,.14);pocket(.61,.66,.31,.14);chevron(.67,.26,.16);label('V-01',.68,.39,.061,dark);}
   else if(f===1){poly([[0,.12],[.22,.15],[.50,.34],[.78,.15],[1,.12],[1,.29],[.50,.55],[0,.29]],dark);chevron(.5,.56,.50);label('VÉRTICE',.5,.81,.11,dark);fill(.32,.83,.36,.018,s.accent);}
   else if(f===2||f===3){poly([[0,.12],[1,.07],[1,.35],[.30,.67],[.30,.87],[0,.87]],dark);stroke([[.17,.14],[.73,.15],[.73,.34],[.25,.60]],s.accent,.045);fill(0,.76,1,.055,light);}
  }else{
   fill(0,0,1,.09,'#3c414a');fill(0,.88,1,.12,dark);
   // Asymmetric monochrome topographic pattern cut across chest and back.
   for(let i=0;i<9;i++){let u=i*.106;stroke([[u-.30,.10],[u-.12,.24],[u-.02,.39],[u+.05,.44],[u+.20,.53],[u+.26,.78]],i%3===0?'#a4c44a':'#596849',.010);}
   if(f===0){poly([[0,.08],[.30,.08],[.69,.56],[1,.67],[1,.88],[.61,.72],[.18,.20],[0,.20]],dark);stroke([[0,.09],[.28,.09],[.70,.55],[1,.67]],s.accent,.040);label('09',.69,.34,.24,s.accent);label('JAVALI',.28,.79,.074,'#dce6da');pocket(.07,.61,.24,.10);}
   else if(f===1){fill(.18,.15,.64,.67,'#121a23');stroke([[.20,.23],[.20,.17],[.80,.17],[.80,.76],[.20,.76]],s.accent,.018);for(let i=0;i<5;i++){const o=.07*i;stroke([[.31+o,.29],[.25+o,.43],[.42+o,.54],[.38+o,.66]],s.accent,.015);}label('ASFALTO',.5,.72,.077,'#e3f6b8');label('09',.5,.41,.22,'#e3f6b8');}
   else if(f===2||f===3){fill(.09,.13,.15,.74,dark);stroke([[.22,.17],[.55,.38],[.59,.68]],s.accent,.032);}
  }
 }else if(arm){
  fill(0,.08,1,.09,v?dark:'#424852');fill(0,.17,1,.045,s.accent);
  if(v){poly([[0,.30],[1,.30],[.77,.56],[.23,.56]],dark);stroke([[.24,.40],[.76,.40]],light,.023);if(f<4)chevron(.5,.28,.23);}
  else{if(right){fill(0,.27,1,.20,dark);if(f<4)label('09',.50,.42,.20,s.accent);}else{for(let i=0;i<4;i++)stroke([[.06,.25+i*.075],[.92,.30+i*.075]],s.accent,.019);}}
  fill(0,.73,1,.07,dark);fill(0,.80,1,.045,s.accent);
  fill(0,.845,1,.155,v?'#46545d':'#191f28'); // glove and all finger UV samples
 }else if(leg){
  if(v){poly([[0,0],[.26,.07],[.31,.65],[.22,.84],[0,.84]],dark);if(f<4){pocket(.61,.16,.32,.34);poly([[.22,.51],[.80,.51],[.88,.66],[.70,.73],[.30,.73],[.12,.66]],'#556671');stroke([[.26,.54],[.74,.54]],s.accent,.025);}}
  else {if(f<4){stroke([[.12,.08],[.12,.40],[.26,.52],[.26,.79]],s.accent,.045);if(right)label('09',.66,.37,.15,s.trim);else pocket(.60,.18,.32,.31);}}
  fill(0,.82,1,.18,dark);fill(0,.88,1,.07,v?'#dbe4df':'#424852');fill(0,.962,1,.038,s.accent);
 }
 }else{
 """
rep(needle,style+needle)
rep("if(leg&&f<4&&s.motif==='bolt'){fill(.12,.15,.065,.65,s.accent);fill(.22,.15,.025,.65,s.trim)}\n }c.restore();}","if(leg&&f<4&&s.motif==='bolt'){fill(.12,.15,.065,.65,s.accent);fill(.22,.15,.025,.65,s.trim)}\n }\n }c.restore();}")
rep("['novidades','NOVIDADES'],['expedicao'","['novidades','NOVIDADES'],['circuito','CIRCUITO NOTURNO'],['expedicao'")
rep("const jtGroupName=id=>id==='expedicao'","const jtGroupName=id=>id==='circuito'?'CIRCUITO NOTURNO':id==='expedicao'")
rep("4 trajes originais • duas novas coleções","6 trajes originais • três coleções")
rep("g==='pulso'?'Identidade urbana • detalhes em neon':'Escolha","g==='pulso'?'Identidade urbana • detalhes em neon':g==='circuito'?'Vértice Ártico e Asfalto 09 • design técnico e urbano':'Escolha")
rep("EXPEDIÇÃO + PULSO","CIRCUITO NOTURNO")
p.write_text(s)
m=d/'mailbox.cjs';x=m.read_text();assert x.count("'jt_magenta_77']);")==1;m.write_text(x.replace("'jt_magenta_77']);","'jt_magenta_77','jt_vertice_artico','jt_asfalto_09']);"))
