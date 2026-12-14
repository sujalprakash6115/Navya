from datetime import datetime, timezone
from typing import Literal
from pydantic import BaseModel, Field, field_validator, model_validator, ConfigDict


class ProductVariant(BaseModel):
    size: str = Field(min_length=1, max_length=20)
    color: str = Field(min_length=1, max_length=40)
    stock: int = Field(ge=0, description="Available quantity for this size/color")


class ProductBase(BaseModel):
    name: str = Field(min_length=2, max_length=120)
    description: str = Field(default="", max_length=2000)
    brand: str = Field(default="NAVYA", min_length=1, max_length=80)
    category: str = Field(min_length=1, max_length=60)
    gender: Literal["Men", "Women", "Kids"]
    price: float = Field(gt=0, description="Original price in INR")
    discountPrice: float | None = Field(default=None, gt=0)
    images: list[str] = Field(default_factory=list, max_length=12)
    variants: list[ProductVariant] = Field(default_factory=list)
    isActive: bool = True

    @field_validator("name", "brand", "category")
    @classmethod
    def strip_whitespace(cls, v: str) -> str:
        return v.strip()

    @model_validator(mode="after")
    def validate_discount(self):
        if self.discountPrice is not None and self.discountPrice >= self.price:
            raise ValueError("discountPrice must be less than price")
        return self


class ProductCreate(ProductBase):
    """Payload for creating a new product."""
    pass


class ProductUpdate(BaseModel):
    """Partial update — all fields optional."""
    name: str | None = Field(default=None, min_length=2, max_length=120)
    description: str | None = Field(default=None, max_length=2000)
    brand: str | None = Field(default=None, min_length=1, max_length=80)
    category: str | None = Field(default=None, min_length=1, max_length=60)
    gender: Literal["Men", "Women", "Kids"] | None = None
    price: float | None = Field(default=None, gt=0)
    discountPrice: float | None = Field(default=None, gt=0)
    images: list[str] | None = Field(default=None, max_length=12)
    variants: list[ProductVariant] | None = None
    isActive: bool | None = None

    @field_validator("name", "brand", "category")
    @classmethod
    def strip_whitespace(cls, v: str | None) -> str | None:
        return v.strip() if isinstance(v, str) else v


class ProductOut(ProductBase):
    """Public product representation returned by the API."""
    id: str
    createdAt: datetime
    updatedAt: datetime | None = None

    model_config = ConfigDict(from_attributes=True)


def product_document(product: ProductCreate) -> dict:
    """Convert a validated create schema into a MongoDB document."""
    data = product.model_dump()
    now = datetime.now(timezone.utc)
    data["createdAt"] = now
    data["updatedAt"] = now
    return data


def serialize_product(document: dict) -> dict:
    """Convert a MongoDB document into an API-friendly dict."""
    doc = dict(document)
    doc["id"] = str(doc.pop("_id"))
    return doc
