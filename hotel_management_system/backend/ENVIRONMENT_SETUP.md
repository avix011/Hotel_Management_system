# ============================================================================
# ENVIRONMENT SETUP GUIDE
# ============================================================================

## Setup Instructions

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Configure Environment Variables

The application now uses environment variables for sensitive configuration. Follow these steps:

#### Option A: Using .env file (Development)
1. Copy `.env.example` to `.env`:
   ```bash
   cp .env.example .env
   ```

2. Edit `.env` and add your actual database password and secret key:
   ```
   DB_HOST=localhost
   DB_PORT=3306
   DB_USER=root
   DB_PASSWORD=your_actual_database_password
   DB_NAME=hotel_management_db
   SECRET_KEY=your_secret_key_here
   DEBUG=True
   FLASK_ENV=development
   ```

#### Option B: Using System Environment Variables (Production)
Set environment variables directly on your system:
```bash
export DB_PASSWORD=your_actual_password
export SECRET_KEY=your_actual_secret_key
export DB_HOST=your_database_host
```

### 3. Important Security Notes

- **NEVER** commit `.env` file to version control - it's in `.gitignore`
- `.env.example` is safe to commit and serves as a template
- Always use strong, unique SECRET_KEY values for production
- Change default passwords before deploying to production
- Use environment-specific configuration (dev, staging, prod)

### 4. Run the Application
```bash
python app.py
```

The application will automatically load environment variables from:
1. `.env` file (if present in the backend directory)
2. System environment variables
3. Default values (for development/testing only)

### 5. Verify Setup
When the app starts, you should see:
```
✓ Successfully connected to MySQL database
```

If you see connection errors, verify:
- Database credentials in `.env` file
- MySQL service is running
- Database exists: `hotel_management_db`

### 6. Available Configuration Options

| Variable | Default | Description |
|----------|---------|-------------|
| DB_HOST | localhost | Database host |
| DB_PORT | 3306 | Database port |
| DB_USER | root | Database username |
| DB_PASSWORD | (empty) | Database password - SET THIS! |
| DB_NAME | hotel_management_db | Database name |
| SECRET_KEY | dev-secret-key... | Flask session secret - SET THIS! |
| DEBUG | True | Debug mode |
| FLASK_ENV | development | Flask environment |

### 7. Troubleshooting

**Connection Refused Error:**
- Verify MySQL is running
- Check DB_HOST and DB_PORT values
- Ensure database exists

**Access Denied Error:**
- Verify DB_USER and DB_PASSWORD in .env
- Confirm user has access to hotel_management_db

**Missing .env File:**
- Application will use defaults
- For development, create .env from .env.example
- For production, set system environment variables

