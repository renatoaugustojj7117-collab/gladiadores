'use strict';
const fs=require('node:fs'),assert=require('node:assert/strict'),vm=require('node:vm');
const p='v35-online/index.html';let html=fs.readFileSync(p,'utf8');
const code=`(()=>{
 const panel=document.createElement('button');
 panel.id='jt-performance-meter';panel.type='button';
 panel.setAttribute('aria-label','Mostrar ou ocultar diagnóstico de desempenho');
 Object.assign(panel.style,{position:'fixed',top:'max(4px, env(safe-area-inset-top))',left:'50%',transform:'translateX(-50%)',zIndex:'9999',background:'#101820dd',color:'#fff',font:'11px system-ui',padding:'3px 8px',border:'1px solid #ffffff40',borderRadius:'8px',touchAction:'manipulation'});
 let show=true,frames=0,start=performance.now(),fps=0;
 function paint(){panel.textContent=show?('FPS '+fps+' · '+(navigator.onLine?'Rede ativa':'Sem rede')):'Desempenho';}
 panel.addEventListener('click',()=>{show=!show;paint();});
 function tick(now){frames++;if(now-start>=1000){fps=Math.round(frames*1000/(now-start));frames=0;start=now;paint();}requestAnimationFrame(tick);}
 document.addEventListener('visibilitychange',()=>{frames=0;start=performance.now();});
 window.addEventListener('online',paint);window.addEventListener('offline',paint);
 document.body.appendChild(panel);paint();requestAnimationFrame(tick);
})();`;
assert(!html.includes('jt-performance-meter'));assert.equal((html.match(/<\/body>/gi)||[]).length,1);
new vm.Script(code);html=html.replace(/<\/body>/i,'<script>'+code+'</script></body>');fs.writeFileSync(p,html);
console.log('PASS: performance meter injected and syntax checked');
