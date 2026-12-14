import { Link, NavLink } from "react-router-dom";
import { ShoppingBag, Search, Heart } from "lucide-react";

export default function Navbar() {
  return (
    <header className="navbar">
      <Link className="brand" to="/">NAVYA<span>.</span></Link>
      <nav className="nav-links" aria-label="Main navigation">
        <NavLink to="/men">Men</NavLink>
        <NavLink to="/women">Women</NavLink>
        <NavLink to="/kids">Kids</NavLink>
        <NavLink to="/products">All Clothing</NavLink>
      </nav>
      <div className="nav-actions">
        <Link to="/products" aria-label="Search products"><Search /></Link>
        <Link to="/wishlist" aria-label="Wishlist"><Heart /></Link>
        <Link to="/cart" aria-label="Shopping bag"><ShoppingBag /></Link>
      </div>
    </header>
  );
}
