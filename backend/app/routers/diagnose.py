from fastapi import APIRouter

from backend.models.diagnose_response import DiagnoseResponse
from backend.models.patient_input import PatientInput

router = APIRouter()


@router.post("/predict/", tags=["diagnose"], response_model=DiagnoseResponse)
async def diagnose(items: PatientInput):
    return DiagnoseResponse(
        diagnosis=1
    )
