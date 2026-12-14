import { useEffect, useState } from "react";
import { Link, useParams } from "react-router-dom";
import { getProduct } from "../services/api";

export default function ProductDetail() {
  const { id } = useParams();
  const [product, setProduct] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    let cancelled = false;
    setLoading(true);
    setError("");
    setProduct(null);

    getProduct(id)
      .then((data) => {
        if (!cancelled) setProduct(data);
      })
      .catch((err) => {
        if (!cancelled) {
          const status = err?.response?.status;
          if (status === 404) {
            setError("This product could not be found.");
          } else {
            setError(
              "Could not load this product. Make sure the FastAPI backend and MongoDB are running."
            );
          }
        }
      })
      .finally(() => {
        if (!cancelled) setLoading(false);
      });

    return () => {
      cancelled = true;
    };
  }, [id]);

  if (loading) {
    return (
      <main className="section product-detail">
        <div className="loading-state" role="status" aria-live="polite">
          <div className="spinner" aria-hidden="true" />
          <p>Loading product…</p>
        </div>
      </main>
    );
  }

  if (error) {
    return (
      <main className="section product-detail">
        <div className="notice" role="alert">
          <p>{error}</p>
          <Link className="text-link" to="/products" style={{ marginTop: 12, display: "inline-block" }}>
            ← Back to all clothing
          </Link>
        </div>
      </main>
    );
  }

  if (!product) return null;

  const image = product.images?.[0];
  const hasDiscount =
    product.discountPrice != null && product.discountPrice < product.price;

  return (
    <main className="section product-detail">
      <Link className="text-link" to="/products">
        ← Back to collection
      </Link>

      <div className="product-detail-grid">
        <div className="product-detail-media">
          {image ? (
            <img src={image} alt={product.name} />
          ) : (
            <div className="product-placeholder large">NAVYA</div>
          )}
        </div>

        <div className="product-detail-info">
          <p className="product-brand">{product.brand || "NAVYA"}</p>
          <h1>{product.name}</h1>
          <p className="price large">
            ₹{product.discountPrice ?? product.price}
            {hasDiscount && <del>₹{product.price}</del>}
          </p>

          {product.description && (
            <p className="muted detail-description">{product.description}</p>
          )}

          <dl className="meta-list">
            {product.category && (
              <>
                <dt>Category</dt>
                <dd>{product.category}</dd>
              </>
            )}
            {product.gender && (
              <>
                <dt>For</dt>
                <dd>{product.gender}</dd>
              </>
            )}
          </dl>

          {Array.isArray(product.variants) && product.variants.length > 0 && (
            <div className="variants-block">
              <h3>Available sizes & colours</h3>
              <ul className="variant-list">
                {product.variants.map((v, i) => (
                  <li key={`${v.size}-${v.color}-${i}`}>
                    <span>
                      {v.size} · {v.color}
                    </span>
                    <span className={v.stock > 0 ? "in-stock" : "out-of-stock"}>
                      {v.stock > 0 ? `${v.stock} in stock` : "Out of stock"}
                    </span>
                  </li>
                ))}
              </ul>
            </div>
          )}
        </div>
      </div>
    </main>
  );
}
