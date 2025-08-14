import Container from 'react-bootstrap/Container'

function AppFooter() {
	return (
		<footer className="border-top mt-auto py-3">
			<Container className="text-center small text-muted">
				<div>© {new Date().getFullYear()} DecorVista</div>
				<div>
					<a href="/sitemap">Sitemap</a>
				</div>
			</Container>
		</footer>
	)
}

export default AppFooter