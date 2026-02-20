from fastapi import APIRouter, Depends
from ..middleware.rate_limiter import rate_limit

router = APIRouter()


@router.post("/protected-action")
async def protected_action(data: dict, _: None = Depends(rate_limit)):
    return {"message": "Action successful"}