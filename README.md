# NAVYA — A New Way to Style

Modern clothing e-commerce starter focused on **Men**, **Women**, and **Kids**.

**Stack:** React + Vite · FastAPI · MongoDB

---

## Features

- Full product catalogue with search, category & gender filters
- Dedicated routes: `/men`, `/women`, `/kids`, `/products`, `/products/:id`
- Loading, error, empty and 404 states
- Soft-delete products, create / update via API
- ~70 products each for Men & Women, ~60 for Kids (seeded locally, no external product API)
- Placeholder product images (stable via picsum.photos seeds)
- Docker Compose one-command local stack
- Clean editorial UI

---

## Quick start with Docker (recommended)

```bash
# From the project root (Navya/)
docker compose up --build
```

| Service   | URL                          |
|-----------|------------------------------|
| Frontend  | http://localhost:5173        |
| API       | http://localhost:8000        |
| API docs  | http://localhost:8000/docs   |
| MongoDB   | localhost:27017              |

**Seed the catalogue** (run once, or whenever you want a fresh set):

```bash
docker compose exec backend python seed_products.py

# Force wipe + re-seed:
docker compose exec -e CLEAR_EXISTING=1 backend python seed_products.py
```

You should see counts similar to:

```
Inserted 200 products into 'navya_db.products'
  Men: 70  |  Women: 70  |  Kids: 60
```

---

## Local setup (without Docker)

### Prerequisites

- Python 3.11+
- Node.js 18+
- MongoDB 6+ running locally (or a free MongoDB Atlas cluster)

### 1. Backend

```bash
cd backend
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt

cp .env.example .env
# Edit .env if your MongoDB URL is not mongodb://localhost:27017

uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

In another terminal (venv still active):

```bash
cd backend
CLEAR_EXISTING=1 python seed_products.py
```

### 2. Frontend

```bash
cd frontend
npm install
cp .env.example .env
# VITE_API_URL=http://127.0.0.1:8000/api

npm run dev
```

Open http://localhost:5173

---

## Product counts (after seed)

| Section | Approx. count |
|---------|---------------|
| Men     | 70            |
| Women   | 70            |
| Kids    | 60            |
| **Total** | **~200**   |

Products are defined **manually** in `backend/seed_products.py` (no external product APIs). Each product has:

- name, description, brand, category, gender
- price + optional discountPrice
- size/color variants with stock
- a stable placeholder image URL

---

## Frontend ↔ API

| Screen            | Route              | API                                      |
|-------------------|--------------------|------------------------------------------|
| All products      | `/products`        | `GET /api/products`                      |
| Men / Women / Kids| `/men` `/women` `/kids` | `GET /api/products?gender=…`        |
| Product detail    | `/products/:id`    | `GET /api/products/{id}`                 |

**Query params:** `category`, `gender`, `search`, `limit` (default 100), `skip`

**Write endpoints (dev):** `POST /api/products`, `PATCH /api/products/{id}`, `DELETE /api/products/{id}` (soft delete)

Interactive docs: http://localhost:8000/docs

---

## Screenshots

After seeding and opening the app you should see:

1. **Home** — hero + Men / Women / Kids category cards  
2. **Men / Women / Kids** — grid of product cards with images, brand, name, price  
3. **Product detail** — image, description, variants, price  
4. **Search / empty / error** states work as expected  

> Tip: take your own screenshots after `docker compose up` + seed and drop them into a `docs/screenshots/` folder if you need them for submission.

---

## Deployment notes

### Option A — Docker on any VPS / Railway / Render / Fly.io

1. Push the repo.
2. Set environment variables:
   - `MONGODB_URL` → your MongoDB Atlas connection string (recommended for production)
   - `DATABASE_NAME=navya_db`
   - `FRONTEND_ORIGIN` → your frontend public URL
3. Build & run the backend container; serve the frontend as a static build (`npm run build` → host `dist/`) or keep the Vite container for demos.
4. Run the seed once against the production MongoDB:

   ```bash
   CLEAR_EXISTING=1 python seed_products.py
   ```

### Option B — MongoDB Atlas + separate frontend/backend hosts

- Backend: any Python host that supports FastAPI (Render, Railway, Fly, a small VPS).
- Frontend: Vercel / Netlify / Cloudflare Pages (static export of the Vite build).
- Point `VITE_API_URL` at the public backend URL at **build time**.
- Point `FRONTEND_ORIGIN` at the public frontend URL so CORS works.

### Important production checklist

- [ ] Use MongoDB Atlas (or managed Mongo) — do not expose a local MongoDB.
- [ ] Restrict CORS to your real frontend origin.
- [ ] Add authentication before exposing write endpoints publicly.
- [ ] Never commit real `.env` files or secrets.

---

## Project structure

```
Navya/
├── backend/
│   ├── app/
│   │   ├── core/config.py
│   │   ├── routes/products.py
│   │   ├── schemas/product.py
│   │   ├── database.py
│   │   └── main.py
│   ├── seed_products.py      # ~200 hand-crafted products
│   ├── requirements.txt
│   ├── Dockerfile
│   └── .env.example
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── services/api.js
│   │   └── styles.css
│   ├── package.json
│   ├── Dockerfile
│   └── .env.example
├── docs/architecture.md
├── docker-compose.yml
└── README.md
```

---

## Notes

- Product data lives in MongoDB. An empty database shows a friendly empty state.
- Images use `https://picsum.photos/seed/...` so they work offline from any CDN and require no API keys.
- Write endpoints are open for development only — protect them before public deploy.
- Cart, wishlist, auth and checkout are planned for later phases (UI links are present as placeholders).

---

**NAVYA — A New Way to Style**
