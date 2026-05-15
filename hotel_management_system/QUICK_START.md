# Quick Setup Guide - Hotel Management System

## ⚡ 5-Minute Quick Start

### Prerequisites
- Python 3.8+ installed
- MySQL 8.0+ installed and running
- Modern web browser

### Step 1: Download & Extract Project
```bash
cd desktop
# Extract project if in zip format
# Navigate to project folder
cd hotel_management_system
```

### Step 2: Setup Database (2 minutes)

**Windows/Mac/Linux:**
```bash
# Open MySQL
mysql -u root -p

# Paste in MySQL prompt:
source database/hotel_management.sql;

# Verify:
USE hotel_management_db;
SHOW TABLES;
# You should see 6 tables + views + procedures
```

### Step 3: Setup Python (2 minutes)

```bash
# Navigate to backend
cd backend

# Create virtual environment
python -m venv venv

# Activate (choose based on your OS):
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Step 4: Configure Database Connection (1 minute)

Edit `backend/config.py`:
```python
DB_HOST = 'localhost'
DB_PORT = 3306
DB_USER = 'root'           # Your MySQL username
DB_PASSWORD = 'your_pass'  # Your MySQL password (if any)
DB_NAME = 'hotel_management_db'
```

### Step 5: Run Application

```bash
# Make sure you're in backend directory
cd backend

# Activate virtual environment (if not already)
# Windows: venv\Scripts\activate
# Mac/Linux: source venv/bin/activate

# Start Flask
python app.py
```

**Output should show:**
```
* Running on http://127.0.0.1:5000
* Debug mode: on
```

### Step 6: Access Application

Open browser → `http://localhost:5000`

### Login Credentials

| Role | Username | Password |
|------|----------|----------|
| Admin | admin | admin123 |
| Receptionist | receptionist1 | recep123 |

---

## 🔧 Troubleshooting Quick Fixes

### "Cannot connect to MySQL"
```bash
# Check if MySQL is running
mysql -u root -p
# If error, start MySQL
# Windows: Services → MySQL
# Mac: brew services start mysql
# Linux: sudo systemctl start mysql
```

### "ModuleNotFoundError: No module named 'flask'"
```bash
# Activate virtual environment and reinstall
source venv/bin/activate
pip install -r requirements.txt
```

### "Port 5000 already in use"
Edit `backend/config.py`:
```python
PORT = 5001  # Use different port
```
Then access: `http://localhost:5001`

### "Database connection failed"
- Verify credentials in `config.py`
- Check database created: `mysql> SHOW DATABASES;`
- Check tables: `mysql> USE hotel_management_db; SHOW TABLES;`

---

## 📋 System Workflow

```
1. LOGIN
   ↓
2. ADD CUSTOMER (if new customer)
   ↓
3. CHECK ROOM AVAILABILITY
   ├─ Select dates
   ├─ Select room type
   └─ View available rooms
   ↓
4. BOOK ROOM
   ├─ Select customer
   ├─ Confirm room & dates
   └─ Review summary
   ↓
5. PROCESS PAYMENT
   ├─ Select payment method
   ├─ Calculate bill (automatic)
   └─ Confirm payment
   ↓
6. GENERATE INVOICE
   ├─ View receipt
   ├─ Print invoice
   └─ Checkout guest
   ↓
7. ROOM BECOMES AVAILABLE
```

---

## 🎯 Main Features

✅ **Authentication** - Secure login (Admin/Receptionist)
✅ **Customer Management** - Add, search, view customers
✅ **Room Management** - Manage rooms and availability
✅ **Booking System** - Book rooms with date selection
✅ **Payment Processing** - Calculate bills with GST
✅ **Invoice Generation** - Auto-generated receipts
✅ **Reporting** - Revenue and occupancy reports
✅ **Database** - MySQL with procedures, triggers, views

---

## 📁 Project Structure

```
hotel_management_system/
├── backend/
│   ├── app.py              ← Main application
│   ├── config.py           ← Database configuration
│   ├── database.py         ← Database connection
│   ├── requirements.txt    ← Python packages
│   ├── templates/          ← HTML pages
│   └── static/            ← CSS & JavaScript
├── database/
│   └── hotel_management.sql ← Database schema
├── docs/
│   └── ER_DIAGRAM.md       ← Database diagram
└── README.md               ← Full documentation
```

---

## 🗄️ Database Info

**Database Name:** `hotel_management_db`

**Tables (6):**
1. Users - Login & Authorization
2. Customer - Guest Information
3. Room - Room Details
4. Booking - Reservations
5. Payment - Transaction Details
6. Invoice - Billing Records

**Advanced Features:**
- ✅ Stored Procedures (4)
- ✅ Triggers (3)
- ✅ Views (4)
- ✅ Indexes (for performance)

---

## 💡 Demo Data

**Sample Users:**
- admin / admin123 (Admin role - full access)
- receptionist1 / recep123 (Receptionist - booking only)
- receptionist2 / recep456 (Receptionist - booking only)

**Sample Rooms:**
- 8 rooms across 4 types
- 2 floors (1 & 2)
- Prices: ₹2000 to ₹7000 per night
- All with different amenities

---

## 🌐 Application URLs

| URL | Purpose |
|-----|---------|
| http://localhost:5000 | Login page |
| http://localhost:5000/dashboard | Main dashboard |
| http://localhost:5000/add-customer | Add new customer |
| http://localhost:5000/check-availability | Check rooms |
| http://localhost:5000/bookings | View bookings |
| http://localhost:5000/reports | View reports |

---

## 📞 Common Tasks

### Add a New Customer
1. Click "Add Customer" in navbar
2. Fill form (Name, Phone, ID Proof, etc.)
3. Click "Add Customer" button

### Book a Room
1. Click "Check Rooms"
2. Select dates and room type
3. View available options
4. Click "Book Room"
5. Select customer
6. Proceed to payment

### View Reports
1. Click "Reports" in navbar
2. See revenue and occupancy stats
3. View daily/monthly breakdown

### Manage Rooms
1. Click "Rooms" in navbar
2. View all hotel rooms
3. Update room status
4. Add new rooms

---

## ✅ Verification Checklist

After setup, verify everything works:

- [ ] Python installed (python --version)
- [ ] MySQL running (mysql -u root -p)
- [ ] Database created (SHOW DATABASES;)
- [ ] Virtual environment activated
- [ ] Requirements installed (pip list)
- [ ] Flask running (python app.py)
- [ ] Can access http://localhost:5000
- [ ] Can login with admin/admin123
- [ ] Dashboard displays statistics
- [ ] Can add customer
- [ ] Can search rooms
- [ ] Can complete booking
- [ ] Can process payment
- [ ] Invoice generates
- [ ] Reports show data

---

## 📝 Notes

1. **First Time:** Database setup takes ~30 seconds
2. **Development:** Always activate virtual environment
3. **Database:** Make sure MySQL is running before starting app
4. **Credentials:** Never commit credentials to version control
5. **Backup:** Regularly backup database with mysqldump

---

## 🆘 Need Help?

Refer to:
- Full README.md for detailed guide
- docs/ER_DIAGRAM.md for database structure
- Check troubleshooting section above
- Review app.py for code structure

---

## 🚀 You're Ready!

```bash
# One last check - run this from project root:
cd backend
source venv/bin/activate  # or venv\Scripts\activate on Windows
python app.py

# Open browser:
# http://localhost:5000
```

**Enjoy the Hotel Management System! 🏨**
