from fastapi import FastAPI
from database import supabase

app = FastAPI()


@app.post("/product")
def add_products(
    id: int,
    name: str,
    discription: str,
    price: int,
    quantity: int
):

    Product = {
        "id": id,
        "name": name,
        "discription": discription,
        "price": price,
        "quantity": quantity
    }

    response = supabase.table("products").insert(Product).execute()
    return response.data


@app.get("/products")
def get_all_products():
    response = supabase.table("products").select("*").execute()
    return response.data


@app.get("/product/{id}")
def get_product_by_id(id: int):
    response = supabase.table("products").select("*").eq("id", id).execute()
    return response.data


@app.put("/product")
def update_product(
    id: int,
    name: str,
    discription: str,
    price: int,
    quantity: int
):

    Product = {
        "name": name,
        "discription": discription,
        "price": price,
        "quantity": quantity
    }

    response = supabase.table("products").update(Product).eq("id", id).execute()
    return response.data


@app.delete("/product")
def delete_product(id: int):
    response = supabase.table("products").delete().eq("id", id).execute()
    return response.data
        

        