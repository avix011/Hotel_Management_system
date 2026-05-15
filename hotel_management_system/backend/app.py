# ============================================================================
# HOTEL MANAGEMENT SYSTEM - FLASK BACKEND
# ============================================================================
# Main Flask Application
# ============================================================================

from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from functools import wraps
from datetime import datetime, timedelta
from decimal import Decimal
import mysql.connector
from mysql.connector import Error
import os
from config import Config
from database import Database

# Initialize Flask application
app = Flask(__name__)
app.config.from_object(Config)

# Initialize database
db = Database()

# ============================================================================
# DECORATOR: Login Required
# ============================================================================
def login_required(f):
    """Decorator to check if user is logged in"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

# ============================================================================
# DECORATOR: Admin Required
# ============================================================================
def admin_required(f):
    """Decorator to check if user is admin"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        
        # Check role from session (faster) or database
        if session.get('role') != 'admin':
            if request.method == 'POST':
                return jsonify({'success': False, 'message': 'Access Denied. Admin only.'}), 403
            return render_template('error.html', message='Access Denied. Admin only.'), 403
        
        return f(*args, **kwargs)
    return decorated_function

# ============================================================================
# DECORATOR: Receptionist Required
# ============================================================================
def receptionist_required(f):
    """Decorator to check if user is receptionist"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        
        # Receptionist or Admin can access
        if session.get('role') not in ['admin', 'receptionist']:
            if request.method == 'POST':
                return jsonify({'success': False, 'message': 'Access Denied.'}), 403
            return render_template('error.html', message='Access Denied.'), 403
        
        return f(*args, **kwargs)
    return decorated_function

# ============================================================================
# DECORATOR: Admin or Receptionist (for practical features)
# ============================================================================
def staff_required(f):
    """Decorator to check if user is staff (Admin or Receptionist)"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        
        if session.get('role') not in ['admin', 'receptionist']:
            if request.method == 'POST':
                return jsonify({'success': False, 'message': 'Access Denied.'}), 403
            return render_template('error.html', message='Access Denied.'), 403
        
        return f(*args, **kwargs)
    return decorated_function

# ============================================================================
# ROUTE: Login Page (FIXED VERSION)
# ============================================================================
@app.route('/')
@app.route('/login', methods=['GET', 'POST'])
def login():
    """Login page and authentication"""

    if request.method == 'POST':
        try:
            # Get JSON data
            data = request.get_json()

            # Validate data
            if not data:
                return jsonify({'success': False, 'message': 'No data received'}), 400

            username = data.get('username', '').strip()
            password = data.get('password', '').strip()

            # Validate inputs
            if not username or not password:
                return jsonify({'success': False, 'message': 'Username and password required'}), 400

            print(f"[LOGIN] Attempting login: {username}")

            # DB check
            if not db.connection or not db.connection.is_connected():
                if not db.connect():
                    return jsonify({'success': False, 'message': 'DB connection failed'}), 500

            user = db.execute_query(
                "SELECT id, username, role, email FROM users WHERE username=%s AND password=%s AND is_active=1",
                (username, password)
            )

            print(f"[LOGIN] Query result: {user}")

            # ================= SUCCESS LOGIN =================
            if user and len(user) > 0:

                user_data = user[0]

                # SESSION SET
                session['user_id'] = user_data['id']
                session['username'] = user_data['username']
                session['role'] = user_data['role'].strip()
                session.permanent = True

                print(f"[LOGIN] Success: {username}")

                # LAST LOGIN UPDATE
                try:
                    db.execute_update(
                        "UPDATE users SET last_login = NOW() WHERE id = %s",
                        (user_data['id'],)
                    )
                except Exception as e:
                    print(f"[LOGIN] last_login update error: {e}")

                # RETURN JSON WITH REDIRECT URL (for frontend to handle)
                if session['role'] == 'admin':
                    return jsonify({'success': True, 'message': 'Login successful', 'redirect': '/admin-dashboard'})
                else:
                    return jsonify({'success': True, 'message': 'Login successful', 'redirect': '/reception-dashboard'})

            # ================= FAILED LOGIN =================
            else:
                print(f"[LOGIN] Failed login: {username}")
                return jsonify({'success': False, 'message': 'Invalid username or password'}), 401

        except Exception as e:
            print(f"[LOGIN ERROR] {e}")
            return jsonify({'success': False, 'message': 'Server error occurred: ' + str(e)}), 500

    return render_template('login.html')

