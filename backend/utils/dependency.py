from abc import ABC, abstractmethod
from typing import Callable, Awaitable, Type

from fastapi import Depends, HTTPException

from backend.services.recaptcha import ReCaptchaService
from backend.clients.recaptcha import ReCaptchaClient


class DependencyFactory(ABC):
    @abstractmethod
    def __init__(self):
        raise NotImplementedError
    
    def recaptcha_service_dep(self) -> Callable[[], Awaitable[ReCaptchaService]]:
        async def dep() -> ReCaptchaService:
            return ReCaptchaService(
                recaptcha_client=ReCaptchaClient()
            )
        return dep
    
    def verify_recaptcha_dep(self) -> Callable[[], Awaitable[None]]:
        SchemaOrderBody = self.SchemaOrderBody
        async def dep(
            body: SchemaOrderBody,
            service: ReCaptchaService = Depends(self.recaptcha_service_dep())) -> None:
            token = body.recaptchaToken
            data = await service.verify_recaptcha(token)
            if isinstance(data, tuple):
                raise HTTPException(
                    status_code=data[1],
                    detail=data[0]
                )
            return None
        return dep
