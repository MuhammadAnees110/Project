import { create } from 'zustand'
import { persist } from 'zustand/middleware'
import { v4 as uuid } from 'uuid'
import dayjs from 'dayjs'
import type { User, UserDetails, Product, DesignerProfile, Consultation, Review, CartItem, Category, BlogPost } from '../types'

interface AuthState {
	currentUser?: User
	currentUserDetails?: UserDetails
	login: (username: string, password: string) => boolean
	logout: () => void
	register: (user: Omit<User, 'userId'> & { password: string }, details: Omit<UserDetails, 'userDetailsId' | 'userId'>) => boolean
}

interface CatalogState {
	categories: Category[]
	products: Product[]
	designers: DesignerProfile[]
	blogPosts: BlogPost[]
	addProductToCatalog: (product: Omit<Product, 'productId'>) => Product
}

interface CartState {
	cart: CartItem[]
	addToCart: (productId: string, quantity?: number) => void
	removeFromCart: (productId: string) => void
	updateQuantity: (productId: string, quantity: number) => void
	clearCart: () => void
}

interface ConsultationState {
	consultations: Consultation[]
	bookConsultation: (designerId: string, scheduledDateTimeIso: string, notes?: string) => Consultation
	cancelConsultation: (consultationId: string) => void
	completeConsultation: (consultationId: string) => void
}

interface ReviewState {
	reviews: Review[]
	addReview: (review: Omit<Review, 'reviewId' | 'createdAtIso' | 'userId'>) => Review
}

export type AppState = AuthState & CatalogState & CartState & ConsultationState & ReviewState

const initialData = () => {
	const defaultCategories: Category[] = [
		{ categoryId: uuid(), categoryName: 'Furniture' },
		{ categoryId: uuid(), categoryName: 'Lighting' },
		{ categoryId: uuid(), categoryName: 'Decor' },
		{ categoryId: uuid(), categoryName: 'Rugs & Carpets' },
		{ categoryId: uuid(), categoryName: 'Wall Art' },
		{ categoryId: uuid(), categoryName: 'Curtains & Blinds' },
	]
	const defaultDesigners: DesignerProfile[] = [
		{ designerId: uuid(), firstName: 'Alex', lastName: 'Turner', contactNumber: '1234567890', yearsOfExperience: 6, specialization: 'Modern', portfolio: [], averageRating: 4.6 },
		{ designerId: uuid(), firstName: 'Priya', lastName: 'Sharma', contactNumber: '9876543210', yearsOfExperience: 9, specialization: 'Minimalist', portfolio: [], averageRating: 4.8 },
	]
	const defaultProducts: Product[] = [
		{ productId: uuid(), productName: 'Modern Sofa', categoryIds: [], brand: 'CozyHome', price: 799, description: 'Comfortable 3-seater', imageUrl: 'https://picsum.photos/seed/sofa/600/400', purchaseUrl: 'https://example.com/sofa' },
		{ productId: uuid(), productName: 'Elegant Lamp', categoryIds: [], brand: 'BrightLite', price: 129, description: 'Warm ambient lighting', imageUrl: 'https://picsum.photos/seed/lamp/600/400', purchaseUrl: 'https://example.com/lamp' },
	]
	const defaultBlogPosts: BlogPost[] = [
		{ postId: uuid(), title: 'Top 10 Living Room Trends', content: 'Lorem ipsum dolor sit amet...', createdAtIso: dayjs().toISOString(), author: 'DecorVista' },
	]
	return { defaultCategories, defaultDesigners, defaultProducts, defaultBlogPosts }
}