# ============================================================================
# ROUTE: Logout
# ============================================================================
@app.route('/logout')
def logout():
    """Logout and clear session"""
    session.clear()
    return redirect(url_for('login'))

# ============================================================================
# ROUTE: Universal Dashboard Redirect (Based on Role)
# ============================================================================
@app.route('/dashboard')
@login_required
def dashboard():
    """Redirect to role-specific dashboard"""
    if session.get('role') == 'admin':
        return redirect(url_for('admin_dashboard'))
    else:
        return redirect(url_for('receptionist_dashboard'))

# ============================================================================
# ROUTE: Admin Dashboard
# ============================================================================
@app.route('/admin-dashboard')
@admin_required
def admin_dashboard():
    """Admin dashboard with full statistics"""
    try:
        # Get comprehensive statistics
        total_bookings = db.execute_query("SELECT COUNT(*) as count FROM booking WHERE booking_status IN ('Confirmed', 'Checked In')")
        available_rooms = db.execute_query("SELECT COUNT(*) as count FROM room WHERE status = 'Available'")
        total_revenue = db.execute_query("SELECT SUM(total_amount) as revenue FROM payment WHERE payment_status = 'Completed'")
        total_customers = db.execute_query("SELECT COUNT(*) as count FROM customer")
        total_rooms = db.execute_query("SELECT COUNT(*) as count FROM room")
        booked_rooms = db.execute_query("SELECT COUNT(*) as count FROM room WHERE status = 'Booked'")
        
        stats = {
            'total_bookings': total_bookings[0]['count'] if total_bookings else 0,
            'available_rooms': available_rooms[0]['count'] if available_rooms else 0,
            'total_revenue': float(total_revenue[0]['revenue']) if total_revenue and total_revenue[0]['revenue'] else 0,
            'total_customers': total_customers[0]['count'] if total_customers else 0,
            'total_rooms': total_rooms[0]['count'] if total_rooms else 0,
            'booked_rooms': booked_rooms[0]['count'] if booked_rooms else 0,
            'occupancy_rate': round((booked_rooms[0]['count'] / total_rooms[0]['count'] * 100) if total_rooms[0]['count'] > 0 else 0, 2)
        }
        
        return render_template('admin_dashboard.html', stats=stats, username=session['username'], role=session['role'])
    except Exception as e:
        print(f"Admin Dashboard error: {e}")
        return render_template('admin_dashboard.html', stats={}, username=session['username'], role=session['role'])

# ============================================================================
# ROUTE: Receptionist Dashboard
# ============================================================================
@app.route('/reception-dashboard')
@receptionist_required
def receptionist_dashboard():
    """Receptionist dashboard with limited statistics"""
    try:
        # Get basic statistics for receptionist
        today_bookings = db.execute_query(
            "SELECT COUNT(*) as count FROM booking WHERE DATE(created_at) = CURDATE()"
        )
        available_rooms = db.execute_query("SELECT COUNT(*) as count FROM room WHERE status = 'Available'")
        pending_checkouts = db.execute_query(
            "SELECT COUNT(*) as count FROM booking WHERE booking_status = 'Checked In' AND check_out_date = CURDATE()"
        )
        
        stats = {
            'today_bookings': today_bookings[0]['count'] if today_bookings else 0,
            'available_rooms': available_rooms[0]['count'] if available_rooms else 0,
            'pending_checkouts': pending_checkouts[0]['count'] if pending_checkouts else 0
        }
        
        return render_template('receptionist_dashboard.html', stats=stats, username=session['username'], role=session['role'])
    except Exception as e:
        print(f"Receptionist Dashboard error: {e}")
        return render_template('receptionist_dashboard.html', stats={}, username=session['username'], role=session['role'])

