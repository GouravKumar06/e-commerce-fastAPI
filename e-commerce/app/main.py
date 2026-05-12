from fastapi import FastAPI, HTTPException, Query
from services.products import get_all_products

app = FastAPI()

@app.get("/")
def root():
    return {"Hello": "World"}


# dynamic routing
@app.get("/get_product_via_id/{product_id}")
def get_product_via_id(product_id: int):
    products = {
        1: {"name": "Product 1", "price": 9.99},
        2: {"name": "Product 2", "price": 19.99},
        3: {"name": "Product 3", "price": 29.99},
    }
    return products.get(product_id, {"error": "Product not found"})  #dict.get(key,default)


# importing the fucntion from the third file
@app.get("/products")
def get_products():
    return get_all_products()




# get the data for specific Query 
@app.get("/product_name")
def get_product_via_name(
    name: str = Query(
        default=None,
        min_length=1,
        max_length=50,
        description = "Search by product name (case insensitive)"
    ),
    sort_by_price:bool = Query(
        default=False,
        description="Sort products by price"
    ),
    order : str = Query(
        default="asc",
        description="Sort products by asc and desc order"
    ),
    limit:int =  Query(
        default=10,
        ge=1,
        le=50,
        description = "Number of items"
    ),
    page: int = Query(
        default=1,
        ge=1,
        description="Number of pages"
    )
):
    products = get_all_products()
    filterdProducts = []

    if name:
        needle = name.strip().lower()
        filterdProducts = [p for p in products if needle in p.get("name", "").lower()]
    else:
        filterdProducts = products       


    if not filterdProducts:
        raise HTTPException(status_code=404,detail=f"No Product found with this name={name}")
    
    if sort_by_price:
        reverse = order == "desc"
        filterdProducts = sorted(filterdProducts,key=lambda x:x["price"],reverse=reverse)
    

    total = len(filterdProducts)

    start = (page - 1) * limit
    end = start + limit
    filterdProducts = filterdProducts[start : end]

    return {
        "total":total,
        "limit":limit,
        "page":page,
        "items":filterdProducts
    }


