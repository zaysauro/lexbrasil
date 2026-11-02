"""HTTP adapter for the original leis-mcp engine (MIT)."""
from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from leis_mcp.config import Settings
from leis_mcp.catalog import GitRepository, IndexBuilder, PathParser
from leis_mcp.services import LegislationService
from leis_mcp.errors import LeisMcpError

app = FastAPI(title="LexBrasil API", version="0.1.0")
# Configure CORS_ORIGINS with the production web origin.
import os
origins = [x.strip() for x in os.getenv("CORS_ORIGINS", "").split(",") if x.strip()]
app.add_middleware(CORSMiddleware, allow_origins=origins, allow_methods=["GET"], allow_headers=["*"])
_service = None

def service():
    global _service
    if _service is None:
        settings = Settings.from_env()
        repo = GitRepository(settings)
        if not settings.db_path.exists():
            IndexBuilder(settings, repo, PathParser()).build()
        _service = LegislationService.from_settings(settings, repo)
    return _service

def call(fn, *args, **kwargs):
    try:
        return fn(*args, **kwargs)
    except LeisMcpError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

@app.get("/health")
def health():
    return {"ok": True}

@app.get("/normas")
def normas(q: str = Query(min_length=1, max_length=160), limite: int = Query(10, ge=1, le=50)):
    return call(service().find_norms, reference=q, limit=limite)

@app.get("/artigos")
def artigos(norma: str = Query(max_length=160), artigo: str = Query(max_length=30), paragrafo: str | None = None, inciso: str | None = None, alinea: str | None = None):
    return call(service().read_provision, norma, artigo, paragrafo, inciso, alinea)

@app.get("/texto")
def texto(q: str = Query(min_length=3, max_length=160), norma: str | None = None, limite: int = Query(20, ge=1, le=50)):
    return call(service().search_text, q, norm=norma, limit=limite)

@app.get("/status")
def status():
    return service().status()
