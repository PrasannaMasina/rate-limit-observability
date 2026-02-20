from fastapi import APIRouter, HTTPException
from typing import List
from ..models.product import ProductCreate, Product

router = APIRouter()

DB = []


@router.post("/products", status_code=201)
def create_product(product: ProductCreate):
    new_product = Product.create(product)
    DB.append(new_product)
    return new_product


@router.get("/products", response_model=List[Product])
def list_products():
    return DB