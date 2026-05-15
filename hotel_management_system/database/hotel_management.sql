-- ============================================================================
-- HOTEL MANAGEMENT SYSTEM DATABASE SCHEMA
-- ============================================================================
-- This SQL file contains the complete database schema for Hotel Management System
-- Database: hotel_management_db
-- ============================================================================

-- Drop existing database if it exists
DROP DATABASE IF EXISTS hotel_management_db;

-- Create database
CREATE DATABASE hotel_management_db;
USE hotel_management_db;

-- ============================================================================
-- TABLE: Users (Admin and Receptionist)
-- ============================================================================
CREATE TABLE Users (
    user_id INT PRIMARY KEY AUTO_INCREMENT,
    username VARCHAR(50) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    role ENUM('Admin', 'Receptionist') NOT NULL DEFAULT 'Receptionist',
    email VARCHAR(100),
    phone_number VARCHAR(15),
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    last_login DATETIME
);

-- ============================================================================
-- TABLE: Customer
-- ============================================================================
CREATE TABLE Customer (
    customer_id INT PRIMARY KEY AUTO_INCREMENT,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    phone_number VARCHAR(15) NOT NULL,
    email VARCHAR(100),
    id_proof_type ENUM('Aadhar', 'PAN', 'Passport', 'Driving License') NOT NULL,
    id_proof_number VARCHAR(50) UNIQUE NOT NULL,
    address VARCHAR(255),
    city VARCHAR(50),
    state VARCHAR(50),
    zip_code VARCHAR(10),
    country VARCHAR(50) DEFAULT 'India',
    date_of_birth DATE,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_phone (phone_number),
    INDEX idx_id_proof (id_proof_number)
);

-- ============================================================================
-- TABLE: Room
-- ============================================================================
CREATE TABLE Room (
    room_id INT PRIMARY KEY AUTO_INCREMENT,
    room_number VARCHAR(10) UNIQUE NOT NULL,
    room_type ENUM('Single', 'Double', 'Suite', 'Deluxe') NOT NULL,
    price_per_night DECIMAL(10, 2) NOT NULL,
    capacity INT NOT NULL DEFAULT 1,
    amenities VARCHAR(255),
    status ENUM('Available', 'Booked', 'Maintenance', 'Out of Service') DEFAULT 'Available',
    floor_number INT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_status (status),
    INDEX idx_room_type (room_type)
);

-- ============================================================================
-- TABLE: Booking
-- ============================================================================
CREATE TABLE Booking (
    booking_id INT PRIMARY KEY AUTO_INCREMENT,
    customer_id INT NOT NULL,
    room_id INT NOT NULL,
    check_in_date DATE NOT NULL,
    check_out_date DATE NOT NULL,
    number_of_guests INT NOT NULL,
    number_of_rooms INT NOT NULL DEFAULT 1,
    booking_status ENUM('Pending', 'Confirmed', 'Checked In', 'Checked Out', 'Cancelled') DEFAULT 'Pending',
    special_requests VARCHAR(255),
    created_by INT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (customer_id) REFERENCES Customer(customer_id),
    FOREIGN KEY (room_id) REFERENCES Room(room_id),
    FOREIGN KEY (created_by) REFERENCES Users(user_id),
    CONSTRAINT check_checkout_after_checkin CHECK (check_out_date > check_in_date),
    INDEX idx_customer (customer_id),
    INDEX idx_room (room_id),
    INDEX idx_dates (check_in_date, check_out_date),
    INDEX idx_status (booking_status)
);

-- ============================================================================
-- TABLE: Payment
-- ============================================================================
CREATE TABLE Payment (
    payment_id INT PRIMARY KEY AUTO_INCREMENT,
    booking_id INT NOT NULL,
    total_room_charges DECIMAL(10, 2) NOT NULL,
    gst_rate DECIMAL(5, 2) DEFAULT 18,
    gst_amount DECIMAL(10, 2),
    other_charges DECIMAL(10, 2) DEFAULT 0,
    total_amount DECIMAL(10, 2) NOT NULL,
    payment_method ENUM('Cash', 'Credit Card', 'Debit Card', 'UPI', 'Net Banking') NOT NULL,
    payment_status ENUM('Pending', 'Completed', 'Failed', 'Refunded') DEFAULT 'Pending',
    transaction_id VARCHAR(100),
    payment_date DATETIME,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (booking_id) REFERENCES Booking(booking_id),
    INDEX idx_booking (booking_id),
    INDEX idx_payment_status (payment_status),
    INDEX idx_payment_date (payment_date)
);

-- ============================================================================
-- TABLE: Invoice
-- ============================================================================
CREATE TABLE Invoice (
    invoice_id INT PRIMARY KEY AUTO_INCREMENT,
    payment_id INT NOT NULL,
    booking_id INT NOT NULL,
    invoice_number VARCHAR(50) UNIQUE NOT NULL,
    invoice_date DATETIME DEFAULT CURRENT_TIMESTAMP,
    check_in_date DATE,
    check_out_date DATE,
    number_of_days INT,
    rate_per_night DECIMAL(10, 2),
    subtotal DECIMAL(10, 2),
    tax_amount DECIMAL(10, 2),
    total DECIMAL(10, 2),
    is_paid BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (payment_id) REFERENCES Payment(payment_id),
    FOREIGN KEY (booking_id) REFERENCES Booking(booking_id),
    INDEX idx_booking (booking_id),
    INDEX idx_invoice_date (invoice_date)
);

