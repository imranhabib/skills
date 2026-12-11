import json
from contextlib import asynccontextmanager
from math import sqrt
from pathlib import Path
from typing import Annotated

from fastapi import FastAPI, HTTPException, Query, Request
from fastapi.responses import FileResponse
from fastembed import TextEmbedding

ROOT = Path(__file__).resolve().parent


def unit_vector(embedding):
    values = embedding.tolist()
    norm = sqrt(sum(value * value for value in values))
    return [value / norm for value in values] if norm else values


@asynccontextmanager
async def lifespan(app: FastAPI):
    records = json.loads((ROOT / "records.json").read_text(encoding="utf-8"))
    model = TextEmbedding(model_name="BAAI/bge-small-en-v1.5")
    passages = (f"{record['title']}. {record['text']}" for record in records)
    vectors = (unit_vector(vector) for vector in model.passage_embed(passages))
    app.state.model = model
    app.state.records = list(zip(records, vectors, strict=True))
    yield


app = FastAPI(lifespan=lifespan)


@app.get("/", include_in_schema=False)
def home():
    return FileResponse(ROOT / "index.html")


@app.get("/api/search")
def search(q: Annotated[str, Query(min_length=1, max_length=200)], request: Request):
    query = q.strip()
    if not query:
        raise HTTPException(status_code=422, detail="Enter a search query.")

    query_vector = unit_vector(next(request.app.state.model.query_embed(query)))
    results = [
        {**record, "score": sum(a * b for a, b in zip(query_vector, vector, strict=True))}
        for record, vector in request.app.state.records
    ]
    results.sort(key=lambda record: record["score"], reverse=True)
    return {"results": results}
