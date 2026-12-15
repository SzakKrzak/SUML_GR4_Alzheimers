from fastapi import FastAPI

app = FastAPI()


@app.get("/")
async def root():
    return {"message": "Hello World"}

@app.post("/diagnose")
async def diagnose():
    return {"Diagnosis" : 1}

@app.get("/diagnose")
async def diagnose():
    return {"Diagnosis" : 1}