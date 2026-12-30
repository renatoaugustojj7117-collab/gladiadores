'use strict';
const fs=require('node:fs'),assert=require('node:assert/strict'),{chromium}=require('playwright');
(async()=>{
 const browser=await chromium.launch({headless:true,args:['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 try{
 const page=await browser.newPage({viewport:{width:1280,height:720}}),errors=[];
 page.on('pageerror',e=>errors.push(e.message));
 const html=fs.readFileSync('v35-online/index.html','utf8'),online=fs.readFileSync('v35-online/online.js','utf8');
 await page.setContent(html.replace(/<script\s+src=["'](?:\.\/)?online\.js[^"']*["']><\/script>/i,()=>'<script>'+online.replace(/<\/script/gi,'<\\/script')+'</script>'),{waitUntil:'domcontentloaded'});
 await page.waitForFunction(()=>document.getElementById('loadingScreen').hidden,{timeout:20000});
 const result=await page.evaluate(()=>{beginMatch();const items=[];for(let i=3;i<weapons.length;i++){roundCash=500;roundOwned[i]=false;shieldLeft=15;jtBuyWeapon(i);const p=gunPose(player,false);items.push({id:i,name:weapons[i].name,selected:weapon===i,owned:roundOwned[i],ammo:ammo[i],finite:p.muzzle.every(Number.isFinite)});}return {items,hasGame,slots:weapons.length,loading:document.getElementById('loadingScreen').hidden};});
 assert.equal(result.slots,8);assert.equal(result.hasGame,true);assert(result.loading);assert.equal(result.items.length,5);assert(result.items.every(x=>x.selected&&x.owned&&x.finite&&x.ammo>0));await page.waitForTimeout(500);assert.deepEqual(errors,[]);console.log('PASS: browser loading, local match, all new shop weapons and muzzle geometry',result.items);
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
