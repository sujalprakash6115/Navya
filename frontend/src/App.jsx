import { Routes, Route, Link } from "react-router-dom";
import Navbar from "./components/Navbar";
import Home from "./pages/Home";
import Products from "./pages/Products";
import NotFound from "./pages/NotFound";

function Collection({ title }) {
  return (
    <main className="section">
      <p className="eyebrow">NAVYA COLLECTION</p>
      <h1>{title}</h1>
      <p className="muted">
        Explore the {title.toLowerCase()} edit. Product filtering by gender is
        supported by the API and will be fully wired in the next iteration.
      </p>
    </main>
  );
}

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
        <Route path="/men" element={<Collection title="Men's Fashion" />} />
        <Route path="/women" element={<Collection title="Women's Fashion" />} />
        <Route path="/kids" element={<Collection title="Kids' Fashion" />} />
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
