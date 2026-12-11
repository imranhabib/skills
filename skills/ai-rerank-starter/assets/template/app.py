from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.responses import FileResponse
from fastembed.rerank.cross_encoder import TextCrossEncoder
from pydantic import BaseModel, ConfigDict, Field, model_validator

ROOT = Path(__file__).resolve().parent
MODEL = "Xenova/ms-marco-MiniLM-L-6-v2"


class Candidate(BaseModel):
    id: str = Field(max_length=64, pattern=r"\S")
    text: str = Field(max_length=2000, pattern=r"\S")


class RerankInput(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    query: str = Field(min_length=1, max_length=200)
    candidates: list[Candidate] = Field(min_length=1, max_length=20)

    @model_validator(mode="after")
    def check_candidate_ids(self):
        if len({candidate.id for candidate in self.candidates}) != len(self.candidates):
            raise ValueError("Candidate IDs must be unique.")
        return self


class RankedCandidate(Candidate):
    score: float


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.reranker = TextCrossEncoder(model_name=MODEL, threads=2)
    yield


app = FastAPI(title="Rerank Starter", lifespan=lifespan)


@app.get("/", include_in_schema=False)
def home():
    return FileResponse(ROOT / "index.html")


@app.get("/api/example", include_in_schema=False)
def example():
    return FileResponse(ROOT / "example.json")


@app.post("/api/rerank")
def rerank(data: RerankInput, request: Request) -> list[RankedCandidate]:
    texts = [candidate.text for candidate in data.candidates]
    scores = request.app.state.reranker.rerank(data.query, texts)
    ranked = [
        RankedCandidate(id=candidate.id, text=candidate.text, score=float(score))
        for candidate, score in zip(data.candidates, scores, strict=True)
    ]
    return sorted(ranked, key=lambda candidate: candidate.score, reverse=True)
