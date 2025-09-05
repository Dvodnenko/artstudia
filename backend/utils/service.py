from typing import Optional

from backend.utils.client import Client


class Service(Client):
    def __init__(
        self
    ):
        self.pagination_repo = None
    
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
