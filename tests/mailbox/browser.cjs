'use strict';
const {chromium}=require('playwright-core');
const lambdaChrome=require('@sparticuz/chromium').default;
const assert=require('node:assert/strict');
const assertText=async(p,sel,txt)=>await p.locator(sel).filter({hasText:txt}).waitFor({timeout:20000});
const URL='http://127.0.0.1:18981/';
async function open(browser,opts,name){
 const ctx=await browser.newContext(opts);const p=await ctx.newPage();p.on('pageerror',e=>console.log('PAGE ERROR',e.message));await p.goto(URL,{waitUntil:'domcontentloaded',timeout:30000});await p.locator('#accName').fill(name);await p.locator('#accPass').fill('SyntheticTest123');await p.locator('#accLogin').click();await p.locator('#accountGate').waitFor({state:'hidden',timeout:20000});await p.locator('#loadingScreen').waitFor({state:'hidden',timeout:20000});return {ctx,p};
}
(async()=>{
 const browser=await chromium.launch({executablePath:await lambdaChrome.executablePath(),headless:true,args:[...lambdaChrome.args,'--no-sandbox','--disable-dev-shm-usage','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--disable-gpu-sandbox']});
 try{
 const a=await open(browser,{viewport:{width:1280,height:720}},'MailOwner');
 await a.p.locator('#jtMailboxBtn').click();await a.p.locator('#jtMailAdmin').waitFor();await a.p.locator('#jtMailAdmin summary').click();
 await a.p.locator('#jtGiftRecipient').fill('3');await a.p.locator('#jtGiftTitle').fill('Recompensa de teste');await a.p.locator('#jtGiftMessage').fill('Teste isolado — presente recebido pelo correio.');await a.p.locator('#jtGiftDiamonds').fill('500');await a.p.locator('#jtGiftGold').fill('200');await a.p.locator('#jtGiftSkin').selectOption('ninja_sabio');
 await a.p.locator('#jtGiftVerify').click();await assertText(a.p,'#jtGiftStatus','MailOther');assert.equal(await a.p.locator('#jtGiftSend').isDisabled(),false);await a.p.waitForTimeout(2800);await a.p.screenshot({path:'/tmp/mail-admin-test.png'});await a.p.locator('#jtGiftSend').click();await assertText(a.p,'#jtGiftStatus','Presente enviado');
 const b=await open(browser,{viewport:{width:844,height:390},isMobile:true,hasTouch:true,deviceScaleFactor:1},'MailOther');
 const before=await b.p.evaluate(()=>({gold:profile.gold,diamonds:profile.diamonds,owned:profile.owned.slice()}));
 await b.p.locator('#jtMailboxBtn').click();await assertText(b.p,'.jtMailCard h3','Recompensa de teste');assert.equal(await b.p.locator('#jtMailAdmin').count(),0);
 const card=b.p.locator('.jtMailCard').filter({hasText:'Recompensa de teste'});await b.p.waitForTimeout(2900);await b.p.screenshot({path:'/tmp/mail-inbox-test.png'});await card.getByRole('button',{name:'COLETAR',exact:true}).click();await assertText(b.p,'#jtMailNotice','coletado');await assertText(b.p,'.jtMailCard.jtMailCollected h3','Recompensa de teste');
 const after=await b.p.evaluate(()=>({gold:profile.gold,diamonds:profile.diamonds,owned:profile.owned.slice()}));assert.equal(after.gold-before.gold,200);assert.equal(after.diamonds-before.diamonds,500);assert.ok(after.owned.includes('ninja_sabio'));await b.p.screenshot({path:'/tmp/mail-claimed-test.png'});
 await b.p.reload({waitUntil:'domcontentloaded'});await b.p.locator('#loadingScreen').waitFor({state:'hidden',timeout:20000});await b.p.locator('#accountGate').waitFor({state:'hidden',timeout:20000});
 const persisted=await b.p.evaluate(()=>({gold:profile.gold,diamonds:profile.diamonds,owned:profile.owned.slice()}));assert.equal(persisted.gold,after.gold);assert.equal(persisted.diamonds,after.diamonds);assert.ok(persisted.owned.includes('ninja_sabio'));await b.p.locator('[data-page="vault"]').first().click();await assertText(b.p,'#panelBody','Sábio Dourado');
 const fresh=await open(browser,{viewport:{width:390,height:844},isMobile:true,hasTouch:true,deviceScaleFactor:1},'MailOther');const newDevice=await fresh.p.evaluate(()=>({diamonds:profile.diamonds,gold:profile.gold,owned:profile.owned}));assert.equal(newDevice.diamonds,after.diamonds);assert.equal(newDevice.gold,after.gold);assert.ok(newDevice.owned.includes('ninja_sabio'));await fresh.p.locator('#jtMailboxBtn').click();await assertText(fresh.p,'.jtMailCard.jtMailCollected h3','Recompensa de teste');await fresh.p.screenshot({path:'/tmp/mail-portrait-test.png'});
 console.log('PASS browser: owner verifies ID and sends; touch player receives, claims, earns Dimas/gold/skin once, reload persists and Cofre contains skin.');
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
