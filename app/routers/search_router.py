from fastapi import APIRouter, Depends
from app.models.ad_group import SearchRequest
from app.services.embedder import embed
from app.dependencies import get_qdrant_client
from app.services.qdrant_service import QdrantService

router = APIRouter(prefix="/search")

@router.post("/")
def search(
    body: SearchRequest,
    client = Depends(get_qdrant_client)
):
    qdrant = QdrantService(client)
    vector = embed(body.query)
    result = qdrant.search(vector=vector, limit=body.limit)
    return result
