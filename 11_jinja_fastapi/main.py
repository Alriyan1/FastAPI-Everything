from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates


app = FastAPI()

templates = Jinja2Templates(directory="templates")

DOGS = [{"name":"Milo","type":"Goldendoodle"},{"name":"jax","type":"German Shepherd"}]

@app.get('/')
async def name(request:Request):
    return templates.TemplateResponse(
        request=request, name="home.html", context={"name": "alriyan", "dogs": DOGS}
    )