export const useAppStore = create<AppState>()(persist((set, get) => {
	const { defaultCategories, defaultDesigners, defaultProducts, defaultBlogPosts } = initialData()
	return {
		// Auth
		currentUser: undefined,
		currentUserDetails: undefined,
		login: (username: string, password: string) => {
			// Simple demo auth: accept any username/password if a registered user exists
			const usersKey = 'decorvista_users'
			const users: (User & { password: string })[] = JSON.parse(localStorage.getItem(usersKey) || '[]')
			const match = users.find(u => u.username === username && u.password === password)
			if (match) {
				const user: User = { userId: match.userId, username: match.username, email: match.email }
				const detailsKey = 'decorvista_userdetails'
				const detailsList: UserDetails[] = JSON.parse(localStorage.getItem(detailsKey) || '[]')
				const details = detailsList.find(d => d.userId === user.userId)
				set({ currentUser: user, currentUserDetails: details })
				return true
			}
			return false
		},
		logout: () => set({ currentUser: undefined, currentUserDetails: undefined }),
		register: (userInput, detailsInput) => {
			const usersKey = 'decorvista_users'
			const detailsKey = 'decorvista_userdetails'
			const users: (User & { password: string })[] = JSON.parse(localStorage.getItem(usersKey) || '[]')
			if (users.some(u => u.username === userInput.username || u.email === userInput.email)) return false
			const newUserId = uuid()
			const newUser: User & { password: string } = { userId: newUserId, username: userInput.username, email: userInput.email, password: userInput.password }
			const newDetails: UserDetails = { userDetailsId: uuid(), userId: newUserId, role: detailsInput.role, firstName: detailsInput.firstName, lastName: detailsInput.lastName, contactNumber: detailsInput.contactNumber, address: detailsInput.address }
			localStorage.setItem(usersKey, JSON.stringify([...users, newUser]))
			const detailsList: UserDetails[] = JSON.parse(localStorage.getItem(detailsKey) || '[]')
			localStorage.setItem(detailsKey, JSON.stringify([...detailsList, newDetails]))
			set({ currentUser: { userId: newUser.userId, username: newUser.username, email: newUser.email }, currentUserDetails: newDetails })
			return true
		},

		// Catalog
		categories: defaultCategories,
		products: defaultProducts,
		designers: defaultDesigners,
		blogPosts: defaultBlogPosts,
		addProductToCatalog: (product) => {
			const newProduct: Product = { ...product, productId: uuid() }
			set({ products: [...get().products, newProduct] })
			return newProduct
		},

		// Cart
		cart: [],
		addToCart: (productId, quantity = 1) => {
			const current = get().cart
			const exists = current.find(c => c.productId === productId)
			if (exists) {
				set({ cart: current.map(c => c.productId === productId ? { ...c, quantity: c.quantity + quantity } : c) })
			} else {
				set({ cart: [...current, { productId, quantity }] })
			}
		},
		removeFromCart: (productId) => set({ cart: get().cart.filter(c => c.productId !== productId) }),
		updateQuantity: (productId, quantity) => set({ cart: get().cart.map(c => c.productId === productId ? { ...c, quantity } : c) }),
		clearCart: () => set({ cart: [] }),

		// Consultations
		consultations: [],
		bookConsultation: (designerId, scheduledDateTimeIso, notes) => {
			const user = get().currentUser
			if (!user) throw new Error('Not authenticated')
			const c: Consultation = { consultationId: uuid(), userId: user.userId, designerId, scheduledDateTimeIso, status: 'scheduled', notes }
			set({ consultations: [...get().consultations, c] })
			return c
		},
		cancelConsultation: (consultationId) => set({ consultations: get().consultations.map(c => c.consultationId === consultationId ? { ...c, status: 'cancelled' } : c) }),
		completeConsultation: (consultationId) => set({ consultations: get().consultations.map(c => c.consultationId === consultationId ? { ...c, status: 'completed' } : c) }),

		// Reviews
		reviews: [],
		addReview: (reviewInput) => {
			const user = get().currentUser
			if (!user) throw new Error('Not authenticated')
			const r: Review = { reviewId: uuid(), userId: user.userId, createdAtIso: dayjs().toISOString(), ...reviewInput }
			set({ reviews: [r, ...get().reviews] })
			return r
		},
	}
}, { name: 'decorvista_app' }))