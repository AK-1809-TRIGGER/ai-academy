# AI Academy | Course Discovery & Interest Form

A full-stack course-discovery and course-interest application from an internship-era project. The repository contains a React/Vite front end and a Django back end. Despite the subject matter, this is a **web-development project**, not a trained AI model or a deployed learning platform.

**Stack:** Python · Django · Django REST Framework · SQLite · React · Vite · Tailwind CSS

## What the code implements

- Course browsing and details pages, a course-content route, and a learning-section UI.
- A course-interest form that submits JSON to a Django endpoint and stores accepted applications in a database.
- A custom email-based user model; pre-registration and activation serializers; local login/logout and Google OAuth integration routes. The third-party login and outbound email flows require separate configuration and have not been verified live.
- Django admin registration for submitted applications and user management.

## Architecture

```text
React / Vite → POST /api/join/ → Django form validation → JoinSubmission model → SQLite
                                                                ↓
                                                           Django admin
```

The front end takes its API base from `VITE_API_BASE` (defaults to `http://127.0.0.1:8000`). The join endpoint validates methods, JSON shape and fields, returns HTTP 201 for stored submissions, and rejects malformed or invalid input without writing a row.

## Local setup

Use a recent Python version supported by Django 5.2, a Node.js version supported by Vite 7 (e.g. Node.js 22.12+), and separate terminals. Keep credentials outside Git and use only fictional application data.

### Back end

```bash
cd backend
python -m venv .venv
source .venv/bin/activate       # Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
```

For local startup and the join-form tests only, create an ignored `backend/.env` with synthetic values (do not attempt to send real email with these):

```dotenv
EMAIL_HOST_USER=demo@example.invalid
EMAIL_HOST_PASSWORD=local-demo-only
GOOGLE_CALLBACK_URL=http://127.0.0.1:8000/users/google/
```

Then run:

```bash
python manage.py migrate
python manage.py runserver
```

Optional admin review: create a local superuser (`python manage.py createsuperuser`) and open `http://127.0.0.1:8000/admin/`. A real mail or Google OAuth setup requires approved provider credentials and callback configuration; do not commit them.

### Front end

In a new terminal:

```bash
cd frontend
npm ci
npm run dev
```

Optional local configuration in an ignored `frontend/.env`:

```dotenv
VITE_API_BASE=http://127.0.0.1:8000
VITE_GOOGLE_CLIENT_ID=
```

Open the development URL printed by Vite. A configured Google OAuth client ID is needed for that specific sign-in flow; the join-form endpoint does not require Google authentication.

## Validation

```bash
cd backend
python manage.py check
python manage.py test users -v 2

cd ../frontend
npm run build
```

The backend system check and six join-endpoint tests passed in a fresh local virtual environment using a temporary in-memory test database. Tests cover valid writes, invalid email, missing values, malformed JSON, invalid JSON shape, and method/content-type constraints. The frontend Vite production build also passed. These checks do not establish real email delivery, third-party login or deployed production behaviour.

## Repository map

- [`backend/users/models.py`](backend/users/models.py) — user and application models
- [`backend/users/forms.py`](backend/users/forms.py) — input validation for application fields
- [`backend/users/views.py`](backend/users/views.py) — endpoints
- [`backend/users/tests.py`](backend/users/tests.py) — isolated backend endpoint tests
- [`frontend/src/pages/Join.jsx`](frontend/src/pages/Join.jsx) — interest-form page
- [`frontend/src/App.jsx`](frontend/src/App.jsx) — frontend routes

## Limitations & next improvements

- Development configuration is not production-hardened. Move development secrets to environment variables, set production host/HTTPS settings, and review OAuth, email activation and CSRF/rate-limiting behaviour before any public service deployment.
- The public interest form accepts personal contact fields; use test data only. A real service needs consent, restricted access, retention controls and abuse protections.
- Course catalog and content are UI examples; no live payment integration, enrolment backend or completed production service is claimed.
- No repository license file was present during review. Do not assume a license for the full project or included assets. Confirm source/asset permissions before redistributing or deploying them.
