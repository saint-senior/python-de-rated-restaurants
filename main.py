from db.seed import seed
from db.connection import connect_to_db, close_db_connection

from typing import Union
import json

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# def db():
#     '''Runs seed before starting tests. 
#        Yields a database connection object to be used in tests. 
#        Closes connection to db after tests have ran'''
#     test_db = connect_to_db()
#     seed(test_db, **data)
#     yield test_db
#     close_db_connection(test_db)
class Item(BaseModel):
    restaurant_name: str
    area_id: int
    cuisine: str
    website: str

# with open("db/data/restaurants.json", 'r') as file:
#     data = json.load(file)

# @app.get("/")
# def read_root():
#     # return data
#     return {"message": "all ok"}


# @app.get("/items/{item_id}")
# def read_item(item_id: int, q: Union[str, None] = None):
#     return {"item_id": 5, "q": "query"}

# @app.put("/items/{item_id}")
# def update_item(item_id: int, item: Item):
#     return {"item_name": item.name, "item_id": 2}


restaurants_db = []

@app.post("/api/restaurants")
async def add_restaurant(new_restaurant: Item):
    restaurants_db.append(new_restaurant)
    return {
                "message": "all ok",
                "restaurant": new_restaurant
          }

@app.get("/api/restaurants")
async def get_restaurants():
    return {"restaurants": restaurants_db}

# def add_restaurant(restaurant: dict):
#     # Generate next ID
#     restaurant_ids = [r["restaurant_id"] for r in data["restaurants"]]
#     next_id = max(restaurant_ids, default=0) + 1

#     # Build the complete item
#     restaurant["restaurant_id"] = next_id
#     new_item = Item(**restaurant)  # validates and structures

#     data["restaurants"].append(new_item.dict())
#     return {"restaurant": new_item}

