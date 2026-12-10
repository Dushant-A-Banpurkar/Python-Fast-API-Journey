from fastapi import FastAPI

app=FastAPI()

@app.get('/')
async def read_root():
    return {"message":"Hello World!"}

@app.get('/greet/{name}')
async def greet_root(name:str) ->dict:
    return {"Message":f"Hello {name}"}