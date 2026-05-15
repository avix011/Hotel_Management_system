# ============================================================================
# HOTEL MANAGEMENT SYSTEM - DATABASE CONNECTOR
# ============================================================================
# Database connection and operations
# ============================================================================

import mysql.connector
from mysql.connector import Error, errorcode
from config import Config

class Database:
    """Database connection and query execution class"""
    
    def __init__(self):
        """Initialize database connection"""
        self.connection = None
        self.config = {
            'host': Config.DB_HOST,
            'port': Config.DB_PORT,
            'user': Config.DB_USER,
            'password': Config.DB_PASSWORD,
            'database': Config.DB_NAME
        }
    
    def connect(self):
        """Establish database connection"""
        try:
            self.connection = mysql.connector.connect(**self.config)
            if self.connection.is_connected():
                print("✓ Successfully connected to MySQL database")
                return True
        except Error as err:
            if err.errno == errorcode.ER_ACCESS_DENIED_ERROR:
                print("✗ Something is wrong with your user name or password")
            elif err.errno == errorcode.ER_BAD_DB_ERROR:
                print("✗ Database does not exist")
            else:
                print(f"✗ Error: {err}")
            return False
    
    def disconnect(self):
        """Close database connection"""
        if self.connection and self.connection.is_connected():
            self.connection.close()
            print("✓ Database connection closed")
    
    def execute_query(self, query, params=None):
        """Execute SELECT query and return results"""
        try:
            # Check if connection is still alive
            if not self.connection or not self.connection.is_connected():
                print("[DB] Connection lost, attempting to reconnect...")
                if not self.connect():
                    return None
            
            cursor = self.connection.cursor(dictionary=True)
            if params:
                print(f"[DB] Executing query with params: {query[:50]}...")
                cursor.execute(query, params)
            else:
                print(f"[DB] Executing query: {query[:50]}...")
                cursor.execute(query)
            
            result = cursor.fetchall()
            cursor.close()
            print(f"[DB] Query returned {len(result)} rows")
            return result
        except Error as err:
            print(f"✗ Query error: {err}")
            print(f"✗ Error number: {err.errno}")
            if hasattr(err, 'sqlstate'):
                print(f"✗ SQL state: {err.sqlstate}")
            return None
    
    def execute_update(self, query, params=None):
        """Execute INSERT, UPDATE, DELETE queries"""
        try:
            cursor = self.connection.cursor()
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            
            self.connection.commit()
            affected_rows = cursor.rowcount
            cursor.close()
            
            return affected_rows
        except Error as err:
            self.connection.rollback()
            print(f"✗ Update error: {err}")
            raise err
    
    def execute_procedure(self, procedure_name, args=None):
        """Execute stored procedure"""
        try:
            cursor = self.connection.cursor(dictionary=True)
            cursor.callproc(procedure_name, args or [])
            
            result = None
            for res in cursor.stored_results():
                result = res.fetchall()
            
            self.connection.commit()
            cursor.close()
            
            return result
        except Error as err:
            self.connection.rollback()
            print(f"✗ Procedure error: {err}")
            raise err
    
    def get_cursor(self, dictionary=True):
        """Get database cursor"""
        if self.connection and self.connection.is_connected():
            return self.connection.cursor(dictionary=dictionary)
        return None
    
    def commit(self):
        """Commit transaction"""
        if self.connection:
            self.connection.commit()
    
    def rollback(self):
        """Rollback transaction"""
        if self.connection:
            self.connection.rollback()
