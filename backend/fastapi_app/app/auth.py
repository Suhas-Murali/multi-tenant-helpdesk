from fastapi import Request, HTTPException, status

async def get_tenant_or_401(request: Request):
    api_key = request.headers.get("x-api-key")
    
    if not api_key:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Missing API key"
        )

    db = request.app.state.mongo
    tenant = await db.tenants.find_one({"api_key": api_key})

    if not tenant:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Invalid API key"
        )

    return tenant
