from typing import Optional

from backend.utils.client import Client
from backend.constants.recaptcha import ReCAPTCHA_URL
from backend.config import settings


class ReCaptchaClient(Client):
    def __init__(self):
        super().__init__(
            base_url=ReCAPTCHA_URL
        )
        
    async def verify(self, token: str) -> Optional[dict]:
        self.endpoint = "recaptcha/api/siteverify"
        self.params = {
            "secret": settings.ReCAPTCHA_SECRET_KEY,
            "response": token
        }
        data = await self.post()
        return data
