# Qdrant Ads Search

A Python project to perform vector-based search for ad keywords using [Qdrant](https://qdrant.tech/).

## Overview

This project allows you to:

- Index ads with vector embeddings and metadata.
- Search ads using vector similarity.
- Filter results by payload attributes like `ad_group_id` or `keyword`.

It is built using:

- Python 3.10+
- [Qdrant Client](https://github.com/qdrant/qdrant-client)
- UUID for unique point IDs
- Optional filtering using Qdrant's payload filters

---

## Installation

1. Clone the repository:

```bash
git clone https://github.com/SamuelAlejandroMaldonado/qdrant-ads-search.git
cd qdrant-ads-search

python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

pip install -r requirements.txt

collection_name = "ads_collection"
qdrant_host = "localhost"
qdrant_port = 6333
```

## Usage

```bash
from app.qdrant_service import QdrantService
from qdrant_client import QdrantClient

client = QdrantClient(host="localhost", port=6333)
qdrant = QdrantService(client)

vector = [0.1, 0.2, 0.3, ...]  # 384-dim vector
payload = {"keyword": "tv, tele, television", "ad_group_id": 476}

qdrant.index(vector, payload)

query_vector = [0.05, -0.02, 0.1, ...]
results = qdrant.search(query_vector, limit=5, filter_payload={"ad_group_id": 476})

for point in results['points']:
    print(point['payload'], point['score'])
```