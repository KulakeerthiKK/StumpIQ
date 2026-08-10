from typing import Any, Dict

def convert_objectid_to_str(document: Dict[str, Any]) -> Dict[str, Any]:
    """
    Convert MongoDB ObjectId to string for JSON serialization.
    Changes '_id' to 'id'.
    """
    if document and '_id' in document:
        document['id'] = str(document['_id'])
        del document['_id']
    return document

def format_response(success: bool, message: str = "", data: Any = None, **kwargs) -> Dict[str, Any]:
    """
    Standardize API response format.
    """
    response = {"success": success}
    if message:
        response["message"] = message
    if data is not None:
        response["data"] = data
    response.update(kwargs)
    return response
