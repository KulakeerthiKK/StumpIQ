from pydantic import BaseModel, Field
from typing import Optional

class PlayerCreate(BaseModel):
    name: str = Field(..., min_length=1)
    country: str = Field(..., min_length=1)
    team: Optional[str] = None
    role: str = Field(..., pattern='^(Batsman|Bowler|All-rounder|Wicketkeeper)$')
    age: int = Field(..., gt=0)
    matches: int = Field(0, ge=0)
    runs: int = Field(0, ge=0)
    wickets: int = Field(0, ge=0)
    strike_rate: float = Field(0.0, ge=0.0)
    batting_average: float = Field(0.0, ge=0.0)
    bowling_average: float = Field(0.0, ge=0.0)

class PlayerUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1)
    country: Optional[str] = Field(None, min_length=1)
    team: Optional[str] = None
    role: Optional[str] = Field(None, pattern='^(Batsman|Bowler|All-rounder|Wicketkeeper)$')
    age: Optional[int] = Field(None, gt=0)
    matches: Optional[int] = Field(None, ge=0)
    runs: Optional[int] = Field(None, ge=0)
    wickets: Optional[int] = Field(None, ge=0)
    strike_rate: Optional[float] = Field(None, ge=0.0)
    batting_average: Optional[float] = Field(None, ge=0.0)
    bowling_average: Optional[float] = Field(None, ge=0.0)
