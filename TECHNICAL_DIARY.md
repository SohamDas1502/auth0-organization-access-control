# Technical Diary - Auth0 Organization Access Control Project

**Author**: Soham Das  
**Date**: February 2026  
**Project**: Organization-Based Access Control using Auth0

---

## Overview

This document records my learning journey while building a full-stack application that implements organization-based access control using Auth0. I'm documenting the challenges I faced, solutions I found, and key takeaways that might help my teammates or anyone working on similar projects.

---

## What I Learned

### 1. Auth0 Fundamentals

**Organizations in Auth0**
- Auth0 Organizations are essentially containers for users belonging to the same company/group
- Each organization gets a unique `org_id` that's automatically included in JWT tokens when users log in
- This `org_id` is the key to implementing multi-tenant applications where data needs to be isolated by organization

**The Auth0 Architecture**
I learned that Auth0 has three main components you need to set up:
1. **Application** (SPA in my case) - handles the frontend authentication
2. **API** - protects your backend resources
3. **Organizations** - groups users and provides the `org_id` claim

Initially, I thought creating an Application was enough, but I quickly learned that you need an API configured separately to protect backend routes. The Application authenticates users, while the API validates tokens on the backend.

### 2. Token-Based Authentication Flow

The authentication flow I implemented works like this:
1. User clicks "Login" → Redirects to Auth0
2. User authenticates and selects their organization
3. Auth0 redirects back with an authorization code
4. Frontend exchanges code for an access token (JWT)
5. Token includes claims like `sub`, `email`, and most importantly `org_id`
6. Frontend sends token with every API request
7. Backend validates token and extracts `org_id` to enforce access control

Understanding this flow was crucial because I initially tried to manually handle organization selection on the frontend, which was completely wrong. Auth0 handles it automatically when configured properly.

### 3. JWT Token Structure

I learned how JWT tokens work:
- Header: Contains the signing algorithm and key ID
- Payload: Contains claims (user info, org_id, permissions)
- Signature: Validates the token hasn't been tampered with

The backend uses JWKS (JSON Web Key Set) from Auth0 to verify token signatures. This was new to me - I thought we'd just check some secret key, but public key cryptography makes it much more secure.

### 4. Backend Security Implementation

**Token Verification Process**:
```python
1. Extract token from Authorization header
2. Decode token header to get key ID (kid)
3. Fetch JWKS from Auth0
4. Find matching public key using kid
5. Verify signature using RS256
6. Validate audience and issuer
7. Extract claims for authorization
```

I implemented a dependency injection pattern in FastAPI using `Depends()` which automatically validates tokens on protected routes. This was cleaner than manually checking tokens in every endpoint.

### 5. CORS Configuration

CORS was confusing at first. I learned you need to configure it in TWO places:
- **Auth0 Dashboard**: Allowed Callback URLs, Logout URLs, Web Origins
- **Backend**: CORS middleware with allowed origins

Both need to match exactly, including the protocol (http/https) and port number.

---

## Problems Encountered and Solutions

### Problem 1: "Client not authorized to access resource server"

**What happened**: After setting up Auth0, login redirected with an error saying my client wasn't authorized to access the API.

**Root cause**: I created an Auth0 API but didn't grant my SPA application permission to access it.

**Solution**: 
1. Go to Auth0 Dashboard → Applications → APIs
2. Select your API
3. Go to "Machine to Machine Applications" tab
4. Find your SPA application and toggle it to "Authorized"
5. Save changes

**Lesson learned**: Auth0 has a permission model where applications must be explicitly authorized to access APIs, even if they're in the same tenant. This is a security feature but easy to miss during setup.

---

### Problem 2: Token missing `org_id` claim

**What happened**: Users could login but my backend couldn't find the `org_id` in the token, causing authorization to fail.

**Root cause**: Organizations weren't enabled in my application settings.

**Solution**:
1. Go to Application settings
2. Scroll to "Organization Settings"
3. Enable "Prompt for organizations"
4. Select "Defined organizations" (not "Any organization")
5. Save

