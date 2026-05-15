# Entity Relationship Diagram (ER Diagram)

## Hotel Management System Database Schema

### Entities and Relationships

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                     HOTEL MANAGEMENT SYSTEM - ER DIAGRAM                    │
│                    (With Role-Based Access & Feedback)                      │
└─────────────────────────────────────────────────────────────────────────────┘

                          ┌──────────────────┐
                          │      Users       │
                          │ (Admin/Receptionist)
                          │   roles stored   │
                          │    in lowercase  │
                          └────────┬─────────┘
                                   │
                ┌──────────────────┼──────────────────┐
                │                  │                  │
                │ 1                │ 1                │ 1:M
                │                  │                  │
       ┌────────▼─────────┐ ┌──────▼──────┐  ┌──────▼────────┐
       │  Admin Dashboard │ │   Booking   │  │   Feedback    │
       │   (Full Access)  │ │(created_by) │  │(submitted_by) │
       │                  │ │             │  │               │
       │ - Revenue Stats  │ │ Keys:       │  │ Keys:         │
       │ - All Bookings   │ │ - booking_id│  │ - feedback_id │
       │ - All Reports    │ │ - room_id   │  │ - username(FK)│
       │ - User Mgmt      │ │ - customer_id   │ - role        │
       └────────────────── ┘ │ - created_by│  │ - priority    │
                             └──────┬──────┘  │ - status      │
       ┌────────────────────┐       │         └───────────────┘
       │ Receptionist       │       │
       │ Dashboard          │       │      (Feedback flows from
       │ (Task-Focused)     │       │       receptionist to admin)
       │                    │       │
       │ - Today's Bookings │       │
       │ - Available Rooms  │       │
       │ - Pending Checkouts│       │
       │ - Submit Feedback  │       ├─────────┐
       └────────────────────┘       │         │
                                    │ M       │ 1
                                    │         │
              ┌─────────────────────▼──────┬──▼──────────┐
              │                            │             │
              ▼                            ▼             ▼
       ┌─────────────┐           ┌──────────────┐  ┌──────────┐
       │   Customer  │           │     Room     │  │ Payment  │
       │             │ M         │              │  │          │
       │ Keys:       │───────────│ Keys:        │  │ Keys:    │
       │ - customer_ │ 1         │ - room_id    │  │ - payment│
       │   id        │           │ - room_type  │  │   _id    │
       │ - phone     │           │ - status     │  │ - booking│
       │ - id_proof_ │           │ - price      │  │   _id    │
       │   number    │           └──────────────┘  └────┬─────┘
       └─────────────┘                                  │ 1:1
                                                        │
                                                  ┌─────▼───────┐
                                                  │   Invoice   │
                                                  │             │
                                                  │ Keys:       │
                                                  │ - invoice_id│
                                                  │ - payment_id│
                                                  │ - booking_id│
                                                  └─────────────┘
```

## Detailed Entity Descriptions

### 1. USERS (Admin & Receptionist)
**Purpose:** Authenticate and manage system access with role-based routing

```sql
Attributes:
├── user_id (PK)
├── username (UNIQUE)
├── password
├── role (ENUM: 'admin', 'receptionist') -- LOWERCASE values
├── email
├── phone_number
├── is_active (Boolean)
├── created_at (TIMESTAMP)
├── updated_at (TIMESTAMP)
└── last_login (DATETIME)

Relationships:
├── Can create → Booking (1:M)
├── Can submit → Feedback (1:M) -- Receptionist only
├── Can view → Feedback (1:M) -- Admin only, all feedback
└── Redirects to → Dashboard (1:1) -- Role-specific

Constraints:
├── PK: user_id
├── UNIQUE: username
└── CHECK: role IN ('admin', 'receptionist')

Role-Based Access:
├── 'admin' role:
│   ├── Access: /admin-dashboard
│   ├── Features: Full system access
│   └── Can view: All feedback from all staff
└── 'receptionist' role:
    ├── Access: /reception-dashboard
    ├── Features: Guest operations only
    └── Can submit: Feedback and view own feedback
