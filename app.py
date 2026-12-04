"""Application entry point for CyberShield Community Cyber Safety Platform."""
from __future__ import annotations

import os
from cybershield import create_app

app = create_app()

if __name__ == "__main__":
    host = os.environ.get("CYBERSHIELD_HOST", "127.0.0.1")
    port = int(os.environ.get("CYBERSHIELD_PORT", "5050"))
    debug = os.environ.get("CYBERSHIELD_DEBUG", "0") == "1"
    app.run(host=host, port=port, debug=debug)