**Additional learning**: The `org_id` claim is only included when:
- Organizations are enabled in the app
- User logs in through an organization context
- User is actually a member of an organization

---

### Problem 3: CORS Errors in Browser Console

**What happened**: Frontend could login but API calls failed with CORS errors.

**Root cause**: Didn't add frontend URL to Auth0's CORS configuration.

**Solution**:
Add `http://localhost:3000` to ALL of these fields in Auth0 Application settings:
- Allowed Callback URLs
- Allowed Logout URLs
- Allowed Web Origins
- Allowed Origins (CORS)

Also ensure backend `.env` has:
```
CORS_ORIGINS=http://localhost:3000
```

**Lesson learned**: CORS errors are often configuration issues, not code issues. Check the configuration first.

---

### Problem 4: 401 Unauthorized on API Requests

**What happened**: Login worked, but every API call returned 401 Unauthorized.

**Root cause**: Several possible issues I debugged:

**Issue 1**: Missing trailing slash in `AUTH0_ISSUER`
- Wrong: `https://dev-xxx.auth0.com`
- Correct: `https://dev-xxx.auth0.com/`

**Issue 2**: Audience mismatch between frontend and backend
- Frontend `.env`: `REACT_APP_AUTH0_AUDIENCE=https://org-access-api`
- Backend `.env`: `AUTH0_API_AUDIENCE=https://org-access-api`
- These MUST match exactly

**Issue 3**: Domain mismatch
- Make sure `AUTH0_DOMAIN` is the same in both frontend and backend

**Solution**: Double-check all environment variables match between frontend and backend. Use `.env.example` files as templates.

---

### Problem 5: Database Organization IDs Don't Match Token

**What happened**: Users could login and see data list, but clicking "Access" on any item gave a 403 Forbidden error, even for their own organization's data.

**Root cause**: Database had placeholder organization IDs (`org_REPLACE_WITH_ORG_A_ID`) but the token contained real Auth0 organization IDs.

**Solution**:
1. Get actual organization IDs from Auth0 Dashboard → Organizations
2. Run the update script: `python update_org_ids.py <org_a_id> <org_b_id>`
3. Verify with: `SELECT id, title, organization_id FROM organization_data;`

**Lesson learned**: Organization IDs from Auth0 are unique strings generated by Auth0. They must match EXACTLY in your database for the access control logic to work.

---

### Problem 6: React App Shows "Failed to load data"

**What happened**: After successful login, the data list page showed an error instead of data.

**Debugging process**:
1. Checked browser console - saw 401 errors
2. Checked Network tab - token was being sent
3. Checked backend logs - saw "Invalid token" errors
4. Realized the token validation was failing

**Root cause**: Backend couldn't verify the token signature because JWKS URL was incorrect or unreachable.

**Solution**: 
- Verified `AUTH0_DOMAIN` in backend `.env` was correct
- Restarted backend server to reload environment variables
- Checked that backend had internet access to fetch JWKS

**Lesson learned**: Always check backend logs when frontend shows generic errors. The real error message is usually in the backend.

---

### Problem 7: Users Can See All Data Titles

**What happened**: Initially thought this was a bug - users from Org A could see titles from Org B.

**Root cause**: This wasn't actually a bug - it's by design!

**Understanding**: 
- The `GET /api/data` endpoint returns ALL titles from ALL organizations
- This is intentional - users should see what exists
- The access control happens at the detail level (`GET /api/data/{id}`)
- When clicking "Access", the backend checks if user's `org_id` matches data's `organization_id`

**Lesson learned**: Not all data needs to be hidden. The UX design here is to show what exists but control who can access the details. This is a common pattern in multi-tenant apps.

---

## Key Takeaways for the Team

### 1. Auth0 Setup is Sequential
Don't skip steps. You need to:
- Create API first
- Then create Application
- Then enable Organizations
- Then authorize Application to access API
Each step depends on the previous one.

