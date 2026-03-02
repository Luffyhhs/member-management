# Member Management System

A production-ready Member Management System built with Django REST Framework, React.js, and PostgreSQL, containerized with Docker.

## Quick Start

```bash
docker-compose up --build
```

Then open:

- **Frontend**: http://localhost:5173
- **Backend API**: http://localhost:8001/api/
- **Admin**: http://localhost:8001/admin/ (create superuser: `docker-compose exec backend python manage.py createsuperuser`)

## API Endpoints

| Method | Endpoint             | Description                          |
| ------ | -------------------- | ------------------------------------ |
| GET    | `/api/members/`      | List members (paginated, searchable) |
| POST   | `/api/members/`      | Create a member                      |
| GET    | `/api/members/{id}/` | Retrieve a member                    |
| PATCH  | `/api/members/{id}/` | Update a member                      |
| PUT    | `/api/members/{id}/` | Full update a member                 |
| DELETE | `/api/members/{id}/` | Soft delete (deactivate) member      |

### Query Parameters

- `page` - Page number (default: 1)
- `search` - Search by first name, last name, or insurance ID

### Example

```bash
# List members
curl http://localhost:8001/api/members/

# Search
curl "http://localhost:8001/api/members/?search=Smith"

# Create member
curl -X POST http://localhost:8001/api/members/ \
  -H "Content-Type: application/json" \
  -d '{"first_name":"John","last_name":"Doe","insurance_id":"INS999","date_of_birth":"1990-01-01","status":"Active"}'
```

## Test Data

The app seeds 5 sample members on startup:

| First Name | Last Name | Insurance ID | Status   |
| ---------- | --------- | ------------ | -------- |
| John       | Smith     | INS001       | Active   |
| Jane       | Doe       | INS002       | Active   |
| Robert     | Johnson   | INS003       | Inactive |
| Emily      | Williams  | INS004       | Active   |
| Michael    | Brown     | INS005       | Active   |

## UI Features

- **Member List**: Data table with pagination (10 per page)
- **Search Bar**: Debounced search by name or insurance ID
- **Add Member**: Modal form to create new members
- **Edit**: Modal form to edit existing members
- **Deactivate**: Soft delete (sets status to Inactive)
- **Loading**: "Loading..." state during API calls
- **Errors**: User-friendly error messages on failure

## Project Structure

```
member_management/
├── backend/           # Django + DRF
│   ├── config/        # Settings, URLs
│   └── members/       # Member app (models, API)
├── frontend/          # React + Vite + Tailwind
│   └── src/
│       ├── api/       # API client
│       └── components/
├── docker-compose.yml
├── .env.example
└── BRD.md
```

## Local Development (without Docker)

### Backend

```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
# Set POSTGRES_* env vars or use .env
python manage.py migrate
python manage.py seed_members
python manage.py runserver
```

### Frontend

```bash
cd frontend
npm install
VITE_API_URL=http://localhost:8000/api npm run dev
```

## Environment Variables

See `.env.example` for all options. Key variables:

- `POSTGRES_*` - Database connection
- `VITE_API_URL` - API base URL for frontend (default: http://localhost:8001/api)
