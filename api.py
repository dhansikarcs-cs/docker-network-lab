import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path not in ("/", "/health"):
            self.send_json(404, {"error": "not found", "path": self.path})
            return

        self.send_json(200, {
            "message": "hello from the API container",
            "path": self.path,
            "service": "api",
        })

    def send_json(self, status, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, fmt, *args):
        print(f"api: {self.address_string()} - {fmt % args}", flush=True)


def main():
    server = ThreadingHTTPServer(("0.0.0.0", 8000), Handler)
    print("API listening on port 8000", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
