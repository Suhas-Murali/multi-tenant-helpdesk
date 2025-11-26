from fastapi import APIRouter, Depends, Request
from .auth import get_tenant_or_401

router = APIRouter()

@router.get("/health")
async def health():
    return {"status": "ok"}

@router.post("/chat")
async def chat(request: Request, tenant=Depends(get_tenant_or_401)):
    body = await request.json()
    user_query = body.get("query")

    return {
        "tenant_id": str(tenant["_id"]),
        "reply": f"Received your query: '{user_query}'. (Placeholder until LLM is added)"
    }
