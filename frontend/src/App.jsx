import heroFood from './assets/hero-food.jpg';
import mixedBakeryBox from './assets/mixed-bakery-box.jpg';
import lunchBox from './assets/lunch-box.jpg';
import breadPack from './assets/bread-pack.jpg';
import './App.css';

const foodListings = [
  {
    id: 1,
    name: 'Mixed bakery box',
    business: 'Sample bakery',
    distance: '1.2 km',
    price: 150,
    originalPrice: 300,
    quantity: 3,
    pickup: '5–7 PM',
    image: mixedBakeryBox,
  },
  {
    id: 2,
    name: 'Lunch box',
    business: 'Sample restaurant',
    distance: '0.8 km',
    price: 200,
    originalPrice: 400,
    quantity: 5,
    pickup: '5–7 PM',
    image: lunchBox,
  },
  {
    id: 3,
    name: 'Bread pack',
    business: 'Sample bread shop',
    distance: '1.5 km',
    price: 100,
    originalPrice: 200,
    quantity: 2,
    pickup: '5–7 PM',
    image: breadPack,
  },
];

function Navbar() {
  return (
    <header className="navbar">
      <div className="container navbar-content">
        <a href="/" className="logo">
          RescueBite
        </a>

        <nav className="nav-links" aria-label="Main navigation">
          <a href="#discover">Discover</a>
          <a href="#how-it-works">How it works</a>
          <a href="#for-businesses">For businesses</a>

          <button className="btn btn-primary" disabled>
            Sign in
          </button>
        </nav>
      </div>
    </header>
  );
}

function Hero() {
  return (
    <section className="hero container">
      <div className="hero-content">
        <p className="hero-label">
          GOOD FOOD. LESS WASTE.
        </p>

        <h1>
          Save food.
          <br />
          Save money.
        </h1>

        <p className="hero-description">
          Discover delicious surplus food from local
          businesses at a fraction of the original price.
        </p>

        <a href="#discover" className="btn btn-primary">
          Explore nearby food
        </a>
      </div>

      <div className="hero-image">
        <img
          src={heroFood}
          alt="Fresh bread, croissants and assorted bakery products"
        />
      </div>
    </section>
  );
}

function SearchBar() {
  return (
    <section className="container search-section">
      <div className="search-bar">
        <div className="location">
          Kathmandu · Change location
        </div>

        <input
          type="search"
          placeholder="Search food or business"
          aria-label="Search food or business"
          disabled
        />

        <button className="btn btn-primary" disabled>
          Search
        </button>
      </div>
    </section>
  );
}

function FoodCard({ food }) {
  const discount = Math.round(
    (1 - food.price / food.originalPrice) * 100
  );

  return (
    <article className="food-card">
      <div className="food-image">
        <img src={food.image} alt={food.name} />

        <span className="discount">
          {discount}% off
        </span>
      </div>

      <div className="food-content">
        <h3>{food.name}</h3>

        <p className="food-business">
          {food.business} · {food.distance}
        </p>

        <div className="food-price-row">
          <div className="food-prices">
            <strong>NPR {food.price}</strong>
            <del>NPR {food.originalPrice}</del>
          </div>

          <span className="pickup">
            Pickup {food.pickup}
          </span>
        </div>

        <div className="food-bottom">
          <span>{food.quantity} left</span>

          <button className="details-button" disabled>
            View details →
          </button>
        </div>
      </div>
    </article>
  );
}

function AvailableFood() {
  return (
    <section className="container available-food" id="discover">
      <h2>Available near you</h2>
      <p className="section-description">
        Fresh opportunities to rescue food today.
      </p>

      <p className="sample-note">
        Sample listings for demonstration.
      </p>

      <div className="food-grid">
        {foodListings.map((food) => (
          <FoodCard key={food.id} food={food} />
        ))}
      </div>
    </section>
  );
}

function HowItWorks() {
  return (
    <section
      className="container how-it-works"
      id="how-it-works"
    >
      <h2>How it works</h2>

      <div className="steps-grid">
        <div className="step-card">
          <span>01</span>
          <h3>Discover nearby food</h3>
        </div>

        <div className="step-card">
          <span>02</span>
          <h3>Reserve your favourites</h3>
        </div>

        <div className="step-card">
          <span>03</span>
          <h3>Collect and enjoy</h3>
        </div>
      </div>
    </section>
  );
}

function BusinessSection() {
  return (
    <section
      className="container business-section"
      id="for-businesses"
    >
      <div className="business-banner">
        <h2>
          Run a food business? Turn surplus into opportunity.
        </h2>

        <button className="join-button" disabled>
          Join RescueBite
        </button>
      </div>
    </section>
  );
}

function App() {
  return (
    <>
      <Navbar />

      <main>
        <Hero />
        <SearchBar />
        <AvailableFood />
        <HowItWorks />
        <BusinessSection />
      </main>
    </>
  );
}

export default App;