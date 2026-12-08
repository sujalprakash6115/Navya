# NAVYA — A New Way to Style

A clean, clothing-focused e-commerce starter built with **React + Vite** and **FastAPI + MongoDB**.

NAVYA brings men’s, women’s, and kids’ fashion into one editorial shopping experience. This repository contains the architecture document and a working starter that implements the product catalogue foundation.

---

## What you get

| Layer | Status |
|-------|--------|
| Product idea & vision | ✅ Defined |
| Data models | ✅ Defined |
| API routes | ✅ Foundation + roadmap |
| Frontend screens | ✅ Defined + starter UI |
| Working product list API | ✅ Implemented |
| Responsive home & catalogue UI | ✅ Implemented |

---

## Tech stack

- **Frontend:** React 18 + Vite + React Router + Axios
- **Backend:** Python 3.10+ · FastAPI · Motor (async MongoDB)
- **Database:** MongoDB
- **Styling:** Custom editorial CSS system

---

## Project structure

```text
Navya/
├── frontend/                 # React application
├── backend/                  # FastAPI application
├── docs/
│   └── architecture.md       # Full product & technical architecture
├── .gitignore
└── README.md
```

---

## Quick start

### Prerequisites
- Node.js 20+
- Python 3.10+
- MongoDB (local or Atlas)

### 1. Backend

```bash
cd backend
python -m venv .venv

# Windows PowerShell
.venv\Scripts\Activate.ps1

# macOS / Linux
source .venv/bin/activate

pip install -r requirements.txt
cp .env.example .env          # edit MONGODB_URL if needed
uvicorn app.main:app --reload
```

- API: http://127.0.0.1:8000  
- Interactive docs: http://127.0.0.1:8000/docs  

### 2. Frontend

```bash
cd frontend
npm install
npm run dev
```

Open the URL Vite prints (usually http://localhost:5173).

---

## Implemented API routes

| Method | Route | Purpose |
|--------|-------|---------|
| GET | `/api/health` | Health check |
| GET | `/api/products` | List / filter / search products |
| GET | `/api/products/{id}` | Product details |
| POST | `/api/products` | Create product (dev only — protect before production) |

Query parameters supported on list: `category`, `gender`, `search`, `limit`.

---

## Architecture

See the full document:  
**[docs/architecture.md](docs/architecture.md)**

It covers:
- Product idea & positioning
- Complete data models (User, Product, Cart, Order, Wishlist, Review)
- Full API route map (implemented + planned)
- Frontend screen inventory
- Development roadmap
- Security & non-functional goals

---

## Notes

- Product data lives in MongoDB. An empty database shows a friendly empty state in the UI.
- Never commit `.env` files or secrets.
- Authentication, cart, wishlist, checkout, payments, and admin panels are intentionally planned for later phases.
- The `POST /api/products` endpoint is a development convenience. Add authentication and admin-only authorization before any public deployment.

---

**NAVYA — A New Way to Style**
