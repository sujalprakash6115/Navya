import { useEffect, useState } from "react";
import { useSearchParams } from "react-router-dom";
import ProductCard from "../components/ProductCard";
import { getProducts } from "../services/api";

export default function Products({ gender: genderProp } = {}) {
  const [searchParams, setSearchParams] = useSearchParams();
  const [products, setProducts] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  // Prefer explicit prop (from Men/Women/Kids routes), else URL query
  const gender = genderProp || searchParams.get("gender") || "";
  const search = searchParams.get("search") || "";
  const category = searchParams.get("category") || "";

  useEffect(() => {
    let cancelled = false;
    setLoading(true);
    setError("");

    const params = {};
    if (gender) params.gender = gender;
    if (search) params.search = search;
    if (category) params.category = category;

    getProducts(params)
      .then((data) => {
        if (!cancelled) setProducts(data);
      })
      .catch(() => {
        if (!cancelled) {
          setError(
            "Could not load products. Make sure the FastAPI backend and MongoDB are running."
          );
          setProducts([]);
        }
      })
      .finally(() => {
        if (!cancelled) setLoading(false);
      });

    return () => {
      cancelled = true;
    };
  }, [gender, search, category]);

  const title = gender
    ? `${gender}'s Clothing`
    : category
      ? category
      : "All clothing";

  const handleSearch = (e) => {
    e.preventDefault();
    const form = new FormData(e.target);
    const q = (form.get("q") || "").toString().trim();
    const next = new URLSearchParams(searchParams);
    if (q) next.set("search", q);
    else next.delete("search");
    setSearchParams(next);
  };

  const retry = () => {
    setError("");
    setLoading(true);
    const params = {};
    if (gender) params.gender = gender;
    if (search) params.search = search;
    if (category) params.category = category;
    getProducts(params)
      .then(setProducts)
      .catch(() =>
        setError(
          "Could not load products. Make sure the FastAPI backend and MongoDB are running."
        )
      )
      .finally(() => setLoading(false));
  };

  return (
    <main className="section products-page">
      <p className="eyebrow">THE NAVYA COLLECTION</p>
      <h1>{title}</h1>
      <p className="muted">
        Explore pieces designed for everyday style and lasting quality.
      </p>

      {!genderProp && (
        <form className="search-bar" onSubmit={handleSearch}>
          <input
            type="search"
            name="q"
            placeholder="Search by name, brand, or category…"
            defaultValue={search}
            aria-label="Search products"
          />
          <button type="submit" className="button button-dark">
            Search
          </button>
        </form>
      )}

      {loading && (
        <div className="loading-state" role="status" aria-live="polite">
          <div className="spinner" aria-hidden="true" />
          <p>Loading products…</p>
        </div>
      )}

      {error && (
        <div className="notice" role="alert">
          <p>{error}</p>
          <button
            type="button"
            className="button button-dark"
            style={{ marginTop: 12 }}
            onClick={retry}
          >
            Try again
          </button>
        </div>
      )}

      {!loading && !error && products.length === 0 && (
        <div className="empty-state">
          <h2>Your collection is taking shape.</h2>
          <p>
            {search || category || gender ? (
              "No products match your filters. Try a different search or category."
            ) : (
              <>
                No products have been added yet. Use the{" "}
                <code>POST /api/products</code> endpoint (or the interactive
                docs at <code>/docs</code>) or run{" "}
                <code>python seed_products.py</code> to seed the catalogue.
              </>
            )}
          </p>
        </div>
      )}

      {!loading && !error && products.length > 0 && (
        <div className="product-grid">
          {products.map((product) => (
            <ProductCard
              key={product.id || product._id}
              product={product}
            />
          ))}
        </div>
      )}
    </main>
  );
}