# ============================================================================
# ROUTE: Add Customer
# ============================================================================
@app.route('/add-customer', methods=['GET', 'POST'])
@login_required
def add_customer():
    """Add new customer"""
    if request.method == 'POST':
        data = request.get_json()
        
        try:
            # Insert customer
            query = """
            INSERT INTO Customer 
            (first_name, last_name, phone_number, email, id_proof_type, id_proof_number, address, city, state, zip_code)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """
            
            db.execute_update(query, (
                data['first_name'],
                data['last_name'],
                data['phone_number'],
                data['email'],
                data['id_proof_type'],
                data['id_proof_number'],
                data['address'],
                data['city'],
                data['state'],
                data['zip_code']
            ))
            
            return jsonify({'success': True, 'message': 'Customer added successfully'})
        except Error as e:
            if 'Duplicate entry' in str(e):
                return jsonify({'success': False, 'message': 'ID Proof Number already exists'})
            return jsonify({'success': False, 'message': f'Error: {str(e)}'})
    
    return render_template('add_customer.html', username=session['username'])

# ============================================================================
# ROUTE: View Customers
# ============================================================================
@app.route('/customers', methods=['GET', 'POST'])
@login_required
def customers():
    """View and search customers"""
    if request.method == 'POST':
        data = request.get_json()
        search_term = data.get('search', '')
        
        query = """
        SELECT * FROM customer WHERE first_name LIKE %s OR last_name LIKE %s OR phone_number LIKE %s
        ORDER BY customer_id DESC
        """

        customers = db.execute_query(query, (f'%{search_term}%', f'%{search_term}%', f'%{search_term}%'))
        return jsonify({'success': True, 'data': customers})
    
    return render_template('customers.html', username=session['username'])

# ============================================================================
# ROUTE: Check Room Availability
# ============================================================================
@app.route('/check-availability', methods=['GET', 'POST'])
@login_required
def check_availability():
    """Check available rooms based on date and type"""
    if request.method == 'POST':
        data = request.get_json()
        check_in = data.get('check_in_date')
        check_out = data.get('check_out_date')
        room_type = data.get('room_type', '')
        
        try:
            
            query = """
            SELECT * FROM room
            WHERE status = 'Available'
            """

            if room_type:
                query += " AND room_type = %s"
                available_rooms = db.execute_query(query, (room_type,))
            else:
                available_rooms = db.execute_query(query)
            # Calculate number of days
            check_in_date = datetime.strptime(check_in, '%Y-%m-%d')
            check_out_date = datetime.strptime(check_out, '%Y-%m-%d')
            num_days = (check_out_date - check_in_date).days
            
            return jsonify({'success': True, 'rooms': available_rooms, 'num_days': num_days})
        except Exception as e:
            return jsonify({'success': False, 'message': f'Error: {str(e)}'})
    
    # Get room types
    room_types = db.execute_query("SELECT DISTINCT room_type FROM room ORDER BY room_type")
    return render_template('check_availability.html', room_types=room_types, username=session['username'])

