"""Live HTTP server smoke verification script for CyberShield."""
from __future__ import annotations

import os
import re
import sys
import tempfile
import threading
import time
import urllib.request
from pathlib import Path
from http.cookiejar import CookieJar
from werkzeug.serving import make_server

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from cybershield import create_app


def main() -> int:
    with tempfile.TemporaryDirectory() as tmpdir:
        app = create_app({
            "TESTING": False,
            "DATABASE_PATH": os.path.join(tmpdir, "smoke.db"),
        })
        server = make_server("127.0.0.1", 0, app)
        port = server.server_port
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        time.sleep(0.2)

        opener = urllib.request.build_opener(
            urllib.request.ProxyHandler({}),
            urllib.request.HTTPCookieProcessor(CookieJar()),
        )
        base = f"http://127.0.0.1:{port}"

        routes = [
            "/",
            "/learn",
            "/scam-challenge",
            "/digital-arrest",
            "/app-checker",
            "/quiz",
            "/emergency",
            "/impact",
            "/auth",
            "/forgot-password",
            "/healthz",
        ]
        try:
            csrf = None
            for route in routes:
                with opener.open(base + route, timeout=5) as resp:
                    assert resp.status == 200, f"{route} returned {resp.status}"
                    assert resp.headers.get("X-Content-Type-Options") == "nosniff"
                    assert "Content-Security-Policy" in resp.headers
                    body = resp.read().decode("utf-8")
                    if csrf is None:
                        m = re.search(r'<meta\s+name="csrf-token"\s+content="([^"]+)"', body)
                        assert m, "CSRF meta tag missing"
                        csrf = m.group(1)

            # Live JSON POST checks with CSRF
            req = urllib.request.Request(
                base + "/api/assistant",
                data=b'{"question":"What if I installed a suspicious APK?"}',
                headers={"Content-Type": "application/json", "X-CSRF-Token": csrf},
                method="POST",
            )
            with opener.open(req, timeout=5) as resp:
                assert resp.status == 200
                text = resp.read().decode("utf-8")
                assert "1930" in text and "cybercrime.gov.in" in text

            req_app = urllib.request.Request(
                base + "/api/app-checker/analyze",
                data=b'{"app_name":"Torch.apk","developer":"Unknown","category":"flashlight_utility","download_source":"whatsapp_apk","privacy_policy":"missing","permissions":["read_sms","read_contacts"],"behaviors":[]}',
                headers={"Content-Type": "application/json", "X-CSRF-Token": csrf},
                method="POST",
            )
            with opener.open(req_app, timeout=5) as resp_app:
                assert resp_app.status == 200
                app_text = resp_app.read().decode("utf-8")
                assert "Category-Permission Mismatch" in app_text

            print(f"SMOKE CHECK PASS: {len(routes)} GET pages + live POST /api/assistant & /api/app-checker/analyze on 127.0.0.1:{port}")
            return 0
        finally:
            server.shutdown()
            server.server_close()


if __name__ == "__main__":
    raise SystemExit(main())
