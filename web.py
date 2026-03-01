#!/usr/bin/env python3
from http.server import HTTPServer, SimpleHTTPRequestHandler
address = ('127.0.0.1', 8000)
print("--- Сервер запущен на http://127.0.0.1:8000 ---")
print("Нажми Ctrl+C, чтобы остановить его.")
server = HTTPServer(address, SimpleHTTPRequestHandler)
server.serve_forever()