-- ============================================================================
-- INSERT SAMPLE DATA
-- ============================================================================

-- Insert Users (Admin and Receptionist)
INSERT INTO Users (username, password, role, email, phone_number, is_active) VALUES
('admin', 'admin123', 'Admin', 'admin@hotel.com', '9876543210', TRUE),
('receptionist1', 'recep123', 'Receptionist', 'recep1@hotel.com', '9876543211', TRUE),
('receptionist2', 'recep456', 'Receptionist', 'recep2@hotel.com', '9876543212', TRUE);

-- Insert Rooms
INSERT INTO Room (room_number, room_type, price_per_night, capacity, amenities, status, floor_number) VALUES
('101', 'Single', 2000, 1, 'WiFi, TV, AC, Bathroom', 'Available', 1),
('102', 'Single', 2000, 1, 'WiFi, TV, AC, Bathroom', 'Available', 1),
('103', 'Double', 3500, 2, 'WiFi, TV, AC, Bathroom, Balcony', 'Available', 1),
('104', 'Double', 3500, 2, 'WiFi, TV, AC, Bathroom, Balcony', 'Available', 1),
('201', 'Suite', 5000, 3, 'WiFi, TV, AC, Bathroom, Kitchen, Living Room', 'Available', 2),
('202', 'Suite', 5000, 3, 'WiFi, TV, AC, Bathroom, Kitchen, Living Room', 'Available', 2),
('203', 'Deluxe', 7000, 4, 'WiFi, TV, AC, Bathroom, Kitchen, Living Room, Balcony', 'Available', 2),
('204', 'Single', 2000, 1, 'WiFi, TV, AC, Bathroom', 'Maintenance', 2);

-- ============================================================================
-- STORED PROCEDURES
-- ============================================================================

-- Procedure: Check Available Rooms by Date Range and Type
DELIMITER //
CREATE PROCEDURE CheckAvailableRooms(
    IN p_check_in_date DATE,
    IN p_check_out_date DATE,
    IN p_room_type VARCHAR(50)
)
BEGIN
    SELECT 
        r.room_id,
        r.room_number,
        r.room_type,
        r.price_per_night,
        r.capacity,
        r.floor_number,
        r.amenities,
        r.status
    FROM room r
    WHERE r.room_type = p_room_type 
      AND r.status = 'Available'
      AND r.room_id NOT IN (
          SELECT room_id FROM booking 
          WHERE booking_status IN ('Confirmed', 'Checked In')
          AND (
              (check_in_date < p_check_out_date AND check_out_date > p_check_in_date)
          )
      )
    ORDER BY r.price_per_night;
END //
DELIMITER ;

-- Procedure: Book a Room
DELIMITER //
CREATE PROCEDURE BookRoom(
    IN p_customer_id INT,
    IN p_room_id INT,
    IN p_check_in_date DATE,
    IN p_check_out_date DATE,
    IN p_number_of_guests INT,
    IN p_special_requests VARCHAR(255),
    IN p_created_by INT,
    OUT p_booking_id INT
)
BEGIN
    DECLARE CONTINUE HANDLER FOR SQLEXCEPTION
    BEGIN
        ROLLBACK;
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Booking failed. Room may not be available.';
    END;
    
    START TRANSACTION;
    
    -- Insert booking
    INSERT INTO Booking (
        customer_id, room_id, check_in_date, check_out_date, 
        number_of_guests, booking_status, special_requests, created_by
    ) VALUES (
        p_customer_id, p_room_id, p_check_in_date, p_check_out_date, 
        p_number_of_guests, 'Confirmed', p_special_requests, p_created_by
    );
    
    SET p_booking_id = LAST_INSERT_ID();
    
    -- Update room status to booked
    UPDATE Room SET status = 'Booked' WHERE room_id = p_room_id;
    
    COMMIT;
END //
DELIMITER ;

-- Procedure: Calculate Bill Amount
DELIMITER //
CREATE PROCEDURE CalculateBill(
    IN p_booking_id INT,
    OUT p_subtotal DECIMAL(10, 2),
    OUT p_gst_amount DECIMAL(10, 2),
    OUT p_total_amount DECIMAL(10, 2)
)
BEGIN
    DECLARE v_num_days INT;
    DECLARE v_rate DECIMAL(10, 2);
    DECLARE v_gst_rate DECIMAL(5, 2);
    
    SELECT 
        DATEDIFF(b.check_out_date, b.check_in_date),
        r.price_per_night
    INTO v_num_days, v_rate
    FROM booking b
    JOIN Room r ON b.room_id = r.room_id
    WHERE b.booking_id = p_booking_id;
    
    SET v_gst_rate = 18;
    SET p_subtotal = v_num_days * v_rate;
    SET p_gst_amount = (p_subtotal * v_gst_rate) / 100;
    SET p_total_amount = p_subtotal + p_gst_amount;
