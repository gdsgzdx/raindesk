import functools
import http.server
import pathlib
import re
import threading
import unittest
import urllib.request
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parent
INDEX_HTML = ROOT / "index.html"
README_MD = ROOT / "README.md"
DEMO_SVG = ROOT / "assets" / "demo.svg"


class TestRainDesk(unittest.TestCase):
    def test_single_file_is_offline_and_zero_cdn(self):
        html = INDEX_HTML.read_text(encoding="utf-8")
        self.assertNotIn("http://", html)
        self.assertNotIn("https://", html)
        self.assertIn("AudioContext", html)
        self.assertIn("localStorage", html)

    def test_tracks_and_presets_present(self):
        html = INDEX_HTML.read_text(encoding="utf-8")
        for track_id in ("rain", "fire", "ocean", "wind", "cafe", "drone"):
            self.assertIn(f"id: '{track_id}'", html)
        for preset in ("Rainy Study", "Cozy Cabin", "Ocean Drift", "Deep Work"):
            self.assertIn(f"'{preset}'", html)

    def test_demo_svg_valid_and_linked(self):
        tree = ET.parse(DEMO_SVG)
        self.assertTrue(tree.getroot().tag.endswith("svg"))
        readme = README_MD.read_text(encoding="utf-8")
        self.assertIn("assets/demo.svg", readme)

    def test_code_budget_under_500_lines(self):
        html_lines = len(INDEX_HTML.read_text(encoding="utf-8").splitlines())
        test_lines = len(pathlib.Path(__file__).read_text(encoding="utf-8").splitlines())
        self.assertLessEqual(html_lines + test_lines, 500)

    def test_http_server_serves_index(self):
        handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(ROOT))
        server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            url = f"http://127.0.0.1:{server.server_address[1]}/index.html"
            with urllib.request.urlopen(url, timeout=3) as resp:
                self.assertEqual(resp.status, 200)
                body = resp.read().decode("utf-8")
                self.assertRegex(body, re.compile(r"<title>RainDesk", re.I))
        finally:
            server.shutdown()
            server.server_close()


if __name__ == "__main__":
    unittest.main()
