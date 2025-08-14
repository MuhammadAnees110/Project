import { Link, NavLink } from 'react-router-dom'
import Container from 'react-bootstrap/Container'
import Nav from 'react-bootstrap/Nav'
import Navbar from 'react-bootstrap/Navbar'

function AppNavbar() {
	return (
		<Navbar bg="light" expand="lg" sticky="top">
			<Container>
				<Navbar.Brand as={Link} to="/">DecorVista</Navbar.Brand>
				<Navbar.Toggle aria-controls="decorvista-navbar" />
				<Navbar.Collapse id="decorvista-navbar">
					<Nav className="me-auto">
						<Nav.Link as={NavLink} to="/gallery">Gallery</Nav.Link>
						<Nav.Link as={NavLink} to="/products">Products</Nav.Link>
						<Nav.Link as={NavLink} to="/designers">Designers</Nav.Link>
						<Nav.Link as={NavLink} to="/consultations">Consultations</Nav.Link>
						<Nav.Link as={NavLink} to="/blog">Blog</Nav.Link>
						<Nav.Link as={NavLink} to="/about">About</Nav.Link>
						<Nav.Link as={NavLink} to="/contact">Contact</Nav.Link>
					</Nav>
					<Nav className="ms-auto">
						<Nav.Link as={NavLink} to="/cart">Cart</Nav.Link>
						<Nav.Link as={NavLink} to="/account">My Account</Nav.Link>
						<Nav.Link as={NavLink} to="/login">Login</Nav.Link>
					</Nav>
				</Navbar.Collapse>
			</Container>
		</Navbar>
	)
}

export default AppNavbar