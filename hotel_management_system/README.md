# Hotel Management System

A complete, professional Hotel Management System built with Python (Flask), MySQL, HTML5, CSS3, and JavaScript. This project is designed for DBMS mini projects and provides a full-stack solution with authentication, room booking, payments, and comprehensive reporting.

## Table of Contents

- [Features](#features)
- [Technology Stack](#technology-stack)
- [System Requirements](#system-requirements)
- [Installation & Setup](#installation--setup)
- [Project Structure](#project-structure)
- [Usage Guide](#usage-guide)
- [Database Schema](#database-schema)
- [API Endpoints](#api-endpoints)
- [Screenshots](#screenshots)
- [Demo Credentials](#demo-credentials)
- [Troubleshooting](#troubleshooting)
- [Future Enhancements](#future-enhancements)

## Features

### 1. **Authentication System**
- ✅ Secure login with username and password
- ✅ Role-based access control (Admin & Receptionist)
- ✅ Session management
- ✅ User activity tracking with last login

### 2. **Dashboard - Role-Based**
- ✅ **Admin Dashboard** - Comprehensive statistics and full system control
  - Total Revenue tracking
  - Active Bookings count
  - Room Occupancy Rate
  - Customer Management
  - Access to all system features
- ✅ **Receptionist Dashboard** - Guest interaction focused
  - Today's Bookings
  - Available Rooms
  - Pending Checkouts
  - Quick access to guest operations
  - Feedback submission capability
- ✅ Role-specific navigation menus
- ✅ Access control and restricted features

### 3. **Customer Management**
- ✅ Add new customers with complete details
- ✅ Search and filter customers
- ✅ ID proof verification (Aadhar, PAN, Passport, Driving License)
- ✅ Address and contact information management
- ✅ View customer history

### 4. **Room Management**
- ✅ Add and manage hotel rooms
- ✅ Room status tracking (Available, Booked, Maintenance, Out of Service)
- ✅ Room type classification (Single, Double, Suite, Deluxe)
- ✅ Amenities listing
- ✅ Price and capacity management

### 5. **Room Availability Check**
- ✅ Search available rooms by date range
- ✅ Filter by room type
- ✅ View room details and pricing
- ✅ Prevent double booking with database constraints

### 6. **Booking System**
- ✅ One-click room booking
- ✅ Automatic room assignment
- ✅ Check-in and check-out date management
- ✅ Special requests notes
- ✅ Booking status tracking

### 7. **Payment System**
- ✅ Automatic bill calculation
- ✅ GST/Tax calculation (18%)
- ✅ Multiple payment methods (Cash, Card, UPI, Net Banking)
- ✅ Payment status tracking
- ✅ Transaction ID generation

### 8. **Checkout System**
- ✅ Final bill generation
- ✅ Automatic room status update to available
- ✅ Invoice generation
- ✅ Payment receipt

### 9. **Feedback System**
- ✅ Receptionist feedback submission
- ✅ Priority levels (Low, Medium, High, Urgent)
- ✅ Admin can view all staff feedback
- ✅ Feedback history tracking
- ✅ Issue and suggestion management

### 10. **Reports & Analytics**
- ✅ Daily revenue report
- ✅ Monthly revenue analysis
- ✅ Room availability summary
- ✅ Occupancy statistics
- ✅ Export functionality

### 11. **Database Features**
- ✅ MySQL with proper schema
- ✅ Primary and Foreign Key constraints
- ✅ Triggers for automatic updates
- ✅ Stored procedures for complex operations
- ✅ Views for reporting
- ✅ Indexes for performance optimization
- ✅ Role-based access control in database

## Technology Stack

### Backend
- **Framework:** Flask 3.0.0
- **Language:** Python 3.8+
- **Database:** MySQL 8.0+
- **Database Connector:** mysql-connector-python 8.2.0

### Frontend
- **HTML5:** Semantic markup
- **CSS3:** Bootstrap 5.3.0, Custom Styles
- **JavaScript:** Vanilla JS, jQuery 3.6.4
- **Icons:** Font Awesome 6.4.0

### Tools & Libraries
- Python-dotenv: Environment configuration
- Werkzeug: WSGI utilities

## System Requirements

### Software Requirements
- Python 3.8 or higher
- MySQL 8.0 or higher
- Any modern web browser (Chrome, Firefox, Safari, Edge)
- Git (optional)

### Hardware Requirements (Minimum)
- RAM: 2 GB
- Storage: 500 MB
- Processor: Dual-core 2.0 GHz or higher

## Installation & Setup

### Step 1: Prerequisites Installation

#### Windows Users:
```bash
# Install Python from https://www.python.org/downloads/
# Install MySQL from https://dev.mysql.com/downloads/mysql/

# Verify installations
python --version
mysql --version
```

#### macOS/Linux Users:
```bash
# Using Homebrew (macOS)
brew install python@3.11
brew install mysql@8.0

# Using apt (Linux - Ubuntu/Debian)
sudo apt-get install python3
sudo apt-get install mysql-server
```

### Step 2: Clone the Project

```bash
# Navigate to your desired directory
cd path/to/project

# If you have the project as zip, extract it
# Or if using git
git clone <repository-url>

cd hotel_management_system
```

### Step 3: Create MySQL Database

1. **Connect to MySQL:**
```bash
mysql -u root -p
# Enter your MySQL root password when prompted
```

2. **Run the database setup script:**
```bash
source database/hotel_management.sql;
```

Or in MySQL client:
```sql
mysql> source database/hotel_management.sql;
```

3. **Verify database creation:**
```sql
USE hotel_management_db;
SHOW TABLES;
```

### Step 4: Setup Python Environment

1. **Navigate to backend directory:**
```bash
cd backend
```

2. **Create virtual environment:**
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

### Step 5: Configure Database Connection

Edit `backend/config.py` and update the database credentials:

```python
class Config:
    # ... existing config ...
    
    # Database settings
    DB_HOST = 'localhost'
    DB_PORT = 3306
    DB_USER = 'root'              # Your MySQL username
    DB_PASSWORD = 'your_password'  # Your MySQL password
    DB_NAME = 'hotel_management_db'
```

### Step 6: Run the Application

1. **Make sure virtual environment is activated:**
```bash
# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

2. **Start the Flask application:**
```bash
python app.py
```

3. **Access the application:**
- Open your browser and navigate to: `http://localhost:5000`
- You should see the login page

## Project Structure

```
hotel_management_system/
│
├── backend/
│   ├── app.py                 # Main Flask application
│   ├── config.py             # Configuration settings
│   ├── database.py           # Database connection class
│   ├── requirements.txt       # Python dependencies
│   │
│   ├── templates/            # HTML templates
│   │   ├── base.html                    # Base layout template (role-based navigation)
│   │   ├── login.html                   # Login page
│   │   ├── dashboard.html               # Dashboard redirect
│   │   ├── admin_dashboard.html         # Admin dashboard (comprehensive stats)
│   │   ├── receptionist_dashboard.html  # Receptionist dashboard (task-focused)
│   │   ├── add_customer.html            # Add customer form
│   │   ├── customers.html               # Customer list
│   │   ├── check_availability.html      # Room availability check
│   │   ├── book_room.html               # Booking form
│   │   ├── bookings.html                # Bookings list
│   │   ├── payment.html                 # Payment form
│   │   ├── invoice.html                 # Invoice page
│   │   ├── rooms.html                   # Room management (admin only)
│   │   ├── reports.html                 # Reports and analytics (admin only)
│   │   ├── feedback.html                # Feedback form and list
│   │   └── error.html                   # Error page
│   │
│   └── static/
│       ├── css/
│       │   └── style.css            # Custom styles
│       └── js/
│           └── script.js            # JavaScript utilities
│
├── database/
│   └── hotel_management.sql   # Database schema and sample data
│
├── docs/
│   ├── ER_DIAGRAM.md          # Entity Relationship Diagram
│   ├── DATABASE_SCHEMA.md     # Database documentation
│   ├── API_ENDPOINTS.md       # API documentation
│   └── SETUP_GUIDE.md         # Setup guide
│
└── README.md                  # This file
```

## Usage Guide

### Login & Dashboard Access

1. Navigate to `http://localhost:5000`
2. Use one of the demo credentials:
   - **Admin:** username: `admin` | password: `admin123`
   - **Receptionist:** username: `receptionist1` | password: `recep123`

#### Admin Dashboard
After login as Admin, you will see:
- **Statistics Cards:**
  - Total Revenue (₹)
  - Active Bookings (count)
  - Available/Total Rooms
  - Occupancy Rate (%)
  - Total Customers
  - Booked Rooms
- **Quick Actions:** Add Customer, Check Rooms, Book Room, Manage Rooms, Reports, Feedback
- **Navigation:** Full access to Rooms Management and Reports
- **Admin Features:** View all staff feedback, system management options
- **Restricted Access:** Cannot access receptionist-only features

#### Receptionist Dashboard
After login as Receptionist, you will see:
- **Statistics Cards:**
  - Today's Bookings (today count)
  - Available Rooms (count)
  - Pending Checkouts (today's checkouts)
- **Primary Tasks:** Add Customer, Check Availability, Book Room, View Bookings
- **Navigation:** Limited to guest interaction features
- **Receptionist Features:** Submit feedback, view own feedback, customer management
- **Restricted Access:** Cannot access Rooms Management or Reports
- **Security:** Direct URL access to admin-only pages returns 403 error

### Main Workflow

#### Step 1: Add Customer
1. Click "Add Customer" in navigation
2. Fill in customer details (Name, Phone, ID Proof, Address)
3. Click "Add Customer" button
4. Confirmation message appears

#### Step 2: Check Room Availability
1. Click "Check Rooms" in navigation
2. Select Check-in and Check-out dates
3. Select Room Type
4. Click "Search Rooms"
5. Available rooms are displayed with pricing

#### Step 3: Book Room
1. Click on "Book Room" for desired room
2. Search and select customer
3. Enter number of guests
4. Add special requests (optional)
5. Review booking summary
6. Click "Proceed to Payment"

#### Step 4: Process Payment
1. Select payment method
2. Add other charges (optional)
3. Review bill summary
4. Click "Process Payment"
5. Payment confirmation message

#### Step 5: Generate Invoice
1. Invoice is automatically generated
2. Click "Print Invoice" to print
3. Click "Download PDF" to save (with appropriate library)
4. View payment receipt

#### Step 6: Checkout
1. Go to Bookings page
2. Find the completed booking
3. Click "Checkout"
4. Room status automatically updates to Available

### Managing Rooms

1. Click "Rooms" in navigation
2. View all hotel rooms
3. Click "Add Room" to add new room
4. Update room status using dropdown (Available, Maintenance, Out of Service)

### Viewing Reports

1. Click "Reports" in navigation
2. View statistics cards:
   - Current Month Revenue
   - Today's Bookings
   - Total Rooms
3. View detailed tables:
   - Room Availability Summary
   - Monthly Revenue Report
   - Daily Revenue Report

## Database Schema

### Tables Overview

| Table | Purpose | Key Fields |
|-------|---------|-----------|
| Users | Authentication & Authorization | user_id, username, role (admin/receptionist) |
| Customer | Guest Information | customer_id, first_name, last_name, phone, id_proof |
| Room | Room Details | room_id, room_number, room_type, price_per_night, status |
| Booking | Reservation Records | booking_id, customer_id, room_id, check_in_date, check_out_date, status |
| Payment | Payment Information | payment_id, booking_id, total_amount, payment_method, status |
| Invoice | Bill Generation | invoice_id, payment_id, booking_id, invoice_number, total |
| Feedback | Staff Feedback System | id, username, role, subject, message, priority, status, created_at |

### Key Constraints

- **Primary Keys:** Every table has unique identifier
- **Foreign Keys:** Referential integrity maintained
- **Unique Constraints:** ID Proof Numbers, Room Numbers, Usernames
- **Check Constraints:** Check-out date > Check-in date
- **Triggers:** Automatic GST calculation, Room status updates
- **Stored Procedures:** Complex operations handled efficiently
- **Views:** Pre-defined queries for reporting

## API Endpoints

### Authentication
- `POST /login` - User login (redirects to role-specific dashboard)
- `GET /logout` - User logout

### Dashboard
- `GET /dashboard` - Dashboard redirect (routes to admin or receptionist dashboard)
- `GET /admin-dashboard` - Admin dashboard (admin only)
- `GET /reception-dashboard` - Receptionist dashboard (receptionist only)

### Customers
- `GET /add-customer` - Add customer form
- `POST /add-customer` - Save new customer
- `GET /customers` - Customer list page
- `POST /customers` - Search customers

### Rooms (Admin Only)
- `GET /rooms` - Room management page
- `POST /rooms` - Room operations (get_all, add, update_status)

### Availability (Admin & Receptionist)
- `GET /check-availability` - Availability search form
- `POST /check-availability` - Search available rooms

### Bookings (Admin & Receptionist)
- `GET /book-room` - Booking form
- `POST /book-room` - Create booking
- `GET /bookings` - Bookings list
- `POST /bookings` - Search bookings
- `GET /api/booking-details/<id>` - Get booking details

### Payment & Checkout (Admin & Receptionist)
- `GET /payment/<id>` - Payment form
- `POST /payment/<id>` - Process payment
- `POST /checkout/<id>` - Checkout guest

### Reports (Admin Only)
- `GET /reports` - Reports and analytics
- `GET /invoice/<id>` - Generate invoice

### Feedback (Admin & Receptionist)
- `GET /feedback` - View feedback (admin sees all, receptionist sees own)
- `POST /feedback` - Receptionist feedback form
- `POST /api/feedback` - Submit feedback via AJAX

## Demo Credentials

| Role | Username | Password | Access Level |
|------|----------|----------|--------------|
| Admin | admin | admin123 | Full access to all features |
| Receptionist | receptionist1 | recep123 | Booking and customer management |
| Receptionist | receptionist2 | recep456 | Booking and customer management |

## Entity-Relationship Diagram (ER Diagram)

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    HOTEL MANAGEMENT SYSTEM - ER DIAGRAM                     │
└─────────────────────────────────────────────────────────────────────────────┘

                              ┌──────────────┐
                              │    USERS     │
                              ├──────────────┤
                              │ user_id (PK) │
                              │ username     │
                              │ password     │
                              │ role (enum)  │  ◄─── admin / receptionist
                              │ email        │
                              │ last_login   │
                              └──────────────┘
                                     │
                                     │ creates
                                     │
                  ┌──────────────────┼──────────────────┐
                  │                  │                  │
                  │                  │                  │
                  ▼                  ▼                  ▼
         ┌──────────────┐    ┌──────────────┐    ┌────────────────┐
         │    FEEDBACK  │    │   CUSTOMER   │    │     BOOKING    │
         ├──────────────┤    ├──────────────┤    ├────────────────┤
         │ id (PK)      │    │ customer_id  │    │ booking_id(PK) │
         │ username(FK) │    │ first_name   │    │ customer_id(FK)│
         │ role         │    │ last_name    │    │ room_id (FK)   │
         │ subject      │    │ phone        │    │ check_in_date  │
         │ message      │    │ email        │    │ check_out_date │
         │ priority     │    │ id_proof     │    │ status         │
         │ status       │    │ address      │    │ num_guests     │
         │ created_at   │    │ city         │    │ created_at     │
         └──────────────┘    │ state        │    └────────────────┘
                             │ zip_code     │           │
                             │ country      │           │
                             │ created_at   │           │
                             └──────────────┘           │
                                     │                  │
                                     │                  │
                                     └──────────┬───────┘
                                                │
                                                │ references
                                                │
                                                ▼
                                     ┌──────────────────┐
                                     │      ROOM        │
                                     ├──────────────────┤
                                     │ room_id (PK)     │
                                     │ room_number      │
                                     │ room_type        │
                                     │ price_per_night  │
                                     │ capacity         │
                                     │ amenities        │
                                     │ status           │
                                     │ floor_number     │
                                     │ created_at       │
                                     └──────────────────┘


         ┌──────────────────┐
         │     PAYMENT      │
         ├──────────────────┤
         │ payment_id (PK)  │
         │ booking_id (FK)  │─────┐
         │ total_amount     │     │ references
         │ payment_method   │     │
         │ status           │     │
         │ payment_date     │     │
         │ created_at       │     │
         └──────────────────┘     │
                                  │
                    ┌─────────────┘
                    │
                    ▼
         ┌──────────────────┐
         │     INVOICE      │
         ├──────────────────┤
         │ invoice_id (PK)  │
         │ payment_id (FK)  │
         │ booking_id (FK)  │
         │ invoice_number   │
         │ check_in_date    │
         │ check_out_date   │
         │ num_days         │
         │ subtotal         │
         │ tax_amount       │
         │ total            │
         │ is_paid          │
         │ created_at       │
         └──────────────────┘


RELATIONSHIPS:
─────────────
• Users (1) ──── (Many) Feedback (Receptionist submits feedback)
• Customer (1) ──── (Many) Booking (Customer makes bookings)
• Room (1) ──── (Many) Booking (Room has many bookings)
• Booking (1) ──── (One) Payment (One payment per booking)
• Payment (1) ──── (One) Invoice (One invoice per payment)

CONSTRAINTS:
────────────
✓ PRIMARY KEYS: Unique identification for all records
✓ FOREIGN KEYS: Referential integrity maintained
✓ CHECK: check_out_date > check_in_date
✓ UNIQUE: username, room_number, id_proof_number
✓ DEFAULT: status defaults, timestamps
✓ ENUM: role (admin, receptionist), payment_method, status values
```

## Data Flow Diagram

```
LOGIN
  ↓
[Username & Password] → [Users Table Check]
  ↓
[Role Verification] → (admin) → [Admin Dashboard]
                   ↘ (receptionist) → [Receptionist Dashboard]

ADMIN DASHBOARD
  ├─ Dashboard → [Reports, Statistics]
  ├─ Rooms Management → [Add, Update, Delete Rooms]
  ├─ Reports → [Revenue, Occupancy Analytics]
  ├─ View Feedback → [All Staff Feedback]
  └─ Full Access

RECEPTIONIST DASHBOARD
  ├─ Dashboard → [Today's Stats]
  ├─ Customer Management → [Add, Search Customers]
  ├─ Bookings → [Create, View Bookings]
  ├─ Payments → [Process, Track Payments]
  ├─ Invoices → [Generate, View Invoices]
  ├─ Submit Feedback → [Report Issues/Suggestions]
  └─ Restricted Access → [No Rooms, Reports, Admin features]
```

## Role-Based Access Matrix

```
FEATURE                 ADMIN    RECEPTIONIST
─────────────────────────────────────────────
Dashboard               ✓        ✓ (different view)
Add Customer            ✓        ✓
View Customers          ✓        ✓
Check Availability      ✓        ✓
Book Room               ✓        ✓
View Bookings           ✓        ✓
Process Payment         ✓        ✓
Generate Invoice        ✓        ✓
Manage Rooms            ✓        ✗
View Reports            ✓        ✗
View All Feedback       ✓        ✗
Submit Feedback         ✓        ✓
Manage Users            ✓        ✗
System Settings         ✓        ✗
─────────────────────────────────────────────
```

## Screenshots Description

### 1. Login Page
- Professional gradient background
- Form validation
- Demo credentials display
- Error handling
- Secure password entry

### 2. Admin Dashboard
- **Statistics Widgets:**
  - Total Revenue (₹) with gradient icon
  - Active Bookings count
  - Available/Total Rooms ratio
  - Occupancy Rate percentage
  - Total Customers count
  - Booked Rooms count
- **Quick Actions:** 6 action buttons for all features
- **System Management Panel:** User management, settings, database backup
- **Admin Features Panel:** Revenue analysis, staff feedback, room inventory
- **Full System Access:** Links to all modules

### 3. Receptionist Dashboard
- **Statistics Widgets:**
  - Today's Bookings (focused on current day)
  - Available Rooms (for quick reference)
  - Pending Checkouts (today's checkouts)
- **Primary Tasks:** 4 action buttons for guest operations
- **Guest Services:** Customer management, payments, invoicing
- **Feedback Section:** Easy access to submit feedback
- **Quick Tips:** Best practices for daily operations
- **Limited Access:** No admin features visible

### 4. Add Customer
- Comprehensive form
- ID proof type selection (Aadhar, PAN, Passport, DL)
- Address information
- Form validation
- Search existing customers option

### 5. Check Availability
- Date range selection
- Room type filtering
- Available rooms display with pricing
- Real-time availability check
- Prevent double booking

### 6. Booking Form
- Customer search and selection
- Booking details capture
- Room assignment
- Summary panel
- Validation before submission

### 7. Payment Page
- Guest information display
- Automatic bill calculation
- Payment method selection (Cash, Card, UPI, Net Banking)
- GST calculation (18%)
- Receipt generation

### 8. Feedback Form (Receptionist)
- Subject input
- Detailed message textarea
- Priority selection (Low, Medium, High, Urgent)
- Easy submission
- Submission confirmation

### 9. Feedback View (Admin)
- All staff feedback in table format
- Priority color indicators
- Staff member and role display
- Timestamp tracking
- Status updates available

### 10. Invoice
- Professional invoice template
- Itemized billing breakdown
- Payment status display
- Guest and booking details
- Print/Download options

### 11. Reports (Admin Only)
- Statistics cards
- Revenue reports (daily/monthly)
- Room occupancy
- Booking analytics
- Export options

## Troubleshooting

### 1. Login Page
- Professional gradient background
- Form validation
- Demo credentials display
- Error handling

### 2. Dashboard
- Statistics cards (Bookings, Available Rooms, Revenue)
- Quick navigation buttons
- System information

### 3. Add Customer
- Comprehensive form
- ID proof type selection
- Address information
- Form validation

### 4. Check Availability
- Date range selection
- Room type filtering
- Available rooms display with pricing
- Real-time availability

### 5. Booking Form
- Customer search
- Booking details
- Summary panel
- Validation

### 6. Payment Page
- Guest information display
- Bill calculation
- Payment method selection
- Receipt generation

### 7. Invoice
- Professional invoice template
- Itemized billing
- Payment status
- Print/Download options

### 8. Reports
- Statistics cards
- Revenue reports
- Room occupancy
- Export options

## Troubleshooting

### Issue: "Cannot connect to database"
**Solution:**
1. Verify MySQL is running:
```bash
# Windows
mysql -u root -p

# macOS/Linux
mysql -u root -p
```
2. Check database credentials in `config.py`
3. Ensure database is created: `SHOW DATABASES;`

### Issue: "Module not found" error
**Solution:**
1. Activate virtual environment
2. Install requirements: `pip install -r requirements.txt`
3. Verify Python version: `python --version`

### Issue: "Port 5000 already in use"
**Solution:**
1. Change port in `config.py`:
```python
PORT = 5001  # or any available port
```
2. Access application at `http://localhost:5001`

### Issue: "Login fails with correct credentials"
**Solution:**
1. Check if demo data is inserted: `SELECT * FROM users;`
2. Run database setup again
3. Clear browser cache and cookies

### Issue: "Room booking fails"
**Solution:**
1. Verify customer is added first
2. Ensure room is available for selected dates
3. Check room status is "Available"

## Frequently Asked Questions (FAQ)

**Q1: Can I change the theme colors?**
A: Yes! Edit `backend/static/css/style.css` and modify the CSS variables in the `:root` section.

**Q2: How to add more users?**
A: Connect to MySQL and insert into Users table:
```sql
INSERT INTO Users (username, password, role) VALUES ('newuser', 'password', 'Receptionist');
```

**Q3: Can I export reports to PDF?**
A: The invoice printing is built-in. For full PDF export, use a library like jsPDF.

**Q4: How to backup the database?**
A: Use MySQL dump:
```bash
mysqldump -u root -p hotel_management_db > backup.sql
```

**Q5: Can multiple receptionists work simultaneously?**
A: Yes! The system supports concurrent sessions with session management.

## Future Enhancements

1. **Email Notifications** - Send confirmation emails to guests and feedback acknowledgments
2. **SMS Integration** - Send booking confirmations and checkout reminders via SMS
3. **Mobile App** - React Native mobile application for on-the-go management
4. **Advanced Reports** - PDF export, interactive charts, statistics dashboards
5. **Inventory Management** - Track housekeeping supplies and maintenance requests
6. **Guest Reviews** - Rating and detailed feedback system for guests
7. **Loyalty Program** - Points and rewards system for repeat guests
8. **Payment Gateway** - Razorpay/PayPal integration for online payments
9. **Multi-property Support** - Manage multiple hotels from single dashboard
10. **Real-time Availability** - Live room status updates using WebSockets
11. **Analytics Dashboard** - Advanced metrics and predictive analytics for admins
12. **Staff Performance Metrics** - Track receptionist booking and payment metrics
13. **Housekeeping Module** - Task assignment and tracking for housekeeping staff
14. **Guest Messaging** - Internal messaging system between guests and reception
15. **API Authentication** - JWT-based API authentication for third-party integrations

## Support & Maintenance

### Getting Help
- Check documentation in `/docs` folder
- Review error messages carefully
- Consult troubleshooting section

### Bug Reports
- Document the issue with steps to reproduce
- Include error messages
- Provide system information

### Contributions
- Create feature branches
- Follow code style guidelines
- Write clear commit messages

## License

This project is open-source and available for educational purposes.

## Author

Created for DBMS Mini Project - Hotel Management System

## Version History

**v2.0.0** - Role-Based Access Control Update (May 2026)
- ✅ Separate dashboards for Admin and Receptionist
- ✅ Role-based navigation with restricted access
- ✅ Admin Dashboard with comprehensive statistics
- ✅ Receptionist Dashboard with task-focused interface
- ✅ Staff Feedback System with priority levels
- ✅ Admin can view all staff feedback
- ✅ Route protection with 403 error handling
- ✅ Feedback table with status tracking
- ✅ Dynamic role-based menu items

**v1.0.0** - Initial Release (May 2024)
- Complete hotel management system
- Authentication and authorization
- Room booking and management
- Payment processing
- Reporting and analytics

---

## Quick Start Checklist

- [ ] Python 3.8+ installed
- [ ] MySQL 8.0+ installed and running
- [ ] Database created using `hotel_management.sql`
- [ ] Python dependencies installed (`requirements.txt`)
- [ ] Database credentials updated in `config.py`
- [ ] Flask application running on `http://localhost:5000`
- [ ] Login with demo credentials successful
- [ ] Dashboard displaying correctly

---

## Contact & Support

For questions or issues, please refer to the documentation or consult the troubleshooting guide.

**Happy Coding! 🏨**
