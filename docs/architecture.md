# NAVYA — A New Way to Style
## Architecture Document

**Version:** 1.1 · Products API complete  
**Stack:** React + Vite · FastAPI · MongoDB

---

### 1. Product Idea

**NAVYA** is a clothing-first e-commerce experience designed for people who want style without the noise of a giant general marketplace.

It unites **Men’s**, **Women’s**, and **Kids’** fashion in one clean, editorial destination. Shoppers can discover curated collections, filter by fit and preference, save favourites, build a cart, and complete purchases with clarity and confidence.

**Tagline**  
*A New Way to Style*

**Vision**  
Make finding and buying clothing online feel simple, beautiful, and personal — not overwhelming.

**Core value proposition**
- Focused exclusively on clothing and fashion
- Clear organisation by audience (Men / Women / Kids)
- Fast discovery through search, filters, and visual merchandising
- Account features that respect the customer (cart, wishlist, order history)
- Admin tools that keep the catalogue accurate and stock reliable

**Primary user roles**

| Role | Capabilities |
|------|--------------|
| **Guest** | Browse, search, view product details |
| **Customer** | Account, cart, wishlist, checkout, order tracking |
| **Admin** | Product & inventory management, order status updates |

---

### 2. Technology Stack

| Layer | Choice | Why |
|-------|--------|-----|
| Frontend | React + Vite | Fast development, modern component model, excellent DX |
| Styling | Custom CSS (premium editorial system) | Lightweight, full design control; Tailwind optional later |
| Backend | Python + FastAPI | High performance, automatic OpenAPI docs, clean async support |
| Database | MongoDB | Flexible documents for product variants, easy iteration |
| HTTP Client | Axios | Simple, reliable frontend ↔ API communication |
| Source Control | Git + GitHub | Collaboration and submission |

---

### 3. Data Models

All collections live in MongoDB. Every document has an `_id` (ObjectId). Sensitive fields (passwords) are stored only as hashes.

#### User
```json
{
  "_id": "ObjectId",
  "name": "string",
  "email": "string (unique)",
  "passwordHash": "string",
  "role": "customer | admin",
  "addresses": [
    {
      "label": "Home",
      "line1": "string",
      "city": "string",
      "state": "string",
      "pincode": "string",
      "phone": "string"
    }
  ],
  "createdAt": "ISODate"
}
```

#### Product
```json
{
  "_id": "ObjectId",
  "name": "Classic Cotton Shirt",
  "description": "Everyday cotton shirt with a clean silhouette.",
  "brand": "NAVYA",
  "category": "Shirts",
  "gender": "Men | Women | Kids",
  "price": 1299,
  "discountPrice": 999,
  "images": ["/images/classic-shirt.jpg"],
  "variants": [
    { "size": "M", "color": "Black", "stock": 12 },
    { "size": "L", "color": "Black", "stock": 8 }
  ],
  "isActive": true,
  "createdAt": "ISODate"
}
```

#### Cart
```json
{
  "_id": "ObjectId",
  "userId": "ObjectId",
  "items": [
    {
      "productId": "ObjectId",
      "size": "M",
      "color": "Black",
      "quantity": 2
    }
  ],
  "updatedAt": "ISODate"
}
```

#### Order
```json
{
  "_id": "ObjectId",
  "userId": "ObjectId",
  "items": [
    {
      "productId": "ObjectId",
      "productName": "Classic Cotton Shirt",
      "size": "M",
      "color": "Black",
      "quantity": 2,
      "unitPrice": 999
    }
  ],
  "shippingAddress": { "...": "..." },
  "subtotal": 1998,
  "discount": 0,
  "totalAmount": 1998,
  "paymentMethod": "COD | Online",
  "paymentStatus": "Pending | Paid | Failed",
  "orderStatus": "Placed | Confirmed | Shipped | Delivered | Cancelled",
  "createdAt": "ISODate"
}
```

#### Wishlist
```json
{
  "_id": "ObjectId",
  "userId": "ObjectId",
  "productIds": ["ObjectId"]
}
```

#### Review
```json
{
  "_id": "ObjectId",
  "userId": "ObjectId",
  "productId": "ObjectId",
  "rating": 5,
  "comment": "Great fit and quality",
  "createdAt": "ISODate"
}
```

**Important data rules**
- Never store plain-text passwords.
- Keep stock at the **variant** level (size + colour).
- Snapshot product name, variant, and unit price inside every order item so historical orders stay accurate even if the catalogue changes later.

---

### 4. API Routes

Base path: `/api`