```

### 2. CUSTOMER (Guest Information)
**Purpose:** Store guest details for bookings

```sql
Attributes:
├── customer_id (PK)
├── first_name
├── last_name
├── phone_number
├── email
├── id_proof_type (ENUM)
├── id_proof_number (UNIQUE)
├── address
├── city
├── state
├── zip_code
├── country
├── date_of_birth
├── is_active (Boolean)
├── created_at (TIMESTAMP)
└── updated_at (TIMESTAMP)

Relationships:
├── Makes → Booking (1:M)
└── Related to → Payment (1:M via Booking)

Constraints:
├── PK: customer_id
├── UNIQUE: id_proof_number
├── UNIQUE: (phone_number, id_proof_number)
├── CHECK: id_proof_type IN ('Aadhar', 'PAN', 'Passport', 'Driving License')
└── INDEX: phone, id_proof_number

Cardinality: 1 Customer : Many Bookings
```

### 3. ROOM (Hotel Rooms)
**Purpose:** Manage room inventory and status

```sql
Attributes:
├── room_id (PK)
├── room_number (UNIQUE)
├── room_type (ENUM: Single, Double, Suite, Deluxe)
├── price_per_night
├── capacity
├── amenities
├── status (ENUM: Available, Booked, Maintenance, Out of Service)
├── floor_number
├── created_at (TIMESTAMP)
└── updated_at (TIMESTAMP)

Relationships:
├── Can be → Booked (1:M)
└── Tracked in → Booking (1:M)

Constraints:
├── PK: room_id
├── UNIQUE: room_number
├── CHECK: room_type IN ('Single', 'Double', 'Suite', 'Deluxe')
├── CHECK: status IN ('Available', 'Booked', 'Maintenance', 'Out of Service')
├── CHECK: price_per_night > 0
├── CHECK: capacity > 0
└── INDEX: status, room_type

Cardinality: 1 Room : Many Bookings
Availability: Room status prevents double booking
```

### 4. BOOKING (Reservation Records)
**Purpose:** Track all room reservations

```sql
Attributes:
├── booking_id (PK)
├── customer_id (FK → Customer)
├── room_id (FK → Room)
├── check_in_date
├── check_out_date
├── number_of_guests
├── number_of_rooms
├── booking_status (ENUM: Pending, Confirmed, Checked In, Checked Out, Cancelled)
├── special_requests
├── created_by (FK → Users)
├── created_at (TIMESTAMP)
└── updated_at (TIMESTAMP)

Relationships:
├── belongs to → Customer (M:1)
├── assigned to → Room (M:1)
├── created by → Users (M:1)
└── generates → Payment (1:1)

Constraints:
├── PK: booking_id
├── FK: customer_id REFERENCES Customer(customer_id)
├── FK: room_id REFERENCES Room(room_id)
├── FK: created_by REFERENCES Users(user_id)
├── UNIQUE: (booking_id)
├── CHECK: check_out_date > check_in_date
├── CHECK: booking_status IN ('Pending', 'Confirmed', 'Checked In', 'Checked Out', 'Cancelled')
├── CHECK: number_of_guests > 0
├── INDEX: customer_id, room_id, status, dates
└── TRIGGER: Update room status on booking

Double Booking Prevention:
├── Room marked BOOKED when booking created
├── Stored procedure checks existing bookings for date range
└── Overlapping bookings prevented by query logic

Cardinality: 
├── 1 Customer : Many Bookings
├── 1 Room : Many Bookings (not simultaneously)
└── 1 Booking : Many Payments (typically 1 payment)
```

### 5. PAYMENT (Transaction Details)
**Purpose:** Record payment information for bookings

```sql
Attributes:
├── payment_id (PK)
├── booking_id (FK → Booking)
├── total_room_charges
├── gst_rate (Default: 18)
├── gst_amount (Auto-calculated)
├── other_charges
├── total_amount
├── payment_method (ENUM)
├── payment_status (ENUM: Pending, Completed, Failed, Refunded)
├── transaction_id (UNIQUE)
├── payment_date
├── created_at (TIMESTAMP)
└── updated_at (TIMESTAMP)

Relationships:
├── belongs to → Booking (M:1)
└── generates → Invoice (1:1)

