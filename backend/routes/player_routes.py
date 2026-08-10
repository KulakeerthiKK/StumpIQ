from fastapi import APIRouter, HTTPException, Query, status
from models.player_model import PlayerCreate, PlayerUpdate
from database.collections import get_players_collection
from utils.helpers import format_response, convert_objectid_to_str
from bson import ObjectId
from bson.errors import InvalidId
from typing import Optional, List
from datetime import datetime

router = APIRouter()

@router.get("/stats/summary")
def get_player_stats_summary():
    players_collection = get_players_collection()
    
    pipeline = [
        {
            "$group": {
                "_id": None,
                "totalPlayers": {"$sum": 1},
                "totalRuns": {"$sum": "$runs"},
                "totalWickets": {"$sum": "$wickets"},
                "batsmen": {"$sum": {"$cond": [{"$eq": ["$role", "Batsman"]}, 1, 0]}},
                "bowlers": {"$sum": {"$cond": [{"$eq": ["$role", "Bowler"]}, 1, 0]}},
                "allRounders": {"$sum": {"$cond": [{"$eq": ["$role", "All-rounder"]}, 1, 0]}},
                "wicketkeepers": {"$sum": {"$cond": [{"$eq": ["$role", "Wicketkeeper"]}, 1, 0]}}
            }
        }
    ]
    
    result = list(players_collection.aggregate(pipeline))
    if not result:
        data = {
            "totalPlayers": 0, "totalRuns": 0, "totalWickets": 0, 
            "batsmen": 0, "bowlers": 0, "allRounders": 0, "wicketkeepers": 0
        }
    else:
        data = result[0]
        if "_id" in data:
            del data["_id"]
            
    return format_response(True, data=data)

@router.get("/top/runs")
def get_top_runs():
    players_collection = get_players_collection()
    players = list(players_collection.find().sort("runs", -1).limit(5))
    players = [convert_objectid_to_str(player) for player in players]
    return format_response(True, data=players)

@router.get("/top/wickets")
def get_top_wickets():
    players_collection = get_players_collection()
    players = list(players_collection.find().sort("wickets", -1).limit(5))
    players = [convert_objectid_to_str(player) for player in players]
    return format_response(True, data=players)

@router.get("/top/strike-rate")
def get_top_strike_rate():
    players_collection = get_players_collection()
    # Need to consider players with minimum runs, but keep it simple as requested
    players = list(players_collection.find().sort("strike_rate", -1).limit(5))
    players = [convert_objectid_to_str(player) for player in players]
    return format_response(True, data=players)

@router.get("/")
def get_all_players(
    search: Optional[str] = None,
    role: Optional[str] = None,
    country: Optional[str] = None,
    team: Optional[str] = None
):
    players_collection = get_players_collection()
    query = {}
    
    if search:
        # Search on multiple fields (case-insensitive)
        query["$or"] = [
            {"name": {"$regex": search, "$options": "i"}},
            {"country": {"$regex": search, "$options": "i"}},
            {"team": {"$regex": search, "$options": "i"}},
            {"role": {"$regex": search, "$options": "i"}}
        ]
        
    if role:
        query["role"] = role
    if country:
        query["country"] = country
    if team:
        query["team"] = team
        
    players = list(players_collection.find(query))
    players = [convert_objectid_to_str(player) for player in players]
    
    return format_response(True, data=players, count=len(players))

@router.get("/{player_id}")
def get_player(player_id: str):
    try:
        obj_id = ObjectId(player_id)
    except InvalidId:
        raise HTTPException(status_code=400, detail=format_response(False, "Invalid player ID format"))
        
    players_collection = get_players_collection()
    player = players_collection.find_one({"_id": obj_id})
    
    if not player:
        raise HTTPException(status_code=404, detail=format_response(False, "Player not found"))
        
    return format_response(True, data=convert_objectid_to_str(player))

@router.post("/", status_code=status.HTTP_201_CREATED)
def create_player(player: PlayerCreate):
    players_collection = get_players_collection()
    
    player_dict = player.model_dump()
    player_dict["created_at"] = datetime.utcnow().isoformat()
    player_dict["updated_at"] = player_dict["created_at"]
    
    result = players_collection.insert_one(player_dict)
    new_player = players_collection.find_one({"_id": result.inserted_id})
    
    return format_response(True, "Player created successfully", data=convert_objectid_to_str(new_player))

@router.put("/{player_id}")
def update_player(player_id: str, player_update: PlayerUpdate):
    try:
        obj_id = ObjectId(player_id)
    except InvalidId:
        raise HTTPException(status_code=400, detail=format_response(False, "Invalid player ID format"))
        
    players_collection = get_players_collection()
    update_data = {k: v for k, v in player_update.model_dump().items() if v is not None}
    
    if not update_data:
        raise HTTPException(status_code=400, detail=format_response(False, "No valid fields provided for update"))
        
    update_data["updated_at"] = datetime.utcnow().isoformat()
    
    result = players_collection.update_one({"_id": obj_id}, {"$set": update_data})
    
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail=format_response(False, "Player not found"))
        
    updated_player = players_collection.find_one({"_id": obj_id})
    return format_response(True, "Player updated successfully", data=convert_objectid_to_str(updated_player))

@router.delete("/{player_id}")
def delete_player(player_id: str):
    try:
        obj_id = ObjectId(player_id)
    except InvalidId:
        raise HTTPException(status_code=400, detail=format_response(False, "Invalid player ID format"))
        
    players_collection = get_players_collection()
    result = players_collection.delete_one({"_id": obj_id})
    
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail=format_response(False, "Player not found"))
        
    return format_response(True, "Player deleted successfully")