### 2. Environment Variables Are Critical
Keep a checklist:
- [ ] `AUTH0_DOMAIN` matches everywhere
- [ ] `AUTH0_API_AUDIENCE` matches between frontend and backend
- [ ] `AUTH0_ISSUER` has trailing slash
- [ ] `CORS_ORIGINS` includes frontend URL
- [ ] Database connection string is correct

### 3. Token Claims Are Your Friend
Use browser dev tools to inspect the JWT token:
```javascript
// In browser console after login
const token = localStorage.getItem('@@auth0spajs@@::Zmwu0qcMiJXNyuEtfnEBXFJwVFtPkr93::https://org-access-api::openid profile email');
const decoded = JSON.parse(atob(token.split('.')[1]));
console.log(decoded);
```
Check if `org_id` is present. If not, organizations aren't configured properly.

### 4. Separate Authentication from Authorization
- **Authentication**: "Who are you?" - Handled by Auth0
- **Authorization**: "What can you access?" - Handled by your backend logic
Auth0 gives you the `org_id`, but YOU implement the logic that checks it.

### 5. Test with Multiple Users
Create test users in different organizations and switch between them. This is the only way to verify the access control works correctly.

### 6. Read the Logs
When something breaks:
1. Browser console (frontend errors)
2. Network tab (request/response details)
3. Backend terminal (server errors)
4. Auth0 Dashboard logs (authentication errors)

### 7. FastAPI Dependency Injection is Powerful
Using `Depends()` for token verification keeps code clean:
```python
async def get_data(
    payload: dict = Depends(verify_token.verify)
):
    # Token already verified, payload available
    user_org_id = get_user_org_id(payload)
```

---

## Technical Decisions Made

### Why FastAPI?
- Automatic API documentation (Swagger UI)
- Built-in dependency injection
- Async support for better performance
- Type hints make code more maintainable

### Why PostgreSQL?
- Reliable relational database
- Good for structured data
- Easy to query organization-filtered data
- Widely used in production

### Why React with Auth0 SDK?
- `@auth0/auth0-react` package handles all OAuth complexity
- Hooks like `useAuth0()` make authentication state management easy
- Automatic token refresh
- Well-documented and maintained

### Security Considerations
- Tokens are stored in memory by Auth0 SDK (not localStorage)
- All API endpoints require valid tokens
- Organization ID is verified server-side (never trust frontend)
- CORS is properly configured to prevent unauthorized access

---

## Resources That Helped Me

1. **Auth0 Documentation**: https://auth0.com/docs
   - Specifically the Organizations section
   - JWT verification guide

2. **FastAPI Security**: https://fastapi.tiangolo.com/tutorial/security/
   - OAuth2 with JWT implementation

3. **React Auth0 SDK**: https://github.com/auth0/auth0-react
   - Hook usage examples

4. **JWT.io**: https://jwt.io
   - For decoding and debugging JWT tokens

---

## Future Improvements

If I had more time, I'd add:
1. **Role-based permissions** within organizations (admin, member, viewer)
2. **Audit logging** to track who accessed what data
3. **Data creation UI** instead of just seeding via script
4. **Email invitations** for adding users to organizations
5. **API rate limiting** to prevent abuse
6. **Refresh token handling** for long-lived sessions
7. **Unit and integration tests** for the authorization logic

---

## Final Thoughts

Building this project taught me that authentication and authorization are two different concerns that work together. Auth0 handles the authentication part really well, but you still need to implement authorization logic carefully. 

The biggest lesson: **Always verify everything server-side**. Never trust the frontend. Even though the frontend checks the user's org_id before showing data, the backend must verify it again because a malicious user could modify frontend code.

Organization-based access control is a powerful pattern for multi-tenant applications. Once you understand how the `org_id` flows from Auth0 → token → backend logic, it becomes straightforward to implement data isolation.

Hope this helps the team! Feel free to ask if anything is unclear.

---

**Last Updated**: February 10, 2026
