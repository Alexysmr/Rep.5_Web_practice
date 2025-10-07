from http.server import BaseHTTPRequestHandler
from urllib.parse import parse_qs
from src.router import Router


class SimpleHTTPRequestHandler(BaseHTTPRequestHandler):
    """Отвечает за обработку входящих запросов от клиентов"""
    def __init__(self, *args, **kwargs):
        self.router = Router()
        super().__init__(*args, **kwargs)

    def do_GET(self):
        """Обработка GET-запросов"""
        html_url = self.router.get_html_url(self.path)
        html_content = self.router.fetch_html(html_url)
        self.send_response(200)
        self.send_header('Content-type', 'text/html; charset=utf-8')
        self.end_headers()
        self.wfile.write(html_content.encode('utf-8'))

    def do_POST(self):
        """Обработка POST-запросов"""
        content_length = int(self.headers.get('Content-Length', 0))
        post_data = self.rfile.read(content_length).decode('utf-8')

        # Детальное логирование для диагностики
        print(f"\nПОЛУЧЕН POST-ЗАПРОС:")
        print(f"Путь: {self.path}")
        print(f"Сырые данные: '{post_data}'")
        print(f"Content-Type: {self.headers.get('Content-Type', 'не указан')}")
        # Пробуем разные методы парсинга
        content_type = self.headers.get('Content-Type', '')
        if 'application/x-www-form-urlencoded' in content_type:
            parsed_data = parse_qs(post_data)
        elif 'application/json' in content_type:
            try:
                import json
                parsed_data = json.loads(post_data)
            except:
                parsed_data = {'raw_json': post_data}
        else:
            # Пробуем парсить как form-data
            parsed_data = parse_qs(post_data)

        print(f"Распарсенные данные: {parsed_data}")
        print("-" * 50)
        self.send_response(200)
        self.send_header('Content-type', 'text/html; charset=utf-8')
        self.end_headers()
        response_html = """
        <html>
            <head>
                <title>Данные получены</title>
                <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/css/bootstrap.min.css" rel="stylesheet">
            </head>
            <body class="bg-light">
                <div class="container mt-5">
                    <div class="alert alert-success">
                        <h4>✅ Данные успешно получены!</h4>
                        <p>Имя: {username}</p>
                        <p>Сообщение: {message}</p>
                    </div>
                    <a href="/contacts" class="btn btn-primary">Вернуться к контактам</a>
                </div>
            </body>
        </html>
        """.format(
            username=parsed_data.get('username', [''])[0],
            message=parsed_data.get('message', [''])[0]
        )

        self.wfile.write(response_html.encode('utf-8'))

    def log_message(self, format, *args):
        """Кастомное логирование"""
        print(f"{self.client_address[0]} - - [{self.log_date_time_string()}] {format % args} - PATH: {self.path}")