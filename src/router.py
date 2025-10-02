import requests

from src.config import ROUTES, DEFAULT_ROUTE


class Router:
    """Работа с адресами страниц расположенными во внешнем репозитории"""
    def __init__(self):
        self.routes = ROUTES

    def get_html_url(self, path):
        """Возвращает URL HTML-файла для указанного пути"""
        return self.routes.get(path, self.routes[DEFAULT_ROUTE])

    def fetch_html(self, url, timeout=(5, 15)):
        """Загружает HTML с удаленного источника"""
        try:
            response = requests.get(url, timeout=timeout)
            response.raise_for_status()  # Проверка HTTP-ошибок
            return response.text
        except requests.exceptions.Timeout:
            return "<h1>408: Таймаут загрузки страницы</h1>"
        except requests.RequestException as e:
            return f"<h1>500: Ошибка загрузки: {str(e)}</h1>"
