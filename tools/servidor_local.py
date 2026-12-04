"""Servidor de teste local: imita o que o GitHub Pages faz com estoque.json e config.json."""
import http.server, json, pathlib, sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
PORTA = int(sys.argv[1]) if len(sys.argv) > 1 else 3000


def dados():
    carros = {p.stem: json.loads(p.read_text(encoding="utf-8")) for p in sorted((RAIZ / "_data/carros").glob("*.json"))}
    config = json.loads((RAIZ / "_data/config.json").read_text(encoding="utf-8"))
    return {"/estoque.json": carros, "/config.json": config}


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=str(RAIZ), **kw)

    def do_GET(self):
        rota = self.path.split("?")[0]
        gerados = dados()
        if rota in gerados:
            corpo = json.dumps(gerados[rota], ensure_ascii=False).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(corpo)
            return
        super().do_GET()


http.server.ThreadingHTTPServer(("127.0.0.1", PORTA), Handler).serve_forever()
