"""
Simple HTTP server for CAPTCHA test pages.

Some CAPTCHA providers (hCaptcha, Cloudflare Turnstile) require HTTP/HTTPS
and will not work with file:// protocol. This server serves the pages locally.

Usage:
    python server.py              # Serves on http://localhost:8000
    python server.py --port 3000  # Custom port

Then open http://localhost:8000 in your browser.
"""

import http.server
import os
import sys
import argparse


def main():
    parser = argparse.ArgumentParser(description="Serve CAPTCHA test pages locally")
    parser.add_argument("--port", type=int, default=8000, help="Port to serve on (default: 8000)")
    parser.add_argument("--bind", default="127.0.0.1", help="Address to bind to (default: 127.0.0.1)")
    args = parser.parse_args()

    # Change to project root directory
    os.chdir(os.path.dirname(os.path.abspath(__file__)))

    handler = http.server.SimpleHTTPRequestHandler
    server = http.server.HTTPServer((args.bind, args.port), handler)

    print(f"Serving CAPTCHA test pages at http://{args.bind}:{args.port}")
    print(f"Open http://{args.bind}:{args.port} in your browser")
    print("Press Ctrl+C to stop\n")

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
        server.server_close()


if __name__ == "__main__":
    main()
