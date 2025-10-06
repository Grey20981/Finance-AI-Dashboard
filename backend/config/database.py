"""
Database Configuration - Kết nối MySQL Workbench với Connection Pool
"""
import mysql.connector
from mysql.connector import Error, pooling
import os

class Database:
    def __init__(self):
        self.host = os.environ.get("DB_HOST", "127.0.0.1")
        self.user = os.environ.get("DB_USER", "root")
        self.password = os.environ.get("DB_PASSWORD", "Vinh20022004?")
        self.database = os.environ.get("DB_NAME", "train")
        self.port = os.environ.get("DB_PORT", "3306")
        self.connection = None
        self.pool = None
        self._init_pool()
    
    def _init_pool(self):
        """Khởi tạo connection pool"""
        try:
            self.pool = pooling.MySQLConnectionPool(
                pool_name="finance_pool",
                pool_size=5,
                pool_reset_session=True,
                host=self.host,
                user=self.user,
                password=self.password,
                database=self.database,
                port=self.port
            )
            print("✅ Connection Pool đã được khởi tạo!")
        except Error as e:
            print(f"❌ Lỗi tạo connection pool: {e}")
    
    def get_connection(self):
        """Lấy connection từ pool"""
        try:
            if self.pool:
                return self.pool.get_connection()
            else:
                return self.connect()
        except Error as e:
            print(f"❌ Lỗi lấy connection từ pool: {e}")
            return None
    
    def connect(self):
        """Kết nối tới MySQL"""
        try:
            self.connection = mysql.connector.connect(
                host=self.host,
                user=self.user,
                password=self.password,
                database=self.database,
                port=self.port
            )
            if self.connection.is_connected():
                print("✅ Kết nối MySQL thành công!")
                print(f"📊 Database: {self.database}")
                return self.connection
        except Error as e:
            print(f"❌ Lỗi kết nối MySQL: {e}")
            return None
    
    def execute_query(self, query, params=None):
        """Thực thi query với connection riêng từ pool"""
        conn = self.get_connection()
        if not conn:
            return None
        
        cursor = None
        try:
            cursor = conn.cursor(dictionary=True, buffered=True)
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            conn.commit()
            return cursor
        except Error as e:
            print(f"❌ Lỗi thực thi query: {e}")
            if conn:
                conn.rollback()
            return None
        finally:
            if cursor:
                cursor.close()
            if conn:
                conn.close()
    
    def fetch_all(self, query, params=None):
        """Lấy tất cả dữ liệu với connection riêng"""
        conn = self.get_connection()
        if not conn:
            return []
        
        cursor = None
        try:
            cursor = conn.cursor(dictionary=True, buffered=True)
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            result = cursor.fetchall()
            return result
        except Error as e:
            print(f"❌ Lỗi fetch_all: {e}")
            return []
        finally:
            if cursor:
                cursor.close()
            if conn:
                conn.close()
    
    def fetch_one(self, query, params=None):
        """Lấy một dòng dữ liệu với connection riêng"""
        conn = self.get_connection()
        if not conn:
            return None
        
        cursor = None
        try:
            cursor = conn.cursor(dictionary=True, buffered=True)
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            result = cursor.fetchone()
            return result
        except Error as e:
            print(f"❌ Lỗi fetch_one: {e}")
            return None
        finally:
            if cursor:
                cursor.close()
            if conn:
                conn.close()
    
    def close(self):
        """Đóng kết nối"""
        if self.connection and self.connection.is_connected():
            self.connection.close()
            print("✅ Đã đóng kết nối MySQL")

# Singleton instance
db = Database()
