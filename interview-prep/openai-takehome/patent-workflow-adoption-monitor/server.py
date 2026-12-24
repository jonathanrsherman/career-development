"""Local, read-only demo server. Static assets and aggregate APIs only."""
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse,parse_qs,unquote
from pathlib import Path
import argparse,json,mimetypes
from analytics import Monitor,export_csv
monitor=Monitor();PUBLIC=Path(__file__).resolve().parent/'public'
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        path=urlparse(self.path)
        try:
            if path.path in ['/api/report','/api/export.csv','/api/export.json']:
                qs=parse_qs(path.query,keep_blank_values=True)
                if any(len(v)!=1 for v in qs.values()):raise ValueError('Repeated filters are not allowed')
                report=monitor.report({k:v[0] for k,v in qs.items()})
                if path.path.endswith('.csv'):self.send(export_csv(report).encode(),'text/csv; charset=utf-8','adoption-metrics.csv')
                else:self.send(json.dumps(report,allow_nan=False).encode(),'application/json','adoption-report.json' if path.path.endswith('.json') else None)
                return
            target=(PUBLIC/unquote(path.path).lstrip('/')).resolve() if path.path!='/' else PUBLIC/'index.html'
            if not target.is_relative_to(PUBLIC) or not target.is_file():self.send_error(404);return
            self.send(target.read_bytes(),mimetypes.guess_type(target.name)[0] or 'application/octet-stream')
        except ValueError as e:self.send(json.dumps({'error':str(e)}).encode(),'application/json',status=400)
        except Exception:
            self.send(json.dumps({'error':'Unable to calculate this view. Check the local server log.'}).encode(),'application/json',status=500)
            raise
    def send(self,body,type,filename=None,status=200):
        self.send_response(status);self.send_header('Content-Type',type);self.send_header('Content-Length',str(len(body)))
        self.send_header('Cache-Control','no-store');self.send_header('X-Content-Type-Options','nosniff')
        self.send_header('Content-Security-Policy',"default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self'; font-src 'self'; connect-src 'self'; frame-ancestors 'none'")
        if filename:self.send_header('Content-Disposition','attachment; filename="'+filename+'"')
        self.end_headers();self.wfile.write(body)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--port',type=int,default=4174);a=p.parse_args()
    print(f'Patent Workflow Adoption Monitor: http://127.0.0.1:{a.port}',flush=True)
    ThreadingHTTPServer(('127.0.0.1',a.port),Handler).serve_forever()
