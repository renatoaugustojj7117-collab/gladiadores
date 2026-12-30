'use strict';
const fs=require('node:fs'),assert=require('node:assert/strict'),vm=require('node:vm');
const f='v35-online/index.html';let s=fs.readFileSync(f,'utf8');
assert.equal(s.split('let jtValeMarks=[];').length,2);
assert.equal(s.split('function resetRound(){jtValeMarks=[];').length,2);
s=s.replace('let jtValeMarks=[];','').replace('function resetRound(){jtValeMarks=[];','var jtValeMarks;\nfunction resetRound(){jtValeMarks=[];');
assert(s.indexOf('var jtValeMarks;')<s.indexOf('resetRound();state='));
for(const m of s.matchAll(/<script(?:\s[^>]*)?>([\s\S]*?)<\/script>/gi))if(m[1].trim())new vm.Script(m[1]);
fs.writeFileSync(f,s);console.log('PASS: startup impact state initialized by resetRound');