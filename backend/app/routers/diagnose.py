from fastapi import APIRouter

from backend.models.diagnose_response import DiagnoseResponse
from backend.models.diagnose_items import DiagnoseItems

router = APIRouter()


@router.post("/diagnose/", tags=["diagnose"], response_model=DiagnoseResponse)
async def diagnose(items: DiagnoseItems):
    return DiagnoseResponse(
        diagnosis=1
    )
