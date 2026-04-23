from fastapi import FastAPI

app = FastAPI()

@app.get('/')
async def root():
    return {'Message': 'This is the inital commit :)'}