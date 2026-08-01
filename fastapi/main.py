from fastapi import FastAPI

app=FastAPI()

@app.get("/api")

def first ():
    return{"message":"Hello World"}
