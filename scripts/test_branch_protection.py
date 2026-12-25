"""Check the wire format of the newproject branch protection template."""

import json
import os
import subprocess
import tempfile
import threading
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

TEMPLATE = (Path(__file__).resolve().parents[1] / "plugins/newproject/skills/newproject"
            / "assets/github/scripts/configure-branch-protection.sh")

# Keep serialization in the real CLI. Replace only repository discovery and the destination.
LOCAL_GH = r"""
gh() {
    if [[ $1 == repo ]]; then echo example/project; return; fi
    local endpoint=repos/example/project/branches/main/protection
    [[ $1 == api && " $* " == *" $endpoint "* ]] || return 1
    command gh "${@/$endpoint/$ORIGIN/$endpoint}"
}
source "$0"
"""


class BranchProtectionTest(unittest.TestCase):
    def test_default_protection_request(self):
        requests = []

        class Receiver(BaseHTTPRequestHandler):
            def do_PUT(self):
                body = self.rfile.read(int(self.headers["Content-Length"]))
                requests.append((self.path, json.loads(body)))
                self.send_response(204)
                self.end_headers()

            def log_message(self, *args):
                pass

        with tempfile.TemporaryDirectory() as home, HTTPServer(("127.0.0.1", 0), Receiver) as server:
            env = {"PATH": os.environ["PATH"], "HOME": home, "GH_TOKEN": "local-test",
                   "ORIGIN": f"http://127.0.0.1:{server.server_port}"}
            thread = threading.Thread(target=server.serve_forever, args=(0.05,))
            thread.start()
            try:
                result = subprocess.run(["bash", "-c", LOCAL_GH, str(TEMPLATE)], cwd=home, env=env,
                                        capture_output=True, text=True, timeout=10)
            finally:
                server.shutdown()
                thread.join()

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(len(requests), 1)
        path, body = requests[0]
        self.assertEqual(path, "/repos/example/project/branches/main/protection")
        self.assertEqual(body["required_status_checks"], {"strict": True, "contexts": []})
        self.assertIsNone(body["required_pull_request_reviews"])
        self.assertIsNone(body["restrictions"])
        for key in ("enforce_admins", "allow_force_pushes", "allow_deletions", "block_creations"):
            self.assertIs(body[key], False)
