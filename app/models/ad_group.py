from pydantic import BaseModel

class AdGroupIndexRequest(BaseModel):
    keyword: str
    ad_group_id: int

class SearchRequest(BaseModel):
    query: str
    limit: int = 5
