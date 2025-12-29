from typing import Union
from fastapi import FastAPI

listOfItems = {
    1:"Hello",
    2:"Piyush",
    3:"Lol",
    4:"Lol 2"
}

app = FastAPI()

@app.get("/check")
def get_check():
    return {"Hello World!"}


@app.get("/get/items/{items_id}")
def get_element_by_item_id(items_id : int):


    return {"item_id": listOfItems.get(items_id)}
