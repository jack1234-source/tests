from fastapi import FastAPI, Depends

app = FastAPI()

#Root route
@app.get("/")
def read_root():
    return {"message": "Welcome to the FastAPI application!"}

@app.get("/items/")
def items():
    return {"message": "welcome to the items route!"}

@app.get("/items/update/")
def update_items():
    return {"message": "welcome to the items update route!"}


