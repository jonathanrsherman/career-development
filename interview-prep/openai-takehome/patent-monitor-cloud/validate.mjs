import {readFileSync,writeFileSync} from 'node:fs';
import {gunzipSync} from 'node:zlib';
import {Monitor,exportCSV} from './analytics.mjs';
const m=new Monitor(JSON.parse(gunzipSync(readFileSync('source/fixture.json.gz'))));
const cases=JSON.parse(readFileSync('validation/parity.json'));let errors=[];
function diff(a,b,path){if(typeof a==='number'&&typeof b==='number'&&Math.abs(a-b)<1e-8)return;if(a===b)return;if(a&&b&&typeof a==='object'&&typeof b==='object'){for(const k of new Set([...Object.keys(a),...Object.keys(b)]))diff(a[k],b[k],path+'.'+k);return}errors.push({path,expected:a,actual:b})}
let start=performance.now();for(const [i,c] of cases.entries())diff(c.report,m.report(c.raw),`case${i} ${JSON.stringify(c.raw)}`);
console.log(JSON.stringify({cases:cases.length,ms:Math.round(performance.now()-start),errors:errors.length,first:errors.slice(0,25)},null,2));
for(const invalid of [{dataset:'OTHER'},{role:'examiner'},{start:'2026-02-30'},{end:'2026-08-32'},{wave:'4'}]){let failed=false;try{m.report(invalid)}catch{failed=true}if(!failed)throw Error('Invalid filter accepted')}
if(!exportCSV(m.report()).includes('organization_access_target'))throw Error('Missing export context');
writeFileSync('validation/cloud-parity-results.json',JSON.stringify({cases:cases.length,errors},null,2));
if(errors.length)process.exitCode=1;
