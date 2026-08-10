from fastapi import APIRouter, HTTPException, status
from models.team_model import TeamCreate, TeamUpdate
from database.collections import get_teams_collection
from utils.helpers import format_response, convert_objectid_to_str
from bson import ObjectId
from bson.errors import InvalidId
from datetime import datetime

router = APIRouter()

@router.get("/")
def get_all_teams():
    teams_collection = get_teams_collection()
    teams = list(teams_collection.find())
    teams = [convert_objectid_to_str(team) for team in teams]
    return format_response(True, data=teams, count=len(teams))

@router.get("/{team_id}")
def get_team(team_id: str):
    try:
        obj_id = ObjectId(team_id)
    except InvalidId:
        raise HTTPException(status_code=400, detail=format_response(False, "Invalid team ID format"))
        
    teams_collection = get_teams_collection()
    team = teams_collection.find_one({"_id": obj_id})
    
    if not team:
        raise HTTPException(status_code=404, detail=format_response(False, "Team not found"))
        
    return format_response(True, data=convert_objectid_to_str(team))

@router.post("/", status_code=status.HTTP_201_CREATED)
def create_team(team: TeamCreate):
    teams_collection = get_teams_collection()
    
    if teams_collection.find_one({"name": team.name}):
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT, 
            detail=format_response(False, "Team already exists")
        )
        
    team_dict = team.model_dump()
    team_dict["created_at"] = datetime.utcnow().isoformat()
    
    result = teams_collection.insert_one(team_dict)
    new_team = teams_collection.find_one({"_id": result.inserted_id})
    
    return format_response(True, "Team created successfully", data=convert_objectid_to_str(new_team))

@router.put("/{team_id}")
def update_team(team_id: str, team_update: TeamUpdate):
    try:
        obj_id = ObjectId(team_id)
    except InvalidId:
        raise HTTPException(status_code=400, detail=format_response(False, "Invalid team ID format"))
        
    teams_collection = get_teams_collection()
    update_data = {k: v for k, v in team_update.model_dump().items() if v is not None}
    
    if not update_data:
        raise HTTPException(status_code=400, detail=format_response(False, "No valid fields provided for update"))
        
    result = teams_collection.update_one({"_id": obj_id}, {"$set": update_data})
    
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail=format_response(False, "Team not found"))
        
    updated_team = teams_collection.find_one({"_id": obj_id})
    return format_response(True, "Team updated successfully", data=convert_objectid_to_str(updated_team))

@router.delete("/{team_id}")
def delete_team(team_id: str):
    try:
        obj_id = ObjectId(team_id)
    except InvalidId:
        raise HTTPException(status_code=400, detail=format_response(False, "Invalid team ID format"))
        
    teams_collection = get_teams_collection()
    result = teams_collection.delete_one({"_id": obj_id})
    
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail=format_response(False, "Team not found"))
        
    return format_response(True, "Team deleted successfully")
