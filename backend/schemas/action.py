from pydantic import BaseModel, Field


class ActionResponse(BaseModel):
    status_code: int = Field(examples=['201', '404', '200'])
    detail: str = Field(examples=['Item removed', 'Cart created'])
