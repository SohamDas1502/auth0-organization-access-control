# Setting up Auth0

Okay so Auth0 can be confusing at first. Here's what you need to do step by step.

## Step 1: Get your Organization IDs

1. Go to your Auth0 Dashboard (https://manage.auth0.com/)
2. Click Organizations on the left
3. Click on Organization A
4. Copy the Organization ID (looks like org_xxxxxxxxxxxxx)
5. Do the same for Organization B

Save these somewhere, you'll need them later.

## Step 2: Create an API

1. In Auth0 Dashboard, go to Applications → APIs
2. Click Create API
3. Fill it out:
   - Name: whatever you want (I used "Organization Access API")
   - Identifier: https://org-access-api (or anything, just remember it)
   - Signing Algorithm: RS256
4. Click Create
5. Copy the Identifier - this is your API Audience

## Step 3: Create an Application

1. Go to Applications → Applications
2. Click Create Application
3. Fill it out:
   - Name: whatever (I used "Organization Access App")
   - Type: Single Page Application
4. Click Create
5. Go to Settings tab
6. Copy the Domain and Client ID
7. Scroll down and add these URLs:
   - Allowed Callback URLs: http://localhost:3000
   - Allowed Logout URLs: http://localhost:3000
   - Allowed Web Origins: http://localhost:3000
   - Allowed Origins (CORS): http://localhost:3000
8. Click Save Changes

## Step 4: Enable Organizations

1. Still in your application Settings
2. Scroll to Organization Settings
3. Turn on "Prompt for organizations"
4. Select "Defined organizations"
5. Save Changes

## Step 5: Authorize your API

This is the part that fixes the "not authorized" error:

1. Go to Applications → APIs
2. Click on your API
3. Go to Machine to Machine Applications tab
4. Find your SPA application in the list
5. Toggle it to Authorized
6. Click the dropdown and check any permissions
7. Save

## Step 6: Set up your .env files

Backend .env:
```
AUTH0_DOMAIN=your-domain.auth0.com
AUTH0_API_AUDIENCE=https://org-access-api
AUTH0_ISSUER=https://your-domain.auth0.com/

DATABASE_URL=postgresql://postgres:yourpassword@localhost:5432/auth0_org_db

CORS_ORIGINS=http://localhost:3000
```

Frontend .env:
```
REACT_APP_AUTH0_DOMAIN=your-domain.auth0.com
REACT_APP_AUTH0_CLIENT_ID=your-client-id
REACT_APP_AUTH0_AUDIENCE=https://org-access-api
REACT_APP_API_URL=http://localhost:8000
```

## How it works

When someone logs in:
- Auth0 gives them a token
- The token has their org_id in it
- The backend checks the org_id before showing data
- If it doesn't match, they get blocked

## Common problems

**"Token doesn't have org_id"**
- Make sure you enabled organizations in your app settings
- Check that the user is actually in an organization

**CORS errors**
- Add http://localhost:3000 to all the CORS fields in Auth0
- Check backend .env has the right CORS_ORIGINS

**401 Unauthorized**
- Double check your API audience matches in frontend and backend
- Make sure Auth0 domain is correct (no typos)
- Check that you authorized the API for your application

**"Client not authorized to access resource server"**
- Go to your API → Machine to Machine Applications
- Toggle your SPA app to Authorized

If you're still stuck, check the Auth0 logs in the dashboard. They usually tell you what's wrong.
