from pydantic import BaseModel
from fastapi import FastAPI
import json
import os

app = FastAPI()

class Cafe(BaseModel):
    id: int
    name: str
    location: str
    has_wifi: bool
    coffee_price: int

class CafeCreate(BaseModel):
    id: int
    name: str
    location: str
    has_wifi: bool
    coffee_price: int    

class CafeUpdate(BaseModel):
    name: str
    location: str
    has_wifi: bool
    coffee_price: int      

def get_file_path() -> list:
    cur_path = os.path.dirname(__file__)
    return os.path.join(cur_path, "cafes.json")

def read_json_file() -> list:
     file_path = get_file_path()
     with open(file_path, "r", encoding="utf-8") as file:
          return json.load(file)
     
def write_json_file(data: list) -> None:    
     file_path = get_file_path()
     with open(file_path, "w", encoding="utf-8") as file:
          json.dump(data, file, indent=4)

@app.get("/cafes")
def get_cafes():
     return read_json_file()

@app.get("/cafes/{cafe_id}")
def get_cafe(cafe_id: int):
    cafes = read_json_file()
    for cafe in cafes:
        if cafe["id"] == cafe_id:
            return cafe
    return {"error": "Cafe not found"}

@app.post("/cafes")
def post_cafe(cafe: Cafe):
    cafes = read_json_file()

    new_id = max([c["id"] for c in cafes], default=0) + 1
    new_cafe = cafe.model_dump()
    new_cafe["id"] = new_id

    cafes.append(new_cafe)
    write_json_file(cafes)

    return {"message": "Cafe added successfully", "cafe": new_cafe}       

@app.put("/cafes/{cafe_id}")
def update_cafe(cafe_id: int, updated_cafe: CafeUpdate):
    cafes = read_json_file()

    for index, cafe in enumerate(cafes):
         if cafe["id"] == cafe_id:
              cafes[index] = {"id": cafe_id,
                              **updated_cafe.model_dump()
                              }
              write_json_file(cafes)
              print(updated_cafe)
              print(updated_cafe.model_dump())
              print(type(updated_cafe))
              print(type(updated_cafe.model_dump()))
              
              return {"message": "Cafe updated successfully"}
    return {"error": "Cafe not found"}

@app.delete("/cafes/{cafe_id}")
def delete_cafe(cafe_id: int):
     cafes = read_json_file()
     
     filtered_cafes = [cafe for cafe in cafes if cafe["id"] != cafe_id]
     
     if len(filtered_cafes) == len(cafes):
        return {"error": "Cafe not found"}
     
     write_json_file(filtered_cafes)
     return {"message": "Cafe deleted successfully"}

@app.get("/cafes/search/{location}")
def search_cafe(location: str):
        cafes = read_json_file()

        results = [
             cafe for cafe in cafes
             if cafe["location"].lower() == location.lower()
             ]

        if not results:
            return {"error": "Cafe not found"}
        
        return results
