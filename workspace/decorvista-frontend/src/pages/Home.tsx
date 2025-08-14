import { Link } from 'react-router-dom'
import Row from 'react-bootstrap/Row'
import Col from 'react-bootstrap/Col'

function Home() {
	return (
		<div>
			<section className="text-center py-5">
				<h1 className="display-5 fw-bold">Welcome to DecorVista</h1>
				<p className="lead">Explore inspiration, discover products, and connect with professional interior designers.</p>
				<div className="d-flex gap-2 justify-content-center mt-3">
					<Link to="/gallery" className="btn btn-primary">Explore Gallery</Link>
					<Link to="/products" className="btn btn-outline-primary">Browse Products</Link>
					<Link to="/consultations" className="btn btn-outline-secondary">Book Consultation</Link>
				</div>
			</section>

			<section className="py-4">
				<h2 className="h4 mb-3">Quick Links (Sitemap)</h2>
				<Row xs={1} md={3} className="g-2">
					<Col>
						<ul className="list-unstyled mb-0">
							<li><Link to="/">Home</Link></li>
							<li><Link to="/register">Register</Link></li>
							<li><Link to="/login">Login</Link></li>
							<li><Link to="/account">My Account</Link></li>
						</ul>
					</Col>
					<Col>
						<ul className="list-unstyled mb-0">
							<li><Link to="/gallery">Inspiration Gallery</Link></li>
							<li><Link to="/products">Product Catalog</Link></li>
							<li><Link to="/cart">Cart</Link></li>
							<li><Link to="/blog">Blog</Link></li>
						</ul>
					</Col>
					<Col>
						<ul className="list-unstyled mb-0">
							<li><Link to="/designers">Designers</Link></li>
							<li><Link to="/consultations">Consultations</Link></li>
							<li><Link to="/about">About Us</Link></li>
							<li><Link to="/contact">Contact Us</Link></li>
						</ul>
					</Col>
				</Row>
			</section>
		</div>
	)
}

export default Home