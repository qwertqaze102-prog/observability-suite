#!/usr/bin/env python3
import random, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
START=time.time(); REQ=0; ERR=0
class H(BaseHTTPRequestHandler):
    def log_message(self,*a): return
    def do_GET(self):
        global REQ, ERR
        if self.path=='/healthz':
            b=b'ok\n'; self.send_response(200); self.send_header('Content-Type','text/plain'); self.send_header('Content-Length',str(len(b))); self.end_headers(); self.wfile.write(b); return
        if self.path=='/metrics':
            REQ+=1
            if random.random()<0.02: ERR+=1
            lat=0.05+random.random()*0.2; up=time.time()-START
            body=(f'# TYPE app_http_requests_total counter\n'
                  f'app_http_requests_total{{status="2xx"}} {REQ-ERR}\n'
                  f'app_http_requests_total{{status="5xx"}} {ERR}\n'
                  f'# TYPE app_up gauge\napp_up 1\n'
                  f'# TYPE process_uptime_seconds gauge\nprocess_uptime_seconds {up:.2f}\n').encode()
            self.send_response(200); self.send_header('Content-Type','text/plain; version=0.0.4'); self.send_header('Content-Length',str(len(body))); self.end_headers(); self.wfile.write(body); return
        self.send_response(404); self.end_headers()
    def do_POST(self):
        if self.path=='/alert-webhook':
            n=int(self.headers.get('Content-Length',0) or 0); self.rfile.read(n) if n else None
            b=b'{"accepted":true}\n'; self.send_response(200); self.send_header('Content-Type','application/json'); self.send_header('Content-Length',str(len(b))); self.end_headers(); self.wfile.write(b); return
        self.send_response(404); self.end_headers()
if __name__=='__main__':
    ThreadingHTTPServer(('0.0.0.0',9105),H).serve_forever()
