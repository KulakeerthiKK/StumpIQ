from pydantic import BaseModel, Field
from typing import Optional

class TeamCreate(BaseModel):
    name: str = Field(..., min_length=1)
    country: str = Field(..., min_length=1)
    format: Optional[str] = "Test, ODI, T20"

class TeamUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1)
    country: Optional[str] = Field(None, min_length=1)
    format: Optional[str] = None
