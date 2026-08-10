from fastapi import APIRouter, HTTPException, status
from models.match_model import MatchCreate, MatchUpdate
from database.collections import get_matches_collection
from utils.helpers import format_response, convert_objectid_to_str
from bson import ObjectId
from bson.errors import InvalidId
from datetime import datetime

router = APIRouter()

@router.get("/")
def get_all_matches():
    matches_collection = get_matches_collection()
    matches = list(matches_collection.find())
    matches = [convert_objectid_to_str(match) for match in matches]
    return format_response(True, data=matches, count=len(matches))

@router.get("/{match_id}")
def get_match(match_id: str):
    try:
        obj_id = ObjectId(match_id)
    except InvalidId:
        raise HTTPException(status_code=400, detail=format_response(False, "Invalid match ID format"))
        
    matches_collection = get_matches_collection()
    match = matches_collection.find_one({"_id": obj_id})
    
    if not match:
        raise HTTPException(status_code=404, detail=format_response(False, "Match not found"))
        
    return format_response(True, data=convert_objectid_to_str(match))

@router.post("/", status_code=status.HTTP_201_CREATED)
def create_match(match: MatchCreate):
    matches_collection = get_matches_collection()
    
    match_dict = match.model_dump()
    match_dict["created_at"] = datetime.utcnow().isoformat()
    match_dict["updated_at"] = match_dict["created_at"]
    
    result = matches_collection.insert_one(match_dict)
    new_match = matches_collection.find_one({"_id": result.inserted_id})
    
    return format_response(True, "Match created successfully", data=convert_objectid_to_str(new_match))

@router.put("/{match_id}")
def update_match(match_id: str, match_update: MatchUpdate):
    try:
        obj_id = ObjectId(match_id)
    except InvalidId:
        raise HTTPException(status_code=400, detail=format_response(False, "Invalid match ID format"))
        
    matches_collection = get_matches_collection()
    update_data = {k: v for k, v in match_update.model_dump().items() if v is not None}
    
    if not update_data:
        raise HTTPException(status_code=400, detail=format_response(False, "No valid fields provided for update"))
        
    update_data["updated_at"] = datetime.utcnow().isoformat()
    result = matches_collection.update_one({"_id": obj_id}, {"$set": update_data})
    
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail=format_response(False, "Match not found"))
        
    updated_match = matches_collection.find_one({"_id": obj_id})
    return format_response(True, "Match updated successfully", data=convert_objectid_to_str(updated_match))

@router.delete("/{match_id}")
def delete_match(match_id: str):
    try:
        obj_id = ObjectId(match_id)
    except InvalidId:
        raise HTTPException(status_code=400, detail=format_response(False, "Invalid match ID format"))
        
    matches_collection = get_matches_collection()
    result = matches_collection.delete_one({"_id": obj_id})
    
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail=format_response(False, "Match not found"))
        
    return format_response(True, "Match deleted successfully")
