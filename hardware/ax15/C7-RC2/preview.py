"""Loopback-only preview. Exposes just the app and its two local PDF modules."""
from http.server import BaseHTTPRequestHandler,HTTPServer
from pathlib import Path
base=Path(__file__).resolve().parent
class Preview(BaseHTTPRequestHandler):
    def do_GET(self):
        url=self.path.split('?')[0]
        if url in ('/','/Preview.html'):
            data=(base/'Preview.html').read_text().replace('const preview=location.protocol', 'const preview=true||location.protocol').encode()
            mime='text/html; charset=utf-8'
        elif url in ('/vendor/pdf.mjs','/vendor/pdf.worker.mjs'):
            data=(base/url[1:]).read_bytes()
            mime='text/javascript'
        else:
            self.send_error(404);return
        self.send_response(200)
        self.send_header('Content-Type',mime)
        self.send_header('Content-Length',str(len(data)))
        self.end_headers()
        self.wfile.write(data)
if __name__=='__main__':
    print('Preview only · http://127.0.0.1:8175/',flush=True)
    HTTPServer(('127.0.0.1',8175),Preview).serve_forever()
