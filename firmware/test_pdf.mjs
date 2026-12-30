// Node 22+ with @napi-rs/canvas installed in the test environment.
import { createRequire } from 'node:module';
import { readFileSync } from 'node:fs';
import { runInNewContext } from 'node:vm';
import assert from 'node:assert/strict';
const {DOMMatrix,ImageData,Path2D,createCanvas}=createRequire(import.meta.url)('@napi-rs/canvas');
Object.assign(globalThis,{DOMMatrix,ImageData,Path2D});
const lib=await import('./vendor/pdf.mjs');
const task=lib.getDocument({data:new Uint8Array(readFileSync('../hardware/Fit.pdf')),useWasm:false,useSystemFonts:true});
const pdf=await task.promise;
const page=await pdf.getPage(1), viewport=page.getViewport({scale:0.6});
const canvas=createCanvas(Math.ceil(viewport.width),Math.ceil(viewport.height));
await page.render({canvasContext:canvas.getContext('2d'),viewport}).promise;
const ctx=createCanvas(80,56).getContext('2d');
ctx.drawImage(canvas,0,0,80,56);
const data=ctx.getImageData(0,0,80,56).data;
const script=readFileSync('Preview.html','utf8').split('<script>')[1].split('</script>')[0];
const result=runInNewContext(script.slice(script.indexOf('const rows'),script.indexOf('let s,seq'))+
 readFileSync('studio.js','utf8')+'\nplanImage(data,80,56,{gain:1,budget:80,dither:true,lift:false})',
 {data});
assert(result.ink>0 && result.ink<=80 && result.actions.length>=result.ink);
console.log('Fit.pdf rendered and converted',result.ink,'ink marks');
await task.destroy();
