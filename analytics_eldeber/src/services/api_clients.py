import os
import requests
from typing import Dict, Any, Optional

class BaseClient:
    def __init__(self):
        pass

    def _get(self, url: str, headers: Optional[Dict[str, str]] = None, params: Optional[Dict[str, Any]] = None):
        resp = requests.get(url, headers=headers, params=params, timeout=30)
        resp.raise_for_status()
        return resp.json()

class FacebookClient(BaseClient):
    def __init__(self, token: str):
        super().__init__()
        self.token = token

    def get_page_insights(self, page_id: str):
        # TODO: implementar endpoint real
        return {"todo": True, "page_id": page_id}

class InstagramClient(BaseClient):
    def __init__(self, token: str):
        super().__init__()
        self.token = token

class TikTokClient(BaseClient):
    def __init__(self, token: str):
        super().__init__()
        self.token = token

class XClient(BaseClient):
    def __init__(self, bearer_token: str):
        super().__init__()
        self.bearer_token = bearer_token

class YouTubeClient(BaseClient):
    def __init__(self, api_key: str):
        super().__init__()
        self.api_key = api_key
