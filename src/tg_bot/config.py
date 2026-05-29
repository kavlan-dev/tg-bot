from dataclasses import dataclass
from typing import Optional


@dataclass
class Config:
    token: str
    proxy_url: Optional[str]

    def get_token(self) -> str:
        return self.token

    def get_proxy_url(self) -> Optional[str]:
        if self.proxy_url != "":
            return f"socks5://{self.proxy_url}"
