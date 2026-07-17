#!/usr/bin/env python3
"""
Servidor local para la maqueta de Homia.

Uso:
    python3 serve.py            # sirve en http://localhost:8000
    python3 serve.py 3000       # sirve en el puerto 3000

Sirve los archivos de ESTA carpeta (index.html). Funciona en cualquier
equipo con Python 3, sin instalar nada. Ctrl+C para detener.
"""
import http.server
import socketserver
import os
import sys

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
DIRECTORY = os.path.dirname(os.path.abspath(__file__))


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)

    def end_headers(self):
        # Evita que el navegador cachee mientras revisas cambios
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def log_message(self, fmt, *args):
        print(" ", self.address_string(), "-", fmt % args)


socketserver.TCPServer.allow_reuse_address = True
with socketserver.TCPServer(("0.0.0.0", PORT), Handler) as httpd:
    print("=" * 48)
    print("  Homia — maqueta funcional")
    print(f"  Sirviendo: {DIRECTORY}")
    print(f"  Local:     http://localhost:{PORT}/")
    print(f"  Red LAN:   http://<IP-de-tu-equipo>:{PORT}/")
    print("  Ctrl+C para detener")
    print("=" * 48)
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nServidor detenido.")