| Method | Endpoint | Status | Purpose |
|--------|----------|--------|---------|
| GET | `/health` | ✅ Implemented | Health check |
| GET | `/products` | ✅ Complete | List / filter / search products |
| GET | `/products/{id}` | ✅ Complete | Single product details |
| POST | `/products` | ✅ Complete | Create product (validated) |
| PATCH | `/products/{id}` | ✅ Complete | Partial update |
| DELETE | `/products/{id}` | ✅ Complete | Soft-delete (isActive=false) |
| POST | `/auth/register` | Planned | Customer registration |
| POST | `/auth/login` | Planned | Login + JWT |
| GET | `/auth/me` | Planned | Current user profile |
| GET | `/cart` | Planned | View cart |
| POST | `/cart/items` | Planned | Add item |
| PATCH | `/cart/items/{id}` | Planned | Update quantity |
| DELETE | `/cart/items/{id}` | Planned | Remove item |
| GET | `/wishlist` | Planned | View wishlist |
| POST | `/wishlist/items/{productId}` | Planned | Add to wishlist |
| DELETE | `/wishlist/items/{productId}` | Planned | Remove from wishlist |
| POST | `/orders` | Planned | Place order |
| GET | `/orders` | Planned | Customer order history |
| GET | `/orders/{id}` | Planned | Order details |
| POST | `/products/{id}/reviews` | Planned | Submit review |
| GET | `/admin/orders` | Planned | Admin order list |
| PATCH | `/admin/orders/{id}/status` | Planned | Update order status |

**Security principles**
- Authenticate private routes with JWT (or session).
- Authorise by role (customer vs admin).
- Validate stock and calculate totals **on the server**.
- Never trust client-side price or stock data.

---

### 5. Frontend Screens

| Screen | Route | Description |
|--------|-------|-------------|
| Home | `/` | Hero, category tiles, brand statement |
| All Clothing | `/products` | Searchable / filterable product grid |
| Men’s | `/men` | Men’s collection |
| Women’s | `/women` | Women’s collection |
| Kids’ | `/kids` | Kids’ collection |
| Product Detail | `/products/:id` | Images, price, variants, add-to-cart |
| Cart | `/cart` | Line items + summary |
| Wishlist | `/wishlist` | Saved products |
| Checkout | `/checkout` | Address + payment method |
| Login | `/login` | Sign in |
| Register | `/register` | Create account |
| My Orders | `/orders` | Order history |
| Profile | `/profile` | Personal details & addresses |
| Admin Dashboard | `/admin` | Overview |
| Admin Products | `/admin/products` | Catalogue management |
| Admin Orders | `/admin/orders` | Order management |

---

### 6. Starter Repository Structure

```text
Navya/
├── frontend/                 # React + Vite application
│   ├── public/
│   └── src/
│       ├── components/       # Navbar, ProductCard…
│       ├── pages/            # Home, Products, collections…
│       ├── services/         # API client
│       ├── App.jsx
│       ├── main.jsx
│       └── styles.css
├── backend/                  # FastAPI application
│   └── app/
│       ├── core/             # Settings
│       ├── routes/           # API routers
│       ├── schemas/          # Pydantic models
│       ├── database.py
│       └── main.py
├── docs/
│   └── architecture.md       # This document
├── README.md
└── .gitignore
```

---

### 7. Development Roadmap

1. **Foundation** — Responsive home, product listing, basic API, MongoDB connection  
2. **Discovery** — Filters, search, collection pages, product detail page  
3. **Identity** — Registration, login, JWT, role-based access  
4. **Commerce** — Cart, wishlist, stock checks  
5. **Checkout** — Address, order creation, order history  
6. **Admin** — Product CRUD, inventory, order status  
7. **Polish** — Validation, error states, responsive refinement, performance  
8. **Launch** — Environment configuration, deployment, monitoring

---

### 8. Non-Functional Goals

- **Performance** — Fast first paint, efficient product queries, pagination-ready
- **Security** — Hashed passwords, protected admin routes, input validation
- **Usability** — Clear empty states, helpful error messages, mobile-first layout
- **Maintainability** — Clean separation of frontend / API / data layers
- **Extensibility** — Easy to add payment gateway, reviews, recommendations later

---

### 9. Conclusion

NAVYA is intentionally focused: a modern clothing storefront with a clean architecture and a clear path from starter to full e-commerce platform.

The current repository delivers the **product idea**, **data models**, **API foundation**, **frontend screens**, and a working **starter codebase**. Subsequent phases will add authentication, cart, checkout, and admin capabilities while preserving the same clean separation of concerns.

**NAVYA — A New Way to Style.**
