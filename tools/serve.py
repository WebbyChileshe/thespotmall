"""Local preview at http://localhost:5178 that never shows an old copy of a page."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


class Handler(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()


ThreadingHTTPServer.request_queue_size = 128  # the default of 5 refuses some of a page's images
ThreadingHTTPServer(("127.0.0.1", 5178), partial(Handler, directory=Path(__file__).resolve().parent.parent)).serve_forever()
