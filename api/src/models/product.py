from pydantic import BaseModel, Field
from uuid import uuid4


class ProductCreate(BaseModel):
    name: str = Field(..., min_length=1)
    description: str
    price: float = Field(..., gt=0)


class Product(ProductCreate):
    id: str

    @staticmethod
    def create(data: ProductCreate):
        return Product(id=str(uuid4()), **data.dict())