from pydantic import BaseModel


class DiagnoseResponse(BaseModel):
    risk : int