import { Link } from "react-router-dom";

export default function NotFound() {
  return <main className="section empty-state"><h1>Page not found</h1><Link className="text-link" to="/">Return home →</Link></main>;
}
