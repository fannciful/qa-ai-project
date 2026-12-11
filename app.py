import json
from http.server import BaseHTTPRequestHandler


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/':
            body = b"<html><title>TechStore</title><h1>TechStore</h1><button id='add' onclick=\"document.getElementById('count').textContent=1\">Add to cart</button><span id='count'>0</span></html>"
            self.send_response(200)
            self.send_header('Content-Type', 'text/html')
            self.end_headers()
            self.wfile.write(body)
        elif self.path == '/products':
            self.reply(200, [{'id': 1, 'name': 'Laptop', 'price': 500}])
        else:
            self.reply(404, {'error': 'Not found'})

    def do_POST(self):
        try:
            data = json.loads(self.rfile.read(int(self.headers.get('Content-Length', 0))))
            qty = data.get('quantity') if isinstance(data, dict) else None
        except (ValueError, TypeError):
            qty = None
        if self.path != '/cart':
            self.reply(404, {'error': 'Not found'})
        elif type(qty) is int and 1 <= qty <= 10:
            self.reply(201, {'quantity': qty})
        else:
            self.reply(400, {'error': 'Quantity must be 1..10'})

    def reply(self, status, data):
        self.send_response(status)
        self.send_header('Content-Type', 'application/json')
        self.end_headers()
        self.wfile.write(json.dumps(data).encode())
