import http from 'node:http';
import worker from './dist/server/index.js';
http.createServer(async(req,res)=>{try{const r=await worker.fetch(new Request('http://127.0.0.1:4175'+req.url,{method:req.method}));res.writeHead(r.status,Object.fromEntries(r.headers));res.end(Buffer.from(await r.arrayBuffer()))}catch(e){console.error(e);res.writeHead(500);res.end('Error')}}).listen(4175,'127.0.0.1',()=>console.log('Cloud-compatible preview: http://127.0.0.1:4175'));
