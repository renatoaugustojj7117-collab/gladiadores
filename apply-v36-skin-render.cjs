'use strict';
// Experimental guard against black silhouettes; does not replace skin assets or account data.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const pairs=[["gl_FragColor=vec4(col.rgb*shade,1.);","gl_FragColor=vec4((col.rgb*.88+vec3(.045,.052,.065))*shade,1.);"],["const tex=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,tex);gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL,false);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,modelImage);","const tex=gl.createTexture();gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,tex);gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL,false);gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,false);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,modelImage);"],["if(!modelGPU)initModelGPU();let m=modelGPU;","if(!modelGPU){try{initModelGPU();}catch(error){console.warn('JT skin GPU fallback',error);jtRestore();return false;}}let m=modelGPU;"]];
function patch(src){for(const [old,next] of pairs){if(src.includes(next))continue;if(src.split(old).length!==2)throw Error("Unexpected skin renderer base: "+old.slice(0,80));src=src.replace(old,next);}return src;}
const sample=pairs.map(p=>p[0]).join('\n');assert.equal(patch(patch(sample)),patch(sample));assert.throws(()=>patch('unexpected base'));
for(const shade of [.83,1])for(const c of [0,.1,.5,1]){const v=(c*.88+.045)*shade;assert(v>0&&v<=1);}
console.log('Skin render guard checks passed');
if(process.argv.includes('--apply')){const file=path.join(__dirname,'v35-online','index.html');const source=fs.readFileSync(file,'utf8');fs.writeFileSync(file,patch(source));console.log('Patched '+file);}
