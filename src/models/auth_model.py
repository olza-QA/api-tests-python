from pydantic import BaseModel, ConfigDict


class AuthApiRequest(BaseModel):
    model_config = ConfigDict(strict=True)
    username: str
    password: str


class AuthApiResponse(BaseModel):
    model_config = ConfigDict(strict=True)
    token: str