END //
DELIMITER ;

-- Procedure: Checkout Guest
DELIMITER //
CREATE PROCEDURE CheckoutGuest(
    IN p_booking_id INT
)
BEGIN
    DECLARE CONTINUE HANDLER FOR SQLEXCEPTION
    BEGIN
        ROLLBACK;
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Checkout failed.';
    END;
    
    START TRANSACTION;
    
    -- Update booking status to checked out
    UPDATE Booking SET booking_status = 'Checked Out' WHERE booking_id = p_booking_id;
    
    -- Update room status back to available
    UPDATE Room SET status = 'Available' 
    WHERE room_id = (SELECT room_id FROM booking WHERE booking_id = p_booking_id);
    
    COMMIT;
END //
DELIMITER ;

-- ============================================================================
-- VIEWS
-- ============================================================================

-- View: Room Availability Summary
CREATE VIEW RoomAvailabilitySummary AS
SELECT 
    room_type,
    COUNT(*) as total_rooms,
    SUM(CASE WHEN status = 'Available' THEN 1 ELSE 0 END) as available_rooms,
    SUM(CASE WHEN status = 'Booked' THEN 1 ELSE 0 END) as booked_rooms,
    SUM(CASE WHEN status = 'Maintenance' THEN 1 ELSE 0 END) as maintenance_rooms
FROM room
GROUP BY room_type;

-- View: Revenue Report by Date
CREATE VIEW DailyRevenueReport AS
SELECT 
    DATE(p.payment_date) as revenue_date,
    COUNT(DISTINCT p.booking_id) as total_bookings,
    COUNT(DISTINCT p.payment_id) as total_payments,
    SUM(p.total_amount) as total_revenue,
    AVG(p.total_amount) as average_payment
FROM payment p
WHERE p.payment_status = 'Completed'
GROUP BY DATE(p.payment_date)
ORDER BY revenue_date DESC;

-- View: Monthly Revenue Report
CREATE VIEW MonthlyRevenueReport AS
SELECT 
    DATE_FORMAT(p.payment_date, '%Y-%m') as month,
    COUNT(DISTINCT p.booking_id) as total_bookings,
    SUM(p.total_amount) as total_revenue,
    AVG(p.total_amount) as average_payment
FROM payment p
WHERE p.payment_status = 'Completed'
GROUP BY DATE_FORMAT(p.payment_date, '%Y-%m')
ORDER BY month DESC;

-- View: Booking Details with Customer Information
CREATE VIEW BookingDetailsView AS
SELECT 
    b.booking_id,
    b.booking_status,
    c.customer_id,
    CONCAT(c.first_name, ' ', c.last_name) as customer_name,
    c.phone_number,
    c.email,
    r.room_number,
    r.room_type,
    r.price_per_night,
    b.check_in_date,
    b.check_out_date,
    DATEDIFF(b.check_out_date, b.check_in_date) as number_of_days,
    b.number_of_guests,
    b.created_at
FROM booking b
JOIN Customer c ON b.customer_id = c.customer_id
JOIN Room r ON b.room_id = r.room_id;

-- ============================================================================
-- TABLE: Feedback (Receptionist Feedback System)
-- ============================================================================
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

-- ============================================================================
-- TRIGGERS
-- ============================================================================

-- Trigger: Update room status when booking is cancelled
DELIMITER //
CREATE TRIGGER UpdateRoomStatusOnCancelledBooking
AFTER UPDATE ON Booking
FOR EACH ROW
BEGIN
    IF NEW.booking_status = 'Cancelled' AND OLD.booking_status != 'Cancelled' THEN
        UPDATE Room SET status = 'Available' WHERE room_id = NEW.room_id;
    END IF;
END //
DELIMITER ;

-- Trigger: Automatically calculate GST on payment insertion
DELIMITER //
CREATE TRIGGER CalculateGSTOnPayment
BEFORE INSERT ON Payment
FOR EACH ROW
BEGIN
    SET NEW.gst_amount = (NEW.total_room_charges * NEW.gst_rate) / 100;
    SET NEW.total_amount = NEW.total_room_charges + NEW.gst_amount + COALESCE(NEW.other_charges, 0);
END //
DELIMITER ;

-- Trigger: Update Payment Date on completion
DELIMITER //
CREATE TRIGGER UpdatePaymentDate
BEFORE UPDATE ON Payment
FOR EACH ROW
BEGIN
    IF NEW.payment_status = 'Completed' AND OLD.payment_status != 'Completed' THEN
        SET NEW.payment_date = NOW();
    END IF;
END //
DELIMITER ;

-- ============================================================================
-- INDEXES (Already created with tables, but explicitly adding complex ones)
-- ============================================================================
-- Already indexed: user searches, customer searches, room availability
-- Performance will be optimized for:
-- - Login lookups (username)
-- - Room availability checks (status, type)
-- - Booking queries (customer_id, room_id, dates, status)
-- - Payment tracking (booking_id, status, date)

-- ============================================================================
-- END OF DATABASE SCHEMA
-- ============================================================================