Constraints:
├── PK: payment_id
├── FK: booking_id REFERENCES Booking(booking_id)
├── UNIQUE: transaction_id
├── CHECK: payment_method IN ('Cash', 'Credit Card', 'Debit Card', 'UPI', 'Net Banking')
├── CHECK: payment_status IN ('Pending', 'Completed', 'Failed', 'Refunded')
├── CHECK: total_room_charges > 0
├── CHECK: total_amount > 0
├── INDEX: booking_id, payment_status, payment_date
└── TRIGGER: Auto-calculate GST and update payment_date

Tax Calculation:
├── Formula: GST Amount = (Total Room Charges * 18) / 100
├── Final Total = Room Charges + GST + Other Charges
└── Applied on payment completion

Cardinality: 1 Booking : 1 Payment (typically)
```

### 6. INVOICE (Bill Generation)
**Purpose:** Generate and store billing records

```sql
Attributes:
├── invoice_id (PK)
├── payment_id (FK → Payment)
├── booking_id (FK → Booking)
├── invoice_number (UNIQUE)
├── invoice_date
├── check_in_date
├── check_out_date
├── number_of_days
├── rate_per_night
├── subtotal
├── tax_amount
├── total
├── is_paid (Boolean)
└── created_at (TIMESTAMP)

Relationships:
├── belongs to → Payment (M:1)
└── belongs to → Booking (M:1)

Constraints:
├── PK: invoice_id
├── FK: payment_id REFERENCES Payment(payment_id)
├── FK: booking_id REFERENCES Booking(booking_id)
├── UNIQUE: invoice_number
├── CHECK: number_of_days > 0
├── CHECK: rate_per_night > 0
├── CHECK: subtotal > 0
├── INDEX: booking_id, invoice_date
└── TRIGGER: Set is_paid when payment completed

Invoice Number Format: INV-{booking_id}-{YYYYMMDD}

Cardinality: 1 Payment : 1 Invoice
```

### 7. FEEDBACK (Staff Feedback System - NEW)
**Purpose:** Collect receptionist feedback for admin review

```sql
Attributes:
├── feedback_id (PK)
├── username (FK → Users.username)
├── role (ENUM: 'admin', 'receptionist')
├── subject (VARCHAR(200))
├── message (TEXT)
├── priority (ENUM: Low, Medium, High, Urgent)
├── status (ENUM: Submitted, Acknowledged, Resolved)
├── created_at (TIMESTAMP)
└── updated_at (TIMESTAMP)

Relationships:
├── submitted by → Users (M:1) -- Receptionist only
└── reviewed by → Users (M:1) -- Admin only

Constraints:
├── PK: feedback_id
├── FK: username REFERENCES Users(username)
├── CHECK: role IN ('admin', 'receptionist')
├── CHECK: priority IN ('Low', 'Medium', 'High', 'Urgent')
├── CHECK: status IN ('Submitted', 'Acknowledged', 'Resolved')
├── INDEX: username, created_at
├── INDEX: priority, status
└── INDEX: created_at DESC (for sorting)

Access Control:
├── Receptionist:
│   ├── Can: Submit feedback
│   ├── Can: View own feedback
│   └── Cannot: View other staff feedback
└── Admin:
    ├── Can: View all feedback
    ├── Can: Update status
    └── Route: /feedback-list (Admin only)

Data Flow:
├── Receptionist submits feedback via /submit-feedback
├── Data stored in Feedback table
├── Admin views at /feedback-list with filters
├── Admin can update status
└── Feedback persists for audit trail

Cardinality: 1 User : Many Feedback entries
```

### 7. FEEDBACK (Staff Feedback System - NEW)
**Purpose:** Collect receptionist feedback for admin review

```sql
Attributes:
├── feedback_id (PK)
├── username (FK → Users.username)
├── role (ENUM: 'admin', 'receptionist')
├── subject (VARCHAR(200))
├── message (TEXT)
├── priority (ENUM: Low, Medium, High, Urgent)
├── status (ENUM: Submitted, Acknowledged, Resolved)
├── created_at (TIMESTAMP)
└── updated_at (TIMESTAMP)

