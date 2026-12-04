from fastapi import FastAPI
from mangum import Mangum

app = FastAPI()
handler = Mangum()

@app.get('/')
async def hello():
    return {'message':"hello from alriyan"}