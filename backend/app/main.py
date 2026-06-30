from fastapi import FastAPI

app=FastAPI()

@app.get("/")
def home():
    return{
        "project":"Project Sentinel",
        "status":"Backend is running"
    }