Relationships:
├── submitted by → Users (M:1) -- Receptionist only
└── reviewed by → Users (M:1) -- Admin only

Constraints:
├── PK: feedback_id
├── FK: username REFERENCES Users(username)
├── CHECK: role IN ('admin', 'receptionist')
├── CHECK: priority IN ('Low', 'Medium', 'High', 'Urgent')
├── CHECK: status IN ('Submitted', 'Acknowledged', 'Resolved')
├── INDEX: username, created_at
├── INDEX: priority, status
└── INDEX: created_at DESC (for sorting)

Access Control:
├── Receptionist:
│   ├── Can: Submit feedback
│   ├── Can: View own feedback
│   └── Cannot: View other staff feedback
└── Admin:
    ├── Can: View all feedback
    ├── Can: Update status
    └── Route: /feedback-list (Admin only)

Data Flow:
├── Receptionist submits feedback via /submit-feedback
├── Data stored in Feedback table
├── Admin views at /feedback-list with filters
├── Admin can update status
└── Feedback persists for audit trail

Cardinality: 1 User : Many Feedback entries```

## Views for Reporting

### View 1: RoomAvailabilitySummary
```sql
Shows:
├── Room Type
├── Total Rooms
├── Available Rooms
├── Booked Rooms
└── Maintenance Rooms
```

### View 2: DailyRevenueReport
```sql
Shows:
├── Revenue Date
├── Total Bookings
├── Total Payments
├── Total Revenue
└── Average Payment
```

### View 3: MonthlyRevenueReport
```sql
Shows:
├── Month
├── Total Bookings
├── Total Revenue
└── Average Payment
```

### View 4: BookingDetailsView
```sql
Shows:
├── Booking Information
├── Customer Details
├── Room Details
├── Duration
└── Guest Count
```

## Stored Procedures

### 1. CheckAvailableRooms
**Purpose:** Find available rooms for date range and type
```
Input: check_in_date, check_out_date, room_type
Output: List of available rooms with details
Logic: 
├── Filter by room_type
├── Check status = 'Available'
└── Exclude booked dates using subquery
```

### 2. BookRoom
**Purpose:** Create booking and update room status
```
Input: customer_id, room_id, dates, guests, requests, user_id
Output: booking_id
Logic:
├── Insert into Booking
├── Update Room status to 'Booked'
└── Transaction with rollback on error
```

### 3. CalculateBill
**Purpose:** Calculate total bill amount
```
Input: booking_id
Output: subtotal, gst_amount, total_amount
Logic:
├── Calculate days = checkout - checkin
├── Room charge = days * price_per_night
├── GST = room_charge * 18%
└── Total = room_charge + GST
```

### 4. CheckoutGuest
**Purpose:** Complete checkout and update room status
```
Input: booking_id
Output: Success/Error
Logic:
├── Update Booking status to 'Checked Out'
├── Update Room status to 'Available'
└── Transaction with rollback on error
```

## Triggers

### 1. UpdateRoomStatusOnCancelledBooking
**Event:** AFTER UPDATE on Booking
**Logic:** If booking_status changes to 'Cancelled', set room status to 'Available'

### 2. CalculateGSTOnPayment
**Event:** BEFORE INSERT on Payment
**Logic:** Auto-calculate GST amount and total amount

### 3. UpdatePaymentDate
**Event:** BEFORE UPDATE on Payment
**Logic:** Set payment_date to NOW() when payment_status changes to 'Completed'

## Role-Based Dashboard Architecture

### Admin Dashboard (`/admin-dashboard`)
**Accessible by:** Users with role = 'admin'

```
Features:
├── Statistics Widgets:
│   ├── Total Revenue (₹)
│   ├── Active Bookings count
│   ├── Available/Total Rooms
│   ├── Occupancy Rate %
│   ├── Total Customers
│   └── Booked Rooms count
├── Quick Actions (6 buttons):
│   ├── Add Customer
│   ├── Check Availability
│   ├── View Bookings
│   ├── Manage Rooms
│   ├── Reports
│   └── View Feedback (All staff)
├── System Management Panel:
│   ├── User Management
│   ├── Settings
│   └── Database Backup
└── Admin Features Panel:
    ├── Revenue Analysis
    ├── Staff Feedback Review
    └── Room Inventory Tracking
