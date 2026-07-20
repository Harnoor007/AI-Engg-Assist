from datetime import datetime
from uuid import UUID

from pydantic import BaseModel
from pydantic import ConfigDict
from pydantic import EmailStr


class UserResponse(BaseModel):

    id: UUID

    name: str

    email: EmailStr

    is_active: bool

    created_at: datetime

    model_config = ConfigDict(
        from_attributes=True
    )