import {readFileSync,writeFileSync,mkdirSync,readdirSync} from 'node:fs';
import path from 'node:path';
const assets={};const mime={'.html':'text/html; charset=utf-8','.css':'text/css; charset=utf-8','.js':'text/javascript; charset=utf-8','.png':'image/png','.webp':'image/webp','.svg':'image/svg+xml','.woff2':'font/woff2','.woff':'font/woff','.ttf':'font/ttf'};
function walk(dir){for(const e of readdirSync(dir,{withFileTypes:true})){const file=path.join(dir,e.name);if(e.isDirectory())walk(file);else assets['/'+path.relative('public',file).split(path.sep).join('/')]=[mime[path.extname(file)]||'application/octet-stream',readFileSync(file).toString('base64')]}}
walk('public');
const hosting=JSON.parse(readFileSync('.openai/hosting.json'));delete hosting.static;writeFileSync('.openai/hosting.json',JSON.stringify(hosting,null,2)+'\n');
const code=readFileSync('analytics.mjs','utf8')+'\nconst ASSETS='+JSON.stringify(assets)+';\nconst FIXTURE='+JSON.stringify(readFileSync('source/fixture.json.gz').toString('base64'))+';\nconst FIXTURE_SHA='+JSON.stringify(readFileSync('source/fixture.sha256','utf8').trim())+';\n'+readFileSync('worker.mjs','utf8');
mkdirSync('dist/server',{recursive:true});mkdirSync('dist/.openai',{recursive:true});writeFileSync('dist/server/index.js',code);writeFileSync('dist/.openai/hosting.json',JSON.stringify(hosting,null,2));console.log('Worker built:',Buffer.byteLength(code),'bytes; public assets:',Object.keys(assets).length);