```

### Receptionist Dashboard (`/reception-dashboard`)
**Accessible by:** Users with role = 'receptionist'

```
Features:
├── Statistics Widgets (Task-focused):
│   ├── Today's Bookings
│   ├── Available Rooms
│   └── Pending Checkouts (today)
├── Primary Tasks (4 buttons):
│   ├── Add Customer
│   ├── Check Availability
│   ├── Book Room
│   └── Process Payment
├── Guest Services:
│   ├── Customer Management
│   ├── Payment Processing
│   └── Invoice Generation
├── Feedback Section:
│   ├── Submit Feedback (with priority)
│   ├── View own feedback
│   └── Status tracking
└── Quick Tips:
    ├── Daily best practices
    └── Helpful reminders
```

### Navigation Control (base.html)
**Role-based visibility:**
```
if role == 'admin':
  ├── Show admin-only links:
  │   ├── Manage Rooms
  │   ├── Reports
  │   ├── View All Feedback
  │   └── User Management
  └── Redirect: /admin-dashboard

if role == 'receptionist':
  ├── Show receptionist-only links:
  │   ├── Customer Management
  │   ├── Submit Feedback
  │   └── Payments
  └── Redirect: /reception-dashboard
```

## Relationships Summary

| From | To | Type | Cardinality | Description |
|------|-----|------|-------------|----------|
| Users | Booking | creates | 1:M | User creates bookings |
| Users | Feedback | submits | 1:M | Receptionist submits feedback |
| Customer | Booking | makes | 1:M | Customer makes multiple bookings |
| Room | Booking | assigned in | 1:M | Room assigned to multiple bookings |
| Booking | Payment | generates | 1:1 | Each booking has one payment |
| Payment | Invoice | generates | 1:1 | Each payment generates one invoice |
| Feedback | Admin | reviewed by | M:1 | Multiple feedback reviewed by one admin |

## Feedback System Data Flow

```
┌────────────────────────────────────────────────────────────────────────────┐
│                    FEEDBACK SYSTEM WORKFLOW                    │
└────────────────────────────────────────────────────────────────────────────┘

1. SUBMISSION PHASE:
   Receptionist dashboard
   └─> Submit Feedback form
       ├─> Subject: Text input
       ├─> Message: Textarea
       ├─> Priority: Low/Medium/High/Urgent
       └─> Status: Initially 'Submitted'

2. STORAGE PHASE:
   POST /submit-feedback
   └─> Insert into Feedback table
       ├─> username (from session)
       ├─> role (from session)
       ├─> subject, message
       ├─> priority (from form)
       ├─> status = 'Submitted'
       └─> created_at = NOW()

3. REVIEW PHASE:
   Admin accesses /feedback-list
   ├─> @admin_required decorator validates
   ├─> Query all Feedback records
   └─> Display with filters:
       ├─> Sort by priority
       ├─> Filter by status
       └─> Show staff member who submitted

4. UPDATE PHASE (Admin only):
   Admin updates feedback status
   ├─> Can change status to 'Acknowledged' or 'Resolved'
   ├─> updated_at timestamp updates
   └─> Changes persisted to database

5. AUDIT TRAIL:
   ├─> All feedback retained
   ├─> Timestamps preserved
   ├─> Receptionist cannot delete
   └─> Admin can view history
```

## Access Control & Decorators

### Decorator Stack
```python
@login_required         # Session must exist
@admin_required         # role must be 'admin'
@receptionist_required  # role must be 'admin' OR 'receptionist'
@staff_required         # role must be 'admin' OR 'receptionist'
```

### Protected Routes
```
Admin Only:
├─ /admin-dashboard          (admin_required)
├─ /feedback-list            (admin_required)
├─ /manage-rooms             (admin_required)
├─ /reports                  (admin_required)
└─ /user-management          (admin_required)

