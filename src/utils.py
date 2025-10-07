from http.server import HTTPServer
from src.request_handler import SimpleHTTPRequestHandler


def run(port=8080):
    """Запуск сервера"""
    server_address = ('', port)
    httpd = HTTPServer(server_address, SimpleHTTPRequestHandler)

    print(f'Сервер запущен на http://localhost:{port}')
    print('Доступные маршруты:')
    from src.config import ROUTES
    for path in ROUTES.keys():
        print(f'   http://localhost:{port}{path or "/"}')
    print('Для остановки сервера нажмите сочетание клавиш Ctrl+C')

    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nСервер остановлен")
        pass

    httpd.server_close()
    print("\nСервер остановлен")