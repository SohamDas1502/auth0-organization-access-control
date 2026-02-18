# Quick Start Guide

## What you need first

- Python 3.9+
- Node.js
- PostgreSQL
- Auth0 account (free is fine)

## Setup

### 1. Auth0 stuff

Check out AUTH0_SETUP.md for detailed Auth0 configuration. Quick version:
- Make an API
- Make an Application (SPA type)
- Enable organizations
- Authorize the API for your app

### 2. Database

First, find your PostgreSQL username:
```bash
whoami  # This is often your PostgreSQL username on macOS
# Or check existing PostgreSQL users:
psql postgres -c "\du"
```

Create the database:
```bash
createdb auth0_org_db

# If that doesn't work, try:
psql postgres -c "CREATE DATABASE auth0_org_db;"

# If you need to set a password:
psql -U postgres
ALTER USER postgres WITH PASSWORD 'yourpassword';
\q
```

**Important**: Note your PostgreSQL username - you'll need it for the `.env` file!

### 3. Backend Setup

```bash
cd backend

# Make virtual environment
python -m venv venv

# Activate virtual environment
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install stuff
pip install -r requirements.txt

# Copy and edit .env file
cp .env.example .env
# Edit it with your Auth0 info
```

Your backend .env should look like:
```
AUTH0_DOMAIN=your-domain.auth0.com
AUTH0_API_AUDIENCE=https://org-access-api
AUTH0_ISSUER=https://your-domain.auth0.com/

# IMPORTANT: Replace with YOUR PostgreSQL username and password
# Common usernames: postgres, your system username (macOS)
# If no password: postgresql://username@localhost:5432/auth0_org_db
DATABASE_URL=postgresql://postgres:yourpassword@localhost:5432/auth0_org_db

CORS_ORIGINS=http://localhost:3000
```

**Common DATABASE_URL examples**:
- macOS (no password): `postgresql://yourname@localhost:5432/auth0_org_db`
- With password: `postgresql://postgres:mypassword@localhost:5432/auth0_org_db`
- Default postgres: `postgresql://postgres@localhost:5432/auth0_org_db`

### 4. Add sample data

```bash
# Still in backend with venv active
python seed_data.py
```

This creates test data with placeholder org IDs.

### 5. Update the org IDs

```bash
python update_org_ids.py org_ABC123XYZ org_DEF456UVW
```

Replace those with your actual Auth0 organization IDs from the dashboard.

### 6. Start backend

```bash
uvicorn app.main:app --reload
```

Should run on http://localhost:8000

### 7. Frontend setup

Open new terminal:

```bash
cd frontend

npm install

# Copy and edit .env
cp .env.example .env
# Add your Auth0 stuff
```

Your frontend .env:
```
REACT_APP_AUTH0_DOMAIN=your-domain.auth0.com
REACT_APP_AUTH0_CLIENT_ID=your-client-id
REACT_APP_AUTH0_AUDIENCE=https://org-access-api
REACT_APP_API_URL=http://localhost:8000
```

### 8. Start frontend

```bash
npm start
```

Opens at http://localhost:3000

## Testing

### Test 1: Your own org data

1. Go to http://localhost:3000
2. Login as Organization A user
3. See all titles from both orgs
4. Click Access on an Org A title
5. Should see the content

### Test 2: Other org data

1. Still logged in as Org A user
2. Click Access on an Org B title
3. Should get error alert

### Test 3: Switch orgs

1. Logout
2. Login as Org B user
3. Now you can access Org B stuff but not Org A

## Checking if it works

Backend working?
```bash
curl http://localhost:8000
# Should return: {"message": "Auth0 Organization Access Control API"}
```

### Check Frontend is Running
Visit `http://localhost:3000` - you should see the welcome page

Database has data?
```bash
psql -U postgres -d auth0_org_db
SELECT id, title, organization_id FROM organization_data;
\q
```

## Common issues

**"ModuleNotFoundError: No module named 'app'"**
- Make sure you're in backend directory
- Check venv is activated

**"Could not connect to database"**
- Is PostgreSQL running?
- Check DATABASE_URL in .env
- Does auth0_org_db exist?
- **Is the username correct?** See [TROUBLESHOOTING.md](TROUBLESHOOTING.md)

**CORS errors**
- Backend: check CORS_ORIGINS in .env
- Auth0: add http://localhost:3000 to all CORS fields

**"Token validation failed"**
- AUTH0_DOMAIN needs to match exactly
- AUTH0_API_AUDIENCE must match in both frontend and backend
- Check AUTH0_ISSUER has trailing slash

**No org_id in token**
- Enable organizations in Auth0 app settings
- Make sure user is in an organization

**"Client not authorized to access resource server"**
- Go to Auth0 → APIs → your API → Machine to Machine Apps
- Toggle your SPA to Authorized

For more detailed solutions, check [TROUBLESHOOTING.md](TROUBLESHOOTING.md)

## What's next

- Add more data with POST /api/data
- Customize the UI
- Add edit/delete features
- Deploy it somewhere

Need help? Check AUTH0_SETUP.md or look at the Auth0 dashboard logs.
