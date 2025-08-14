# DecorVista Backend (Django REST)

## Quick start

1. Ensure Python 3.13+ is available
2. Install dependencies (installed user-local earlier):
   - django, djangorestframework, django-filter, djangorestframework-simplejwt, Pillow, django-cors-headers
3. Run migrations:

```bash
cd backend
python3 manage.py migrate
```

4. Create superuser (already created in automation):

```bash
python3 manage.py createsuperuser --username admin --email admin@example.com
```

5. Start dev server:

```bash
python3 manage.py runserver 0.0.0.0:8000
```

## Auth
- Obtain JWT: POST /api/auth/token/ {username, password}
- Refresh JWT: POST /api/auth/token/refresh/ {refresh}
- Register: POST /api/accounts/register/

## Core Endpoints (prefix /api)
- accounts: profiles, designers, designs
- catalog: categories, products
- carts: cart, items + add-item/remove-item/update-quantity
- consultations: availability, consultations (+confirm/+cancel)
- reviews: CRUD
- gallery: tags, inspirations (+favorite, +unfavorite, my_favorites)
- blog: tags, posts
- content: pages, announcements

## Media
- MEDIA_URL /media/ for uploaded images (products/inspiration)

## Admin
- /admin (user: admin)