export type UserRole = 'homeowner' | 'designer' | 'admin'

export interface User {
	userId: string
	username: string
	email: string
	passwordHash?: string
}

export interface UserDetails {
	userDetailsId: string
	userId: string
	role: UserRole
	firstName: string
	lastName: string
	contactNumber: string
	address?: string
}

export interface DesignerProfile {
	designerId: string
	firstName: string
	lastName: string
	contactNumber: string
	address?: string
	yearsOfExperience: number
	specialization: string
	portfolio: string[]
	overview?: string
	averageRating?: number
}

export interface Category {
	categoryId: string
	categoryName: string
}

export interface Product {
	productId: string
	productName: string
	categoryIds: string[]
	brand: string
	price: number
	description: string
	imageUrl: string
	purchaseUrl?: string
	dimensions?: string
	materials?: string
}

export interface Consultation {
	consultationId: string
	userId: string
	designerId: string
	scheduledDateTimeIso: string
	status: 'scheduled' | 'cancelled' | 'completed'
	notes?: string
}

export interface Review {
	reviewId: string
	userId: string
	productId?: string
	designerId?: string
	rating: number
	comment: string
	createdAtIso: string
}

export interface CartItem {
	productId: string
	quantity: number
}

export interface BlogPost {
	postId: string
	title: string
	content: string
	tags?: string[]
	createdAtIso: string
	author?: string
}