# ============================================================================
# ROUTE: Book Room
# ============================================================================
@app.route('/book-room', methods=['GET', 'POST'])
@login_required
def book_room():
    """Book a room"""
    if request.method == 'POST':
        data = request.get_json()
        
        try:
            # Validate required fields
            if not data.get('customer_id') or not data.get('room_id'):
                return jsonify({'success': False, 'message': 'Customer and Room are required'}), 400
            
            # Verify customer exists
            customer = db.execute_query(
                "SELECT customer_id FROM customer WHERE customer_id = %s",
                (data['customer_id'],)
            )
            
            if not customer:
                return jsonify({'success': False, 'message': 'Customer not found'}), 404
            
            # Verify room exists and is available
            room = db.execute_query(
                "SELECT room_id, status FROM room WHERE room_id = %s",
                (data['room_id'],)
            )
            
            if not room:
                return jsonify({'success': False, 'message': 'Room not found'}), 404
            
            if room[0]['status'] != 'Available':
                return jsonify({'success': False, 'message': 'Room is not available'}), 400
            
            # Call stored procedure to book room
            cursor = db.connection.cursor()
            cursor.callproc('BookRoom', [
                data['customer_id'],
                data['room_id'],
                data['check_in_date'],
                data['check_out_date'],
                data['number_of_guests'],
                data.get('special_requests', ''),
                session['user_id'],
                0  # output parameter
            ])
            
            db.connection.commit()
            cursor.close()
            
            # Get the newly created booking ID
            booking = db.execute_query(
                "SELECT booking_id FROM booking WHERE customer_id = %s AND room_id = %s ORDER BY booking_id DESC LIMIT 1",
                (data['customer_id'], data['room_id'])
            )
            
            if booking:
                booking_id = booking[0]['booking_id']
                return jsonify({
                    'success': True, 
                    'message': 'Room booked successfully', 
                    'booking_id': booking_id
                })
            
            return jsonify({'success': False, 'message': 'Booking created but unable to retrieve ID'}), 500
            
        except Error as e:
            print(f"Booking error: {e}")
            return jsonify({'success': False, 'message': f'Database error: {str(e)}'}), 500
        except Exception as e:
            print(f"Booking error: {e}")
            return jsonify({'success': False, 'message': f'Error: {str(e)}'}), 500
    
    return render_template('book_room.html', username=session['username'])

# ============================================================================
# ROUTE: View Bookings
# ============================================================================
@app.route('/bookings', methods=['GET', 'POST'])
@login_required
def bookings():
    """View bookings"""
    if request.method == 'POST':
        data = request.get_json()
        search_term = data.get('search', '')
        
        query = """
        SELECT b.booking_id, b.booking_status, c.first_name, c.last_name, c.phone_number,
               r.room_number, r.room_type, b.check_in_date, b.check_out_date, b.number_of_guests,
               b.created_at
        FROM booking b
        JOIN Customer c ON b.customer_id = c.customer_id
        JOIN Room r ON b.room_id = r.room_id
        WHERE c.first_name LIKE %s OR c.last_name LIKE %s OR r.room_number LIKE %s
        ORDER BY b.created_at DESC
        """
        
        bookings = db.execute_query(query, (f'%{search_term}%', f'%{search_term}%', f'%{search_term}%'))
        return jsonify({'success': True, 'data': bookings})
    
    return render_template('bookings.html', username=session['username'])