Both Roles:
├─ /reception-dashboard      (receptionist_required)
├─ /add-customer             (receptionist_required)
├─ /check-availability       (receptionist_required)
├─ /book-room                (receptionist_required)
├─ /submit-feedback          (receptionist_required)
├─ /my-feedback              (receptionist_required)
└─ /process-payment          (receptionist_required)

All Logged-In Users:
├─ /logout                   (login_required)
└─ /user-profile             (login_required)
```

## Database Normalization

### Normalization Level: 3NF (Third Normal Form)

**1NF (First Normal Form):**
- ✅ All attributes are atomic
- ✅ No repeating groups
- ✅ Each cell contains single value

**2NF (Second Normal Form):**
- ✅ In 1NF
- ✅ All non-key attributes fully depend on primary key
- ✅ No partial dependencies

**3NF (Third Normal Form):**
- ✅ In 2NF
- ✅ No transitive dependencies
- ✅ Non-key attributes depend only on primary key

## Data Types Used

```
INT              - Numeric IDs, quantities
VARCHAR(n)       - Text fields (names, addresses)
DECIMAL(10,2)    - Currency amounts
DATE             - Date values
DATETIME         - Date and time values
TIMESTAMP        - Auto-managed timestamps
ENUM             - Fixed set values
BOOLEAN          - True/False values
TEXT             - Large text fields
```

## Constraints Applied

```
PRIMARY KEY      - Unique identification
FOREIGN KEY      - Referential integrity
UNIQUE           - Prevent duplicates
CHECK            - Value validation
NOT NULL         - Required fields
DEFAULT          - Default values
AUTO_INCREMENT   - Auto-generate IDs
INDEX            - Query performance
```

## Feedback System Data Flow

```
┌─────────────────────────────────────────────────────────────────┐
│                    FEEDBACK SYSTEM WORKFLOW                    │
└─────────────────────────────────────────────────────────────────┘

1. SUBMISSION PHASE:
   Receptionist dashboard
   └─> Submit Feedback form
       ├─> Subject: Text input
       ├─> Message: Textarea
       ├─> Priority: Low/Medium/High/Urgent
       └─> Status: Initially 'Submitted'

2. STORAGE PHASE:
   POST /submit-feedback
   └─> Insert into Feedback table
       ├─> username (from session)
       ├─> role (from session)
       ├─> subject, message
       ├─> priority (from form)
       ├─> status = 'Submitted'
       └─> created_at = NOW()

3. REVIEW PHASE:
   Admin accesses /feedback-list
   ├─> @admin_required decorator validates
   ├─> Query all Feedback records
   └─> Display with filters:
       ├─> Sort by priority
       ├─> Filter by status
       └─> Show staff member who submitted

4. UPDATE PHASE (Admin only):
   Admin updates feedback status
   ├─> Can change status to 'Acknowledged' or 'Resolved'
   ├─> updated_at timestamp updates
   └─> Changes persisted to database

5. AUDIT TRAIL:
   ├─> All feedback retained
   ├─> Timestamps preserved
   ├─> Receptionist cannot delete
   └─> Admin can view history
```

## Access Control & Decorators

### Decorator Stack
```python
@login_required         # Session must exist
@admin_required         # role must be 'admin'
@receptionist_required  # role must be 'admin' OR 'receptionist'
@staff_required         # role must be 'admin' OR 'receptionist'
```

### Protected Routes
```
Admin Only:
├── /admin-dashboard          (admin_required)
├── /feedback-list            (admin_required)
├── /manage-rooms             (admin_required)
├── /reports                  (admin_required)
└── /user-management          (admin_required)

Both Roles:
├── /reception-dashboard      (receptionist_required)
├── /add-customer             (receptionist_required)
├── /check-availability       (receptionist_required)
├── /book-room                (receptionist_required)
├── /submit-feedback          (receptionist_required)
├── /my-feedback              (receptionist_required)
└── /process-payment          (receptionist_required)

All Logged-In Users:
├── /logout                   (login_required)
└── /user-profile             (login_required)
```

---

**ER Diagram Created:** May 2024
**Database Version:** 2.0 (With RBAC & Feedback System)
**Last Updated:** May 2026 (Added separate dashboards for Admin & Receptionist, Feedback System, Role-based Access Control)
