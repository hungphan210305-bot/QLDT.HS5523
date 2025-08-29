
from fastapi import APIRouter

router = APIRouter(tags=["Health"])

@router.get("/healthz")
def health():
    return {"status":"ok"}
