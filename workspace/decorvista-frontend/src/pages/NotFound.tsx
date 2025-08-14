import { Link } from 'react-router-dom'

function NotFound() {
	return (
		<div className="text-center py-5">
			<h1 className="display-6">Page Not Found</h1>
			<p>Return to the <Link to="/">home page</Link>.</p>
		</div>
	)
}

export default NotFound