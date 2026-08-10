from pydantic import BaseModel, Field
from typing import Optional
from datetime import date

class MatchCreate(BaseModel):
    team1: str = Field(..., min_length=1)
    team2: str = Field(..., min_length=1)
    venue: str
    match_date: str
    format: str
    status: str
    score: str
    winner: str

class MatchUpdate(BaseModel):
    team1: Optional[str] = Field(None, min_length=1)
    team2: Optional[str] = Field(None, min_length=1)
    venue: Optional[str] = None
    match_date: Optional[str] = None
    format: Optional[str] = None
    status: Optional[str] = None
    score: Optional[str] = None
    winner: Optional[str] = None
