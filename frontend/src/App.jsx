import { Routes, Route, Link } from "react-router-dom";
import Navbar from "./components/Navbar";
import Home from "./pages/Home";
import Products from "./pages/Products";
import ProductDetail from "./pages/ProductDetail";
import NotFound from "./pages/NotFound";

export default function App() {
  return (
    <div className="app-shell">
      <div className="announcement">
        A NEW WAY TO STYLE — DISCOVER YOUR LOOK
      </div>
      <Navbar />
      <Routes>
        <Route path="/" element={<Home />} />
        <Route path="/products" element={<Products />} />
        <Route path="/products/:id" element={<ProductDetail />} />
        <Route path="/men" element={<Products gender="Men" />} />
        <Route path="/women" element={<Products gender="Women" />} />
        <Route path="/kids" element={<Products gender="Kids" />} />
        <Route path="*" element={<NotFound />} />
      </Routes>
      <footer className="footer">
        <Link className="brand" to="/">
          NAVYA<span>.</span>
        </Link>
        <p>A New Way to Style.</p>
        <small>© {new Date().getFullYear()} NAVYA. Starter project.</small>
      </footer>
    </div>
  );
}
