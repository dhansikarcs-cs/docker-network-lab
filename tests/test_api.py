import json
import threading
import unittest
from http.server import HTTPServer
from urllib.error import HTTPError
from urllib.request import urlopen

from api import Handler


class ApiTests(unittest.TestCase):
    def setUp(self):
        self.server = HTTPServer(("127.0.0.1", 0), Handler)
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()
        self.base_url = f"http://127.0.0.1:{self.server.server_port}"

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()
        self.thread.join(timeout=2)

    def test_health_returns_json(self):
        with urlopen(f"{self.base_url}/health", timeout=2) as response:
            payload = json.loads(response.read())

        self.assertEqual(response.status, 200)
        self.assertEqual(payload["service"], "api")
        self.assertEqual(payload["path"], "/health")

    def test_unknown_path_returns_404(self):
        with self.assertRaises(HTTPError) as caught:
            urlopen(f"{self.base_url}/missing", timeout=2)

        self.assertEqual(caught.exception.code, 404)
        payload = json.loads(caught.exception.read())
        self.assertEqual(payload["error"], "not found")


if __name__ == "__main__":
    unittest.main()
