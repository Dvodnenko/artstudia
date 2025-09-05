from abc import ABC, abstractmethod
from typing import Callable, Awaitable, Type

from fastapi import Depends, HTTPException

from backend.services.recaptcha import ReCaptchaService


class DependencyFactory(ABC):
    @abstractmethod
    def __init__(self):
        raise NotImplementedError
    
    def verify_recaptcha_dep(self) -> Callable[[], Awaitable[None]]:
        body = self.SchemaOrderBody
        async def dep(service: ReCaptchaService = Depends(self.recaptcha_service_dep())) -> None:
            token = body.get("recaptchaToken")
            data = await service.verify_recaptcha(token)
            if isinstance(data, tuple):
                raise HTTPException(
                    status_code=data[1],
                    detail=data[0]
                )
            return None
