# SmartRent – Property Rental Backend (Django REST API)

A REST API backend for a property rental platform. **Owners** list properties and manage bookings, payments and maintenance; **tenants** browse available properties, request bookings, record payments and raise maintenance requests. Every endpoint is secured with JWT, and each user only sees the data that belongs to them.

## Features

- **JWT authentication** – register, login, profile and token refresh (SimpleJWT; 60-min access tokens, 7-day refresh tokens with rotation).
- **Role-based access (tenant / owner)** – custom `User` model with a `role` field; querysets are filtered per role so users only see their own records.
- **Properties** – owners create and manage listings (title, description, rent, location, image, availability); tenants see only available properties. Supports **filtering** (`is_available`), **search** (title, location) and **ordering** (rent).
- **Bookings** – tenants request a booking; owners **approve or reject** it (`requested → approved / rejected`).
- **Payments** – tenants record payments against a booking; owners see payments for their properties (`pending / paid`).
- **Maintenance requests** – tenants raise issues for a property; owners update status (`open → in_progress → resolved`).
- **Image uploads** for property photos (Pillow, Django media files).

## Tech stack

| Layer | Technology |
|---|---|
| Language | Python 3 |
| Framework | Django 5.2, Django REST Framework 3.16 |
| Auth | djangorestframework-simplejwt 5.5 |
| Database | MySQL (mysqlclient) |
| Filtering | django-filter |
| Media | Pillow |

## Project structure

```
smartrent/      # project settings and root URLs
users/          # custom User model (tenant/owner), register, login, profile
properties/     # property listings
bookings/       # booking requests and owner approval
payments/       # payments linked to bookings
maintenance/    # maintenance requests and status updates
```

## API endpoints

All endpoints except register and login need the header `Authorization: Bearer <access_token>`.

| Method | Endpoint | Description | Who |
|---|---|---|---|
| POST | `/api/auth/register/` | Create account, returns JWT tokens | Anyone |
| POST | `/api/auth/login/` | Log in, returns JWT tokens | Anyone |
| GET / PUT | `/api/auth/profile/` | View or update own profile | Logged-in user |
| POST | `/api/auth/token/refresh/` | Get a new access token | Logged-in user |
| GET / POST | `/api/properties/` | List (filter, search, order) or create properties | Owner creates; tenant sees available |
| GET / PUT / DELETE | `/api/properties/<id>/` | Property detail | Owner / tenant |
| GET | `/api/properties/my-properties/` | Owner's own listings | Owner |
| GET / POST | `/api/bookings/` | List own bookings or request a booking | Tenant / owner |
| GET / PUT / DELETE | `/api/bookings/<id>/` | Booking detail | Tenant / owner |
| PUT | `/api/bookings/<id>/approve/` | Approve or reject a booking | Owner |
| GET / POST | `/api/payments/` | List payments | Tenant / owner |
| POST | `/api/payments/create/` | Record a payment | Tenant |
| GET / PUT / DELETE | `/api/payments/<id>/` | Payment detail | Tenant / owner |
| GET / POST | `/api/maintenance/` | List or raise maintenance requests | Tenant / owner |
| GET / PUT / DELETE | `/api/maintenance/<id>/` | Request detail | Tenant / owner |
| PUT | `/api/maintenance/<id>/update/` | Update request status | Owner |

**Filtering example:** `GET /api/properties/?is_available=true&search=pune&ordering=rent`

## Data model

```
User (role: tenant | owner)
 └── Property (owner)            title, description, rent, location, image, is_available
      ├── Booking (tenant)       start_date, end_date, status
      │    └── Payment           amount, date, status
      └── MaintenanceRequest     title, description, status
```

## Run locally

```bash
git clone https://github.com/Kalpeshlokhande/smart_rent_system_backend.git
cd smart_rent_system_backend
python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt

# create the MySQL database
mysql -u root -p -e "CREATE DATABASE smartrent_db;"

# update DATABASES in smartrent/settings.py with your MySQL user and password
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

API: `http://127.0.0.1:8000/api/` · Admin: `http://127.0.0.1:8000/admin/`

## Quick test with curl

```bash
# register an owner
curl -X POST http://127.0.0.1:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{"username":"owner1","email":"owner1@example.com","password":"StrongPass@123","password_confirm":"StrongPass@123","role":"owner"}'

# use the returned access token
curl http://127.0.0.1:8000/api/properties/ -H "Authorization: Bearer <access_token>"
```

## Roadmap

- [ ] Move `SECRET_KEY` and database credentials to environment variables (`.env`)
- [ ] Complete the Dockerfile and docker-compose setup (Django + MySQL)
- [ ] Add unit and API tests (pytest / DRF APITestCase)
- [ ] Add Swagger / OpenAPI docs (drf-spectacular)
- [ ] Payment gateway integration

## Author

**Kalpesh Lokhande** – [LinkedIn](https://www.linkedin.com/in/kalpesh-lokhande-493517283/) · [GitHub](https://github.com/Kalpeshlokhande)
