
from typing import Optional

from backend.utils.service import Service
from backend.utils.client import Client, http_session


class ReCaptchaService(Service):
    def __init__(
        self,
        pagination_repo = None,
        recaptcha_client: Optional[Client] = None
    ):
        super().__init__(
            pagination_repo
        )
        self.recaptcha_client = recaptcha_client

    @http_session
    async def verify_recaptcha(self, token: str) -> Optional[tuple[str, int]]:
        data = await self.recaptcha_client.verify(token)
        if not data or not data.get("success") or data.get("score") < 0.5:
            return ("ReCAPTCHA failed", 400)
        return None
