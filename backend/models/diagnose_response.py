from pydantic import BaseModel


class DiagnoseResponse(BaseModel):
    diagnosis : int