# ============================================================================
# ROUTE: Payment Page
# ============================================================================
@app.route('/payment/<int:booking_id>', methods=['GET', 'POST'])
@login_required
def payment(booking_id):
    """Process payment for booking"""
    
    # GET: Display payment form with booking details
    if request.method == 'GET':
        try:
            # Get booking details with all required info
            booking = db.execute_query("""
                SELECT b.booking_id, 
                       c.first_name, c.last_name, c.phone_number, c.email,
                       r.room_id, r.room_number, r.room_type, r.price_per_night, 
                       b.check_in_date, b.check_out_date,
                       DATEDIFF(b.check_out_date, b.check_in_date) as num_days
                FROM booking b
                JOIN Customer c ON b.customer_id = c.customer_id
                JOIN Room r ON b.room_id = r.room_id
                WHERE b.booking_id = %s
            """, (booking_id,))
            
            if not booking:
                return render_template('error.html', 
                    message='Booking not found', 
                    username=session['username']), 404
            
            b = booking[0]
            
            # Calculate bill properly
            num_days = b['num_days'] if b['num_days'] > 0 else 1
            price_per_night = float(b['price_per_night'])
            subtotal = price_per_night * num_days
            gst = (subtotal * 18) / 100
            total = subtotal + gst
            
            # Add calculated fields to booking dict
            b['subtotal'] = subtotal
            b['gst'] = gst
            b['total'] = total
            
            return render_template('payment.html', 
                booking=b, 
                username=session['username'])
            
        except Exception as e:
            print(f"Payment GET error: {e}")
            return render_template('error.html', 
                message='Error loading payment details', 
                username=session['username']), 500
    
    # POST: Process payment
    if request.method == 'POST':
        data = request.get_json()
        
        try:
            # Validate payment method
            if not data.get('payment_method'):
                return jsonify({'success': False, 'message': 'Payment method is required'}), 400
            
            # Get booking and calculate bill
            booking = db.execute_query("""
                SELECT b.booking_id, b.customer_id, b.room_id,
                       DATEDIFF(b.check_out_date, b.check_in_date) as num_days,
                       r.price_per_night
                FROM booking b
                JOIN Room r ON b.room_id = r.room_id
                WHERE b.booking_id = %s
            """, (booking_id,))
            
            if not booking:
                return jsonify({'success': False, 'message': 'Booking not found'}), 404
            
            b = booking[0]
            num_days = b['num_days'] if b['num_days'] > 0 else 1
            price_per_night = float(b['price_per_night'])
            other_charges = float(data.get('other_charges', 0))
            
            # Calculate amounts
            subtotal = price_per_night * num_days
            gst_amount = (subtotal * 18) / 100
            total_amount = subtotal + gst_amount + other_charges
            
            # Generate transaction ID
            transaction_id = data.get('transaction_id', f'TXN{booking_id}{int(datetime.now().timestamp())}')
            
            # Insert payment record
            payment_query = """
            INSERT INTO Payment 
            (booking_id, total_room_charges, gst_rate, gst_amount, other_charges, 
             total_amount, payment_method, payment_status, transaction_id, payment_date)
            VALUES (%s, %s, 18, %s, %s, %s, %s, 'Completed', %s, NOW())
            """
            
            db.execute_update(payment_query, (
                booking_id,
                float(subtotal),
                float(gst_amount),
                float(other_charges),
                float(total_amount),
                data['payment_method'],
                transaction_id
            ))
            
            # Update booking status to Confirmed (not Checked In yet)
            db.execute_update(
                "UPDATE Booking SET booking_status = 'Confirmed' WHERE booking_id = %s",
                (booking_id,)
            )
            
            # Get payment ID for invoice
            payment = db.execute_query(
                "SELECT payment_id FROM payment WHERE booking_id = %s ORDER BY payment_id DESC LIMIT 1",
                (booking_id,)
            )
            
            if payment:
                payment_id = payment[0]['payment_id']
                
                # Create invoice
                invoice_number = f"INV-{booking_id}-{datetime.now().strftime('%Y%m%d%H%M%S')}"
                db.execute_update("""
                    INSERT INTO Invoice 
                    (payment_id, booking_id, invoice_number, check_in_date, check_out_date, 
                     number_of_days, rate_per_night, subtotal, tax_amount, total, is_paid)
                    SELECT %s, %s, %s, b.check_in_date, b.check_out_date,
                           DATEDIFF(b.check_out_date, b.check_in_date), r.price_per_night,
                           %s, %s, %s, TRUE
                    FROM booking b
                    JOIN Room r ON b.room_id = r.room_id
                    WHERE b.booking_id = %s
                """, (
                    payment_id, booking_id, invoice_number,
                    float(subtotal), float(gst_amount), float(total_amount),
                    booking_id
                ))
                
                return jsonify({
                    'success': True, 
                    'message': 'Payment processed successfully', 
                    'payment_id': payment_id
                })
            
            return jsonify({
                'success': True, 
                'message': 'Payment processed successfully but invoice creation failed. Please contact support.'
            })
            
        except Exception as e:
            print(f"Payment POST error: {e}")
            return jsonify({'success': False, 'message': f'Error processing payment: {str(e)}'}), 500

