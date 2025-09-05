from abc import ABC, abstractmethod


class DependencyFactory(ABC):
    @abstractmethod
    def __init__(self):
        raise NotImplementedError
    
    def verify_recaptcha_dep(self) -> Callable[[], Awaitable[None]]:
        async def dep()
