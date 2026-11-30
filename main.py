from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.get("/items")
def get_items():
    return items

items = [{"id": 1, "name": "one"}, {"id": 2, "name": "two"}]

@app.get("/items/{item_id}")
def get_item(item_id: int):
    for item in items:
        if item["id"] == item_id:
            return item
    return {"error": "Item not found"}

@app.get("/items")
def list_items(page: int=1, limit: int=10):
    return {"page": page, "limit":limit}

@app.post