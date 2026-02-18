# Troubleshooting Common Setup Issues

## Database Connection Errors

### Error: "role 'user' does not exist" or "role 'postgres' does not exist"

**What this means**: Your PostgreSQL database doesn't have the user specified in your `DATABASE_URL`.

**Solution**:

1. **Check what PostgreSQL users exist**:
   ```bash
   psql postgres -c "\du"
   ```

2. **Find your PostgreSQL username**:
   - On macOS with Homebrew: Usually your system username
   - On Linux: Usually `postgres`
   - On Windows: Usually `postgres`

3. **Update your `.env` file**:
   
   If you see your username in the list (e.g., `nash`), update `.env`:
   ```
   DATABASE_URL=postgresql://nash@localhost:5432/auth0_org_db
   ```

   If PostgreSQL has no password set (common on macOS):
   ```
   DATABASE_URL=postgresql://yourusername@localhost:5432/auth0_org_db
   ```

   If PostgreSQL requires a password:
   ```
   DATABASE_URL=postgresql://yourusername:yourpassword@localhost:5432/auth0_org_db
   ```

4. **Create the database with the correct user**:
   ```bash
   createdb auth0_org_db
   # Or if that doesn't work:
   psql postgres -c "CREATE DATABASE auth0_org_db;"
   ```

### Error: "database 'auth0_org_db' does not exist"

**Solution**:
```bash
createdb auth0_org_db
```

Or:
```bash
psql postgres
CREATE DATABASE auth0_org_db;
\q
```

### Error: "could not connect to server"

**What this means**: PostgreSQL is not running.

**Solution**:

**On macOS**:
```bash
# With Homebrew
brew services start postgresql

# Or
pg_ctl -D /usr/local/var/postgres start
```

**On Linux**:
```bash
sudo systemctl start postgresql
# Or
sudo service postgresql start
```

**On Windows**:
- Open Services app
- Find PostgreSQL service
- Click Start

### Quick Database Setup for macOS Users

Many macOS users have PostgreSQL configured to use their system username without a password:

1. Find your username:
   ```bash
   whoami
   ```

2. Update `.env`:
   ```
   DATABASE_URL=postgresql://YOUR_USERNAME@localhost:5432/auth0_org_db
   ```

3. Create database:
   ```bash
   createdb auth0_org_db
   ```

4. Test connection:
   ```bash
   psql -d auth0_org_db -c "SELECT 1;"
   ```

## Auth0 Errors

### Error: "Client not authorized to access resource server"

**Solution**: Go to Auth0 Dashboard → Applications → APIs → Your API → Machine to Machine Applications → Toggle your SPA app to Authorized

### Error: Token doesn't have org_id

**Solution**: Enable organizations in your Auth0 Application settings

### Error: CORS errors in browser

**Solution**: Add `http://localhost:3000` to ALL CORS fields in Auth0 Application settings

## Python/Environment Errors

### Error: "ModuleNotFoundError: No module named 'app'"

**Solution**: 
1. Make sure you're in the `backend` directory
2. Activate virtual environment: `source venv/bin/activate`

### Error: "No module named 'fastapi'" or similar

**Solution**: Install dependencies:
```bash
pip install -r requirements.txt
```

## Frontend Errors

### npm install warnings

The deprecation warnings are normal and can be ignored for this project.

### Port 3000 already in use

**Solution**:
```bash
# Kill the process using port 3000
lsof -ti:3000 | xargs kill -9
# Then run npm start again
npm start
```

## Need More Help?

1. Check backend terminal logs for detailed errors
2. Check browser console (F12) for frontend errors
3. Check Auth0 Dashboard logs for authentication issues
4. Review the TECHNICAL_DIARY.md for common problems and solutions
