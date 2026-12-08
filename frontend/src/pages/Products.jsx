import { useEffect, useState } from "react";
import ProductCard from "../components/ProductCard";
import { getProducts } from "../services/api";

export default function Products() {
  const [products, setProducts] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    getProducts()
      .then((data) => setProducts(Array.isArray(data) ? data : data.items || []))
      .catch(() =>
        setError(
          "Could not load products. Make sure the FastAPI backend and MongoDB are running."
        )
      )
      .finally(() => setLoading(false));
  }, []);

  return (
    <main className="section products-page">
      <p className="eyebrow">THE NAVYA COLLECTION</p>
      <h1>All clothing</h1>
      <p className="muted">
        Explore pieces designed for everyday style and lasting quality.
      </p>

      {loading && <p>Loading products…</p>}

      {error && <p className="notice">{error}</p>}

      {!loading && !error && products.length === 0 && (
        <div className="empty-state">
          <h2>Your collection is taking shape.</h2>
          <p>
            No products have been added yet. Use the{" "}
            <code>POST /api/products</code> endpoint (or the interactive docs at{" "}
            <code>/docs</code>) to seed the catalogue.
          </p>
        </div>
      )}

      <div className="product-grid">
        {products.map((product) => (
          <ProductCard
            key={product.id || product._id}
            product={product}
          />
        ))}
      </div>
    </main>
  );
}
