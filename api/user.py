from pydantic import BaseModel, ConfigDict

class UserModel(BaseModel):
    model_config = ConfigDict(strict=True)

    id: int
    name: str
    username: str
    email: str
