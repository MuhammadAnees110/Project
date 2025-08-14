import { Routes, Route, Navigate } from 'react-router-dom'
import Container from 'react-bootstrap/Container'
import './App.css'
import AppNavbar from './components/AppNavbar'
import AppFooter from './components/AppFooter'
import Home from './pages/Home'

function App() {
	return (
		<>
			<AppNavbar />
			<main>
				<Container className="py-4">
					<Routes>
						<Route path="/" element={<Home />} />
						{/* Placeholder routes; will be implemented in subsequent edits */}
						<Route path="*" element={<Navigate to="/" replace />} />
					</Routes>
				</Container>
			</main>
			<AppFooter />
		</>
	)
}

export default App
