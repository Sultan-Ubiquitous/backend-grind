from http.server import BaseHTTPRequestHandler, HTTPServer
import json
from urllib.parse import urlparse, parse_qs

HOST="127.0.0.1"
PORT = 8000

class HelloRequestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path == '/hello':
            query = parse_qs(parsed.query)
            name = query.get('name', ['world'])[0]

            message = f"Hello, {name}"
            self.send_response(200)
            self.send_header("Content-Type", "text/plain")
            self.end_headers()
            self.wfile.write(message.encode())
            return

        self.send_response(302)
        self.send_header('Location', '/hello?name=IbnBatuta')
        self.end_headers()
        try:
            self.wfile.write(f"Redirecting to /hello?name=IbnBatuta".encode("utf-8"))
        except(BrokenPipeError, ConnectionAbortedError):
            pass

if __name__ == "__main__":
    server = HTTPServer((HOST, PORT), HelloRequestHandler)
    print(f"Server is running on http://{HOST}:{PORT}/")
    server.serve_forever()