# ============================================================================
# ROUTE: Invoice
# ============================================================================
@app.route('/invoice/<int:payment_id>', methods=['GET'])
@login_required
def invoice(payment_id):
    """Generate invoice"""
    try:
        invoice_data = db.execute_query("""
            SELECT p.payment_id, b.booking_id, c.first_name, c.last_name, c.email, c.phone_number,
                   r.room_number, r.room_type, r.price_per_night, b.check_in_date, b.check_out_date,
                   DATEDIFF(b.check_out_date, b.check_in_date) as num_days,
                   p.total_room_charges, p.gst_amount, p.total_amount, p.payment_method, 
                   p.payment_date, p.payment_status
            FROM payment p
            JOIN Booking b ON p.booking_id = b.booking_id
            JOIN Customer c ON b.customer_id = c.customer_id
            JOIN Room r ON b.room_id = r.room_id
            WHERE p.payment_id = %s
        """, (payment_id,))
        
        if invoice_data:
            invoice_data = invoice_data[0]
            
            # Generate invoice number if not exists
            cursor = db.connection.cursor()
            invoice_check = db.execute_query(
                "SELECT invoice_id FROM Invoice WHERE payment_id = %s",
                (payment_id,)
            )
            
            if not invoice_check:
                # Create invoice
                invoice_number = f"INV-{invoice_data['booking_id']}-{datetime.now().strftime('%Y%m%d')}"
                db.execute_update("""
                    INSERT INTO Invoice 
                    (payment_id, booking_id, invoice_number, check_in_date, check_out_date, 
                     number_of_days, rate_per_night, subtotal, tax_amount, total, is_paid)
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, TRUE)
                """, (
                    payment_id, invoice_data['booking_id'], invoice_number,
                    invoice_data['check_in_date'], invoice_data['check_out_date'],
                    invoice_data['num_days'], invoice_data['price_per_night'],
                    invoice_data['total_room_charges'], invoice_data['gst_amount'],
                    invoice_data['total_amount']
                ))
            
            return render_template('invoice.html', invoice=invoice_data, username=session['username'])
        
        return redirect(url_for('bookings'))
    except Exception as e:
        print(f"Invoice error: {e}")
        return redirect(url_for('bookings'))

# ============================================================================
# ROUTE: Checkout
# ============================================================================
@app.route('/checkout/<int:booking_id>', methods=['POST'])
@login_required
def checkout(booking_id):
    """Checkout guest"""
    try:
        cursor = db.connection.cursor()
        cursor.callproc('CheckoutGuest', [booking_id])
        db.connection.commit()
        cursor.close()
        
        return jsonify({'success': True, 'message': 'Checkout successful'})
    except Error as e:
        return jsonify({'success': False, 'message': f'Error: {str(e)}'})

# ============================================================================
# ROUTE: Room Management
# ============================================================================
@app.route('/rooms', methods=['GET', 'POST'])
@admin_required
def rooms():
    """View and manage rooms - Admin only"""

    if request.method == 'GET':
        rooms_list = db.execute_query("SELECT * FROM room ORDER BY room_number")
        return render_template(
        'rooms.html',
        username=session['username'],
        rooms=rooms_list
    )
    
    if request.method == 'POST':
        action = request.get_json().get('action')
        
        if action == 'get_all':
            # Allow receptionists to view rooms for booking purposes
            if session.get('role') not in ['admin', 'receptionist']:
                return jsonify({'success': False, 'message': 'Access Denied'}), 403
            
            rooms_list = db.execute_query("SELECT * FROM room ORDER BY room_number")
            return jsonify({'success': True, 'data': rooms_list})
        
        elif action == 'update_status':
            data = request.get_json()
            db.execute_update(
                "UPDATE room SET status = %s WHERE room_id = %s",
                (data['status'], data['room_id'])
            )
            return jsonify({'success': True, 'message': 'Room status updated'})
        
        elif action == 'add':
            data = request.get_json()
            db.execute_update("""
                INSERT INTO room (room_number, room_type, price_per_night, capacity, amenities, status, floor_number)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
            """, (
                data['room_number'], data['room_type'], data['price_per_night'],
                data['capacity'], data['amenities'], 'Available', data['floor_number']
            ))
            return jsonify({'success': True, 'message': 'Room added successfully'})
    
    return jsonify({'success': False, 'message': 'Invalid request'}), 400

