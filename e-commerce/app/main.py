from fastapi import FastAPI, HTTPException, Query, Path
from services.products import get_all_products

app = FastAPI()

@app.get("/")
def root():
    return {"Hello": "World"}


# dynamic routing
@app.get("/get_product_via_id/{product_id}")
def get_product_via_id(
    product_id: str = Path(
        ..., 
        min_length=20,
        max_length=40,
        description="The ID of the product to retrieve"
    )
):
    products = get_all_products()

    product = [p for p in products if p.get("id") == product_id]

    if not product:
        raise HTTPException(status_code=404, detail=f"No Product found with this id={product_id}")
    
    return product[0]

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


