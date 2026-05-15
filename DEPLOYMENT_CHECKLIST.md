# ⚡ Quick Deployment Checklist - RBAC System

## Pre-Deployment ✓
- [ ] Backup current database
- [ ] Backup current code
- [ ] Stop Flask application

## Database Updates ✓
```bash
# Method 1: Full schema update
mysql -u root -p hotel_management_db < database/hotel_management.sql

# Method 2: Add only feedback table (if DB already exists)
mysql -u root -p hotel_management_db << EOF
CREATE TABLE feedback (
    id INT PRIMARY KEY AUTO_INCREMENT,
    username VARCHAR(100) NOT NULL,
    role VARCHAR(50) NOT NULL,
    subject VARCHAR(255) NOT NULL,
    message TEXT NOT NULL,
    priority VARCHAR(20) DEFAULT 'Medium',
    status VARCHAR(50) DEFAULT 'New',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_username (username),
    INDEX idx_created_at (created_at),
    INDEX idx_priority (priority),
    FOREIGN KEY (username) REFERENCES Users(username) ON DELETE CASCADE
);
EOF
```

## Code Deployment ✓
- [ ] Replace `backend/app.py` with updated version
- [ ] Replace `backend/templates/base.html` with updated version
- [ ] Replace `backend/static/css/style.css` with updated version
- [ ] Add `backend/templates/admin_dashboard.html`
- [ ] Add `backend/templates/receptionist_dashboard.html`
- [ ] Add `backend/templates/feedback.html`

## Post-Deployment ✓
- [ ] Start Flask application
- [ ] Test Admin login → Admin Dashboard
- [ ] Test Receptionist login → Reception Dashboard
- [ ] Test Admin can access /rooms, /reports
- [ ] Test Receptionist CANNOT access /rooms (should see 403)
- [ ] Test Receptionist CANNOT access /reports (should see 403)
- [ ] Test Feedback submission (Receptionist)
- [ ] Test Feedback viewing (Admin sees all, Receptionist sees own)
- [ ] Test Navigation bar shows role-specific items
- [ ] Test direct URL access to restricted routes (should redirect or show 403)

## Verification Steps

### Login Test
```bash
# Terminal 1: Start your Flask app
python backend/app.py

# Terminal 2: Test endpoints
curl -X POST http://localhost:5000/login \
  -H "Content-Type: application/json" \
  -d '{"username": "admin", "password": "admin123"}'
```

### Browser Testing
1. **Admin User**
   - Login with: `admin / admin123`
   - Should redirect to: `/admin-dashboard`
   - Should see in navbar: Dashboard, Rooms, Reports
   - Should access: `/rooms`, `/reports`, `/feedback`
   - Should NOT see: Feedback submit (only view)

2. **Receptionist User**
   - Login with: `receptionist1 / recep123`
   - Should redirect to: `/reception-dashboard`
   - Should see in navbar: Dashboard, Feedback
   - Should NOT see: Rooms, Reports menu items
   - Direct access to `/rooms` → Should show 403 error
   - Should access: `/feedback` to submit

## Rollback Plan (if needed)
```bash
# Restore from backup
mysql -u root -p hotel_management_db < backup_hotel_management.sql
# Restore code files from backup
git checkout backend/app.py (if using git)
```

## Common Issues & Solutions

| Issue | Solution |
|-------|----------|
| "Feedback table not found" | Run the CREATE TABLE SQL statement |
| "403 error on valid routes" | Check session['role'] is set correctly after login |
| "Navigation not showing role items" | Clear browser cache, check base.html deployment |
| "Redirect loop" | Ensure config.py SESSION_PERMANENT settings correct |
| "CSS not loading" | Hard refresh (Ctrl+F5), check static folder path |

## Files Modified Summary

### Modified Files (5)
1. `backend/app.py` - Added decorators, dashboard routes, feedback routes
2. `backend/templates/base.html` - Role-based navigation
3. `backend/static/css/style.css` - RBAC styles

### New Files (3)
1. `backend/templates/admin_dashboard.html`
2. `backend/templates/receptionist_dashboard.html`
3. `backend/templates/feedback.html`

### Database
1. New table: `feedback` with 9 columns

## Testing Credentials
- **Admin**: `admin` / `admin123`
- **Receptionist**: `receptionist1` / `recep123`
- **Receptionist**: `receptionist2` / `recep456`

## Next Steps (Optional Enhancements)
- [ ] Add user management interface for admins
- [ ] Add feedback status update functionality
- [ ] Add email notifications for feedback
- [ ] Add activity logging for audit trail
- [ ] Add admin settings page for role management
