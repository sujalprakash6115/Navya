from datetime import datetime, timezone
from pydantic import BaseModel, Field, ConfigDict


class ProductVariant(BaseModel):
    size: str
    color: str
    stock: int = Field(ge=0)


class ProductCreate(BaseModel):
    name: str = Field(min_length=2, max_length=120)
    description: str = ""
    brand: str = "NAVYA"
    category: str
    gender: str
    price: float = Field(gt=0)
    discountPrice: float | None = Field(default=None, gt=0)
    images: list[str] = []
    variants: list[ProductVariant] = []
    isActive: bool = True


class ProductOut(ProductCreate):
    id: str
    createdAt: datetime

    model_config = ConfigDict(from_attributes=True)


def product_document(product: ProductCreate) -> dict:
    data = product.model_dump()
    data["createdAt"] = datetime.now(timezone.utc)
    return data
