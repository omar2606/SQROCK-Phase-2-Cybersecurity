from http.server import HTTPServer, BaseHTTPRequestHandler


class SecurityTestServer(BaseHTTPRequestHandler):

    def do_GET(self):

        self.send_response(200)

        # Security headers intentionally configured
        self.send_header("X-Frame-Options", "DENY")
        self.send_header("X-Content-Type-Options", "nosniff")

        # Intentionally NOT adding:
        # Strict-Transport-Security
        # Content-Security-Policy

        self.send_header("Content-Type", "text/html")
        self.end_headers()

        self.wfile.write(
            b"<html><body><h1>Security Header Test Server</h1></body></html>"
        )


server = HTTPServer(("127.0.0.1", 8000), SecurityTestServer)

print("[+] Local Security Test Server")
print("[+] Listening on http://127.0.0.1:8000")
print("[+] Press CTRL+C to stop")

server.serve_forever()