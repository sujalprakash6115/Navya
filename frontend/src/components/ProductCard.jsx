import { Link } from "react-router-dom";

export default function ProductCard({ product }) {
  const image = product.images?.[0];
  return (
    <article className="product-card">
      <Link to={`/products/${product.id || product._id}`}>
        {image ? (
          <img src={image} alt={product.name} />
        ) : (
          <div className="product-placeholder">NAVYA</div>
        )}
        <div className="product-info">
          <p className="product-brand">{product.brand || "NAVYA"}</p>
          <h3>{product.name}</h3>
          <p className="price">
            ₹{product.discountPrice ?? product.price}
            {product.discountPrice && <del>₹{product.price}</del>}
          </p>
        </div>
      </Link>
    </article>
  );
}
