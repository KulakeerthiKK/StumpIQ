from pydantic import BaseModel, Field

class AIInsightRequest(BaseModel):
    prompt: str = Field(..., min_length=5)

class AIPlayerAnalysisRequest(BaseModel):
    player_id: str = Field(..., min_length=1)

class AITeamComparisonRequest(BaseModel):
    team1: str = Field(..., min_length=1)
    team2: str = Field(..., min_length=1)
