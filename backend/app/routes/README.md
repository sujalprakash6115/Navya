# API Routes

## Products (complete resource)

| Method | Path | Description |
|--------|------|-------------|
| GET | `/api/products` | List active products (filters: category, gender, search, limit, skip) |
| GET | `/api/products/{id}` | Get one product by ID |
| POST | `/api/products` | Create a product (validated) |
| PATCH | `/api/products/{id}` | Partial update |
| DELETE | `/api/products/{id}` | Soft-delete (sets `isActive=false`) |

All write operations perform Pydantic validation.  
`discountPrice` must be less than `price`.  
`gender` is restricted to `Men | Women | Kids`.
