from pydantic import BaseModel
from typing import Optional


class PlayerBase(BaseModel):
    name: str
    team: str
    position: str
    jersey_number: int


class PlayerCreate(PlayerBase):
    pass


class PlayerUpdate(BaseModel):
    name: Optional[str] = None
    team: Optional[str] = None
    position: Optional[str] = None
    jersey_number: Optional[int] = None


class Player(PlayerBase):
    id: int

    model_config = {"from_attributes": True}
