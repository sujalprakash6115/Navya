# Schemas

Pydantic models used for request validation and response serialization.

- `ProductVariant` – size, color, stock
- `ProductCreate` – full create payload with field + model validators
- `ProductUpdate` – partial update (all fields optional)
- `ProductOut` – public response shape (includes `id`, timestamps)
