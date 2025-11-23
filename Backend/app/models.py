from pydantic import BaseModel
from typing import List, Dict, Any

class QueryRequest(BaseModel):
    userQuery: str

class QueryResponse(BaseModel):
    sql: str
    data: List[Dict[str, Any]]