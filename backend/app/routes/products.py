from bson import ObjectId
from datetime import datetime, timezone
from fastapi import APIRouter, HTTPException, Query, status
from app.database import get_database
from app.schemas.product import (
    ProductCreate,
    ProductUpdate,
    ProductOut,
    product_document,
    serialize_product,
)

router = APIRouter(prefix="/products", tags=["Products"])


def _validate_object_id(product_id: str) -> ObjectId:
    if not ObjectId.is_valid(product_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid product ID format",
        )
    return ObjectId(product_id)


@router.get(
    "",
    response_model=list[ProductOut],
    summary="List products",
    description="Return active products with optional filtering and search.",
)
async def list_products(
    category: str | None = Query(default=None, max_length=60),
    gender: str | None = Query(default=None, max_length=20),
    search: str | None = Query(default=None, max_length=80),
    limit: int = Query(default=100, ge=1, le=200),
    skip: int = Query(default=0, ge=0),
):
    query: dict = {"isActive": True}

    if category:
        query["category"] = {"$regex": category.strip(), "$options": "i"}
    if gender:
        query["gender"] = {"$regex": f"^{gender.strip()}$", "$options": "i"}
    if search:
        term = search.strip()
        query["$or"] = [
            {"name": {"$regex": term, "$options": "i"}},
            {"brand": {"$regex": term, "$options": "i"}},
            {"description": {"$regex": term, "$options": "i"}},
            {"category": {"$regex": term, "$options": "i"}},
        ]

    cursor = (
        get_database()["products"]
        .find(query)
        .sort("createdAt", -1)
        .skip(skip)
        .limit(limit)
    )
    return [serialize_product(item) async for item in cursor]


@router.get(
    "/{product_id}",
    response_model=ProductOut,
    summary="Get a single product",
)
async def get_product(product_id: str):
    oid = _validate_object_id(product_id)
    item = await get_database()["products"].find_one(
        {"_id": oid, "isActive": True}
    )
    if item is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found",
        )
    return serialize_product(item)


@router.post(
    "",
    response_model=ProductOut,
    status_code=status.HTTP_201_CREATED,
    summary="Create a product",
    description=(
        "Create a new product. "
        "This endpoint is intended for development / admin use. "
        "Add authentication and role checks before production."
    ),
)
async def create_product(product: ProductCreate):
    doc = product_document(product)
    result = await get_database()["products"].insert_one(doc)
    created = await get_database()["products"].find_one(
        {"_id": result.inserted_id}
    )
    return serialize_product(created)


@router.patch(
    "/{product_id}",
    response_model=ProductOut,
    summary="Update a product",
)
async def update_product(product_id: str, payload: ProductUpdate):
    oid = _validate_object_id(product_id)
    updates = payload.model_dump(exclude_unset=True)

    if not updates:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="No fields provided for update",
        )

    # Business rule: if both price and discountPrice end up set, discount must be lower
    existing = await get_database()["products"].find_one({"_id": oid})
    if existing is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found",
        )

    new_price = updates.get("price", existing.get("price"))
    new_discount = updates.get("discountPrice", existing.get("discountPrice"))
    if new_discount is not None and new_price is not None and new_discount >= new_price:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="discountPrice must be less than price",
        )

    updates["updatedAt"] = datetime.now(timezone.utc)

    result = await get_database()["products"].find_one_and_update(
        {"_id": oid},
        {"$set": updates},
        return_document=True,
    )
    return serialize_product(result)


@router.delete(
    "/{product_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Soft-delete a product",
    description="Sets isActive=false instead of removing the document.",
)
async def delete_product(product_id: str):
    oid = _validate_object_id(product_id)
    result = await get_database()["products"].update_one(
        {"_id": oid, "isActive": True},
        {
            "$set": {
                "isActive": False,
                "updatedAt": datetime.now(timezone.utc),
            }
        },
    )
    if result.matched_count == 0:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found or already inactive",
        )
    return None
