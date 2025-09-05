from typing import Optional

from backend.utils.client import Client, http_session


class Service(Client):
    def __init__(
        self,
        recaptcha_client: Client
    ):
        self.pagination_repo = None
        self.recaptcha_client = recaptcha_client
    
    async def get_with_pagination(self, page: Optional[int], **kwargs) -> Optional[dict]:
        full_data = await self.pagination_repo(self.session).select_all(page, **kwargs)
        data, total, offset = full_data
        count = len(data)
        next = False
        if page is not None:
            next = (page * offset) < total
        res = {
            "data": data,
            "page": page,
            "count": count,
            "total": total,
            "hasNext": next
        }
        return res
    
    @http_session
    async def verify_recaptcha(self, token: str) -> Optional[tuple[str, int]]:
        data = await self.recaptcha_client.verify(token)
        if not data or not data.get("success") or data.get("score") < 0.5:
            return 400, "ReCAPTCHA failed"
        return None
