import { createServer } from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { base } from './catalog.mjs';

const mime={'.html':'text/html','.js':'text/javascript','.css':'text/css','.json':'application/json','.svg':'image/svg+xml','.png':'image/png','.csv':'text/csv'};
const dist=path.resolve('dist');
createServer((req,res)=>{
  const pathname=decodeURIComponent(new URL(req.url,'http://localhost').pathname);
  const relative=pathname.startsWith(base)?pathname.slice(base.length):'../';
  let file=path.resolve(dist,relative);
  const inside=file===dist || file.startsWith(dist+path.sep);
  if (inside && fs.existsSync(file) && fs.statSync(file).isDirectory()) {
    if (!pathname.endsWith('/')) {
      res.writeHead(308,{Location:pathname+'/'});
      return res.end();
    }
    file=path.join(file,'index.html');
  }
  const ok=inside && fs.existsSync(file) && fs.statSync(file).isFile();
  if (!ok) file=path.join(dist,'404.html');
  res.writeHead(ok?200:404,{'Content-Type':mime[path.extname(file)] ?? 'application/octet-stream'});
  fs.createReadStream(file).pipe(res);
}).listen(4173,'127.0.0.1');
