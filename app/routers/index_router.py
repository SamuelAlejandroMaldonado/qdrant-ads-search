from fastapi import APIRouter, Depends
from app.models.ad_group import AdGroupIndexRequest
from app.services.embedder import embed
from app.dependencies import get_qdrant_client
from app.services.qdrant_service import QdrantService

router = APIRouter(prefix="/index")

@router.post("/")
def index_ad_group(
    body: AdGroupIndexRequest,
    client = Depends(get_qdrant_client)
):
    qdrant = QdrantService(client)
    vector = embed(body.keyword)

    qdrant.index(
        vector=vector,
        payload={
            "keyword": body.keyword,
            "ad_group_id": body.ad_group_id
        }
    )

    return {"status": "indexed", "keyword": body.keyword}
