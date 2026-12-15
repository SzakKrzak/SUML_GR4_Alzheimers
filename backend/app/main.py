from backend.models.diagnose_items import DiagnoseItems
from fastapi import FastAPI


app = FastAPI()


@app.get("/")
async def root():
    return {"message": "Hello World"}

@app.get("/diagnose")
async def diagnose(item: DiagnoseItems):
    print(item)
    return {}
