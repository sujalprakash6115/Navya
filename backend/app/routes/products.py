from bson import ObjectId
from fastapi import APIRouter, HTTPException, Query, status
from app.database import get_database
from app.schemas.product import ProductCreate, product_document

router = APIRouter(prefix="/products", tags=["Products"])


def serialize_product(document: dict) -> dict:
    document["id"] = str(document.pop("_id"))
    return document


@router.get("")
async def list_products(
    category: str | None = None,
    gender: str | None = None,
    search: str | None = Query(default=None, max_length=80),
    limit: int = Query(default=24, ge=1, le=100),
):
    query: dict = {"isActive": True}
    if category:
        query["category"] = {"$regex": category, "$options": "i"}
    if gender:
        query["gender"] = {"$regex": gender, "$options": "i"}
    if search:
        query["$or"] = [
            {"name": {"$regex": search, "$options": "i"}},
            {"brand": {"$regex": search, "$options": "i"}},
            {"description": {"$regex": search, "$options": "i"}},
        ]

    cursor = get_database()["products"].find(query).limit(limit)
    return [serialize_product(item) async for item in cursor]


@router.get("/{product_id}")
async def get_product(product_id: str):
    if not ObjectId.is_valid(product_id):
        raise HTTPException(status_code=400, detail="Invalid product ID")
    item = await get_database()["products"].find_one(
        {"_id": ObjectId(product_id), "isActive": True}
    )
    if item is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return serialize_product(item)


@router.post("", status_code=status.HTTP_201_CREATED)
async def create_product(product: ProductCreate):
    # Development-only endpoint: add authentication and admin authorization before deployment.
    result = await get_database()["products"].insert_one(product_document(product))
    created = await get_database()["products"].find_one({"_id": result.inserted_id})
    return serialize_product(created)
