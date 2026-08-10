from fastapi import APIRouter, HTTPException, status
from models.user_model import UserRegister, UserLogin
from database.collections import get_users_collection
from utils.helpers import format_response, convert_objectid_to_str
from datetime import datetime

router = APIRouter()

@router.post("/register", status_code=status.HTTP_201_CREATED)
def register_user(user: UserRegister):
    users_collection = get_users_collection()
    
    # Check if user already exists
    if users_collection.find_one({"email": user.email}):
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT, 
            detail=format_response(False, "Email already registered")
        )
    if users_collection.find_one({"username": user.username}):
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT, 
            detail=format_response(False, "Username already taken")
        )
        
    user_dict = user.model_dump()
    user_dict["created_at"] = datetime.utcnow().isoformat()
    
    # Do NOT hash the password for this specific college project
    result = users_collection.insert_one(user_dict)
    
    new_user = users_collection.find_one({"_id": result.inserted_id})
    new_user = convert_objectid_to_str(new_user)
    
    # Do not return the password
    if "password" in new_user:
        del new_user["password"]
        
    return format_response(True, "User registered successfully", user=new_user)


@router.post("/login")
def login_user(user: UserLogin):
    users_collection = get_users_collection()
    
    # Find user by email
    db_user = users_collection.find_one({"email": user.email})
    
    if not db_user or db_user["password"] != user.password:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, 
            detail=format_response(False, "Invalid email or password")
        )
        
    db_user = convert_objectid_to_str(db_user)
    
    # Do not return the password
    if "password" in db_user:
        del db_user["password"]
        
    return format_response(True, "Login successful", user=db_user)
