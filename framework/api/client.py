"""Small requests API client; configure auth from documented tenant contracts."""
from urllib.parse import urljoin
import requests


class OrangeHRMApiClient:
    def __init__(self, base_url: str, timeout: int = 20) -> None:
        self.base_url = base_url.rstrip("/") + "/"
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update({"Accept": "application/json"})

    def get(self, path: str, **kwargs) -> requests.Response:
        return self.session.get(urljoin(self.base_url, path.lstrip("/")), timeout=self.timeout, **kwargs)

    def close(self) -> None:
        self.session.close()
