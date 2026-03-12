import psycopg2
from psycopg2 import sql
from app.config import Config

class DatabaseConnection:
    @staticmethod
    def get_connection():
        try:
            conn = psycopg2.connect(**Config.DATABASE_CONFIG)
            return conn
        except psycopg2.Error as e :
            print(f'Database connection error', e)
            return None
        
    @staticmethod
    def execute_query(query, params=None, fetch=False):

        conn = DatabaseConnection.get_connection()
        if not conn:
            return None
        
        try:
            cursor = conn.cursor()
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)

            if fetch:
                result = cursor.fetchall()
                cursor.close()
                conn.close()
                return result
            else:
                conn.commit()
                cursor.close()
                conn.close()
                return True
        
        except psycopg2.Error as e:
            print(f'Query execute error: {e}')
            if conn:
                conn.close()
            return None