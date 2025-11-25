from qdrant_client import QdrantClient, models
from qdrant_client.models import VectorParams, Distance, PointStruct
from app.config import settings
import uuid

class QdrantService:

    def __init__(self, client: QdrantClient):
        self.client = client
        self.collection = settings.collection_name
        self._ensure_collection()

    def _ensure_collection(self):
        try:
            self.client.get_collection(self.collection)
        except Exception:  # si no existe, crea la colección
            self.client.create_collection(
                collection_name=self.collection,
                vectors_config=VectorParams(
                    size=384,
                    distance=Distance.COSINE
                )
            )

    def index(self, vector: list, payload: dict):
        self.client.upsert(
            collection_name=self.collection,
            points=[
                PointStruct(
                    id=str(uuid.uuid4()),
                    vector=vector,
                    payload=payload
                )
            ]
        )

    def search(self, vector: list, limit: int, filter_payload: dict = None):
        """
        Realiza búsqueda por vector usando query_points (Qdrant 1.16+)
        filter_payload: diccionario opcional para filtrar por payload.
        """
        qdrant_filter = None
        if filter_payload:
            qdrant_filter = models.Filter(
                must=[
                    models.FieldCondition(
                        key=key,
                        match=models.MatchValue(value=value)
                    ) for key, value in filter_payload.items()
                ]
            )

        return self.client.query_points(
            collection_name=self.collection,
            query=vector,
            query_filter=qdrant_filter,
            limit=limit,
            search_params=models.SearchParams(hnsw_ef=128, exact=False),
            with_vectors=True
        )

