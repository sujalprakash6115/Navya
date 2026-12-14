from motor.motor_asyncio import AsyncIOMotorClient
from app.core.config import settings

client: AsyncIOMotorClient | None = None
database = None


async def connect_to_mongo() -> None:
    """Connect to MongoDB and ensure basic indexes exist."""
    global client, database
    client = AsyncIOMotorClient(settings.mongodb_url)
    database = client[settings.database_name]

    # Verify connectivity
    await client.admin.command("ping")

    # Helpful indexes for the Products resource
    products = database["products"]
    await products.create_index("isActive")
    await products.create_index("gender")
    await products.create_index("category")
    await products.create_index([("name", "text"), ("description", "text"), ("brand", "text")])
    await products.create_index("createdAt")


async def close_mongo_connection() -> None:
    global client
    if client is not None:
        client.close()
        client = None


def get_database():
    if database is None:
        raise RuntimeError("Database is not connected. Check application startup.")
    return database
