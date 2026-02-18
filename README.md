# Auth0 Organization Access Control Project

Basically this is a web app I made to test out Auth0's organization features. Users can login and see data, but they can only access stuff from their own organization.

## What it does

- Login with Auth0
- Shows all data titles from all organizations
- But you can only view the content if you're part of that organization
- Otherwise you get blocked with an error message

## Tech I used

- Backend: FastAPI + PostgreSQL
- Frontend: React
- Auth: Auth0 (obviously)

## Folder structure

```
.
├── backend/          # API stuff
├── frontend/         # React app
└── some .md files for setup help
```

## How to run this

### You'll need:

- Python 3.9 or newer
- Node.js
- PostgreSQL installed
- An Auth0 account (free tier works fine)

### Setting it up:

Check out QUICKSTART.md for the full setup process, but here's the quick version:

**Backend:**
```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
# make a .env file with your Auth0 stuff
creatdb auth0_org_db
python seed_data.py
python update_org_ids.py <your_org_a_id> <your_org_b_id>
uvicorn app.main:app --reload
```

**Frontend:**
```bash
cd frontend
npm install
# make a .env file with your Auth0 stuff
npm start
```

Then go to http://localhost:3000

## Testing it out

1. Open http://localhost:3000
2. Login with Auth0
3. You'll see all the data titles
4. Try clicking "Access" on different titles
5. You'll only see content from your organization, others will show an error

## Database

Just one table called `organization_data` with:
- id
- title
- content  
- organization_id (this is the Auth0 org ID)
- created_at

## API endpoints

- GET /api/data - lists all titles
- GET /api/data/{id} - gets specific data (checks if you're in the right org)

## Notes

The AUTH0_SETUP.md file has detailed instructions for configuring Auth0 if you get stuck.

The TROUBLESHOOTING.md file has solutions for common setup issues, especially database connection problems.

The org IDs need to match exactly with your Auth0 dashboard or it won't work.
