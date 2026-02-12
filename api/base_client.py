import allure
import requests


class BaseClient:
    def __init__(self, base_url: str, timeout: int = 10):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.session = requests.Session()

    def _url(self, path: str) -> str:
        return f"{self.base_url}{path}"

    def request(self, method: str, path: str, **kwargs) -> requests.Response:
        url = self._url(path)
        with allure.step(f"{method.upper()} {url}"):
            response = self.session.request(method, url, timeout=self.timeout, **kwargs)

            allure.attach(
                str(response.status_code),
                name="status_code",
                attachment_type=allure.attachment_type.TEXT
            )
            
            allure.attach(
                response.text,
                name="response_text",
                attachment_type=allure.attachment_type.TEXT
            )
            return response
