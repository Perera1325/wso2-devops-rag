from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"message": "WSO2 DevOps RAG System Running"}