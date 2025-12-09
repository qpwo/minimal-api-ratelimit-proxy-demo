import http.server
import sys

# Usage: python logserver.py <REAL_KEY>
if len(sys.argv) < 2:
    print("Usage: python logserver.py <REAL_SECRET_KEY>")
    sys.exit(1)

REAL_KEY = sys.argv[1]

class RequestHandler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        self.respond()
    def do_POST(self):
        self.respond()

    def respond(self):
        # 1. Check for the Real Key
        auth_header = self.headers.get('Authorization')
        if auth_header != f"Bearer {REAL_KEY}":
            self.send_response(401)
            self.end_headers()
            self.wfile.write(b"Unauthorized: Missing or wrong Real Key\n")
            print(f" Blocked request (Invalid Key): {auth_header}")
            return

        # 2. Log Success
        print(f" Authorized Request: {self.path}")
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Success: You reached the logserver!\n")

print(f" Logserver running on port 43421. Expecting Key: {REAL_KEY}")
http.server.HTTPServer(('0.0.0.0', 43421), RequestHandler).serve_forever()
