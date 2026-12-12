from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit
import webbrowser


ROOT = Path(__file__).resolve().parent
ROUTES = {
	"/": ("index.html", "text/html; charset=utf-8"),
	"/index.html": ("index.html", "text/html; charset=utf-8"),
	"/google-config.js": ("google-config.js", "text/javascript; charset=utf-8"),
}


class DashboardHandler(BaseHTTPRequestHandler):
	def do_GET(self):
		route = ROUTES.get(urlsplit(self.path).path)
		if route is None:
			self.send_error(404)
			return

		filename, content_type = route
		try:
			content = (ROOT / filename).read_bytes()
		except FileNotFoundError:
			self.send_error(404)
			return

		self.send_response(200)
		self.send_header("Content-Type", content_type)
		self.send_header("Content-Length", str(len(content)))
		self.send_header("Cache-Control", "no-store")
		self.send_header("Cross-Origin-Opener-Policy", "same-origin-allow-popups")
		self.send_header("X-Content-Type-Options", "nosniff")
		self.end_headers()
		self.wfile.write(content)

	def log_message(self, format, *args):
		return


def main():
	server = ThreadingHTTPServer(("localhost", 8765), DashboardHandler)
	url = f"http://localhost:{server.server_port}/"
	webbrowser.open(url)
	print(f"Expense dashboard running at {url}")
	print("This server is limited to this computer. Press Ctrl+C to stop it.")
	try:
		server.serve_forever()
	except KeyboardInterrupt:
		print("\nDashboard stopped.")
	finally:
		server.server_close()


if __name__ == "__main__":
	main()