# ============================================================================
# ROUTE: Reports
# ============================================================================
@app.route('/reports', methods=['GET', 'POST'])
@admin_required
def reports():
    """View reports - Admin only"""
    try:
        # Get room availability summary
        room_summary = db.execute_query("""
            SELECT 
                room_type,
                COUNT(*) as total_rooms,
                SUM(CASE WHEN status = 'Available' THEN 1 ELSE 0 END) as available_rooms,
                SUM(CASE WHEN status = 'Booked' THEN 1 ELSE 0 END) as booked_rooms,
                SUM(CASE WHEN status = 'Maintenance' THEN 1 ELSE 0 END) as maintenance_rooms
            FROM room
            GROUP BY room_type
            ORDER BY room_type
        """)
        
        # Get daily revenue
        daily_revenue = db.execute_query("""
            SELECT 
                DATE(p.payment_date) as revenue_date,
                COUNT(DISTINCT p.booking_id) as total_bookings,
                COUNT(DISTINCT p.payment_id) as total_payments,
                SUM(p.total_amount) as total_revenue,
                AVG(p.total_amount) as average_payment
            FROM payment p
            WHERE p.payment_status = 'Completed' AND p.payment_date IS NOT NULL
            GROUP BY DATE(p.payment_date)
            ORDER BY revenue_date DESC
            LIMIT 30
        """)
        
        # Get monthly revenue
        monthly_revenue = db.execute_query("""
            SELECT 
                DATE_FORMAT(p.payment_date, '%Y-%m') as month,
                COUNT(DISTINCT p.booking_id) as total_bookings,
                SUM(p.total_amount) as total_revenue,
                AVG(p.total_amount) as average_payment
            FROM payment p
            WHERE p.payment_status = 'Completed' AND p.payment_date IS NOT NULL
            GROUP BY DATE_FORMAT(p.payment_date, '%Y-%m')
            ORDER BY month DESC
            LIMIT 12
        """)
        
        # Get overall statistics
        total_bookings = db.execute_query(
            "SELECT COUNT(*) as count FROM booking WHERE booking_status IN ('Confirmed', 'Checked In')"
        )
        available_rooms = db.execute_query("SELECT COUNT(*) as count FROM room WHERE status = 'Available'")
        total_revenue = db.execute_query("SELECT SUM(total_amount) as revenue FROM payment WHERE payment_status = 'Completed'")
        total_customers = db.execute_query("SELECT COUNT(*) as count FROM customer")
        
        stats = {
            'total_bookings': total_bookings[0]['count'] if total_bookings else 0,
            'available_rooms': available_rooms[0]['count'] if available_rooms else 0,
            'total_revenue': float(total_revenue[0]['revenue']) if total_revenue and total_revenue[0]['revenue'] else 0,
            'total_customers': total_customers[0]['count'] if total_customers else 0,
        }
        
        return render_template('reports.html', 
                             daily_revenue=daily_revenue or [],
                             monthly_revenue=monthly_revenue or [],
                             room_summary=room_summary or [],
                             stats=stats,
                             username=session['username'])
    except Exception as e:
        print(f"Reports error: {e}")
        return render_template('reports.html', 
                             daily_revenue=[],
                             monthly_revenue=[],
                             room_summary=[],
                             stats={},
                             username=session['username'])

# ============================================================================
# ROUTE: Feedback Routes (Receptionist Feature)
# ============================================================================

