import { Link } from "react-router-dom";

const categories = [
  {
    title: "Men",
    description: "Modern essentials and sharp everyday pieces",
    path: "/men",
  },
  {
    title: "Women",
    description: "Elevated styles for every moment",
    path: "/women",
  },
  {
    title: "Kids",
    description: "Little looks with big personality",
    path: "/kids",
  },
];

export default function Home() {
  return (
    <>
      <section className="hero">
        <div className="hero-copy">
          <p className="eyebrow">THE NEW SEASON STARTS HERE</p>
          <h1>
            A new way
            <br />
            to style.
          </h1>
          <p>
            Discover clothing that feels like you. Clean design, considered
            pieces, and a shopping experience built around fashion — nothing
            else.
          </p>
          <Link className="button button-dark" to="/products">
            Explore collection
          </Link>
        </div>
        <div
          className="hero-art"
          role="img"
          aria-label="Fashion collection editorial artwork"
        >
          <span>
            YOUR STYLE
            <br />
            YOUR STORY
          </span>
        </div>
      </section>

      <section className="section">
        <div className="section-heading">
          <div>
            <p className="eyebrow">FIND YOUR FIT</p>
            <h2>Shop by category</h2>
          </div>
          <Link to="/products" className="text-link">
            View all products →
          </Link>
        </div>
        <div className="category-grid">
          {categories.map((category, index) => (
            <Link
              className={`category-tile tile-${index + 1}`}
              to={category.path}
              key={category.title}
            >
              <span>0{index + 1}</span>
              <div>
                <h3>{category.title}</h3>
                <p>{category.description}</p>
              </div>
              <b>Explore →</b>
            </Link>
          ))}
        </div>
      </section>

      <section className="statement">
        <p className="eyebrow">NAVYA — A NEW WAY TO STYLE</p>
        <h2>Wear what moves you.</h2>
        <p>
          Thoughtful clothing for everyone. Discover your next favourite look.
        </p>
      </section>
    </>
  );
}
