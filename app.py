from fastapi import FastAPI, Depends
from fastapi.templating import Jinja2Templates
from fastapi import Request

app = FastAPI()
templates = Jinja2Templates(directory="templates")

#Root route
@app.get("/")
def read_root(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.get("/items/")
def items():
    return {"message": "welcome to the items route!"}

@app.get("/items/update/")
def update_items():
    return {"message": "welcome to the items update route!"}