@app.route('/feedback', methods=['GET', 'POST'])
@login_required
def feedback():
    """Receptionist feedback management"""
    
    if request.method == 'GET':
        # Admin can view all feedback, Receptionist can only view their own
        if session.get('role') == 'admin':
            feedback_list = db.execute_query("SELECT * FROM feedback ORDER BY created_at DESC LIMIT 100")
            return render_template('feedback.html', feedback=feedback_list, username=session['username'], role=session['role'], is_admin=True)
        else:
            feedback_list = db.execute_query(
                "SELECT * FROM feedback WHERE username = %s ORDER BY created_at DESC LIMIT 50",
                (session['username'],)
            )
            return render_template('feedback.html', feedback=feedback_list, username=session['username'], role=session['role'], is_admin=False)
    
    if request.method == 'POST':
        data = request.get_json()
        
        try:
            db.execute_update("""
                INSERT INTO feedback (username, role, subject, message, priority, created_at)
                VALUES (%s, %s, %s, %s, %s, NOW())
            """, (
                session['username'],
                session.get('role', 'User'),
                data['subject'],
                data['message'],
                data['priority']
            ))
            
            return jsonify({'success': True, 'message': 'Feedback submitted successfully'})
        except Exception as e:
            print(f"Feedback submission error: {e}")
            return jsonify({'success': False, 'message': 'Failed to submit feedback'}), 400

@app.route('/api/feedback', methods=['POST'])
@receptionist_required
def api_submit_feedback():
    """API endpoint for feedback submission (for AJAX)"""
    try:
        data = request.get_json()
        
        if not data.get('subject') or not data.get('message'):
            return jsonify({'success': False, 'message': 'Subject and message are required'}), 400
        
        db.execute_update("""
            INSERT INTO feedback (username, role, subject, message, priority, created_at)
            VALUES (%s, %s, %s, %s, %s, NOW())
        """, (
            session['username'],
            session.get('role', 'User'),
            data['subject'],
            data['message'],
            data.get('priority', 'Medium')
        ))
        
        return jsonify({'success': True, 'message': 'Feedback submitted successfully'})
    except Exception as e:
        print(f"API Feedback error: {e}")
        return jsonify({'success': False, 'message': 'Failed to submit feedback'}), 500

# ============================================================================
# API ROUTES
# ============================================================================

@app.route('/api/booking-details/<int:booking_id>')
@login_required
def api_booking_details(booking_id):
    """Get booking details via API"""
    booking = db.execute_query("""
        SELECT b.booking_id, b.booking_status, c.customer_id, c.first_name, c.last_name,
               c.phone_number, c.email, r.room_id, r.room_number, r.room_type, 
               r.price_per_night, b.check_in_date, b.check_out_date, b.number_of_guests,
               DATEDIFF(b.check_out_date, b.check_in_date) as num_days
        FROM booking b
        JOIN Customer c ON b.customer_id = c.customer_id
        JOIN Room r ON b.room_id = r.room_id
        WHERE b.booking_id = %s
    """, (booking_id,))
    
    if booking:
        return jsonify({'success': True, 'data': booking[0]})
    return jsonify({'success': False, 'message': 'Booking not found'})

@app.route('/api/customer-details/<int:customer_id>')
@login_required
def api_customer_details(customer_id):
    """Get customer details via API"""
    customer = db.execute_query(
        "SELECT * FROM Customer WHERE customer_id = %s",
        (customer_id,)
    )
    
    if customer:
        return jsonify({'success': True, 'data': customer[0]})
    return jsonify({'success': False, 'message': 'Customer not found'})

# ============================================================================
# ERROR HANDLERS
# ============================================================================

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return render_template('error.html', error='Page not found'), 404

@app.errorhandler(500)
def server_error(error):
    """Handle 500 errors"""
    return render_template('error.html', error='Internal server error'), 500

# ============================================================================
# APPLICATION STARTUP
# ============================================================================

if __name__ == '__main__':
    # Connect to database
    db.connect()
    
    # Run Flask app
    app.run(debug=Config.DEBUG, host=Config.HOST, port=Config.PORT)
