import psycopg2
from app.config import Config


def init_database():
    try:
        conn = psycopg2.connect(**Config.DATABASE_CONFIG)
        cursor = conn.cursor()

        with open('app/database/schema.sql', 'r') as f:
            schema = f.read()

        
        cursor.execute(schema)
        conn.commit()
        cursor.close()
        conn.close()

        print('Database initialized successfully')
    except psycopg2.Error as e:
        print(f'Database initialization error; {e}')

if __name__ == '__main__':
    init_database()