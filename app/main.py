from fastapi import FastAPI
from app.routers.index_router import router as index_router
from app.routers.search_router import router as search_router

app = FastAPI(title="Qdrant Keyword Semantic Search")

app.include_router(index_router)
app.include_router(